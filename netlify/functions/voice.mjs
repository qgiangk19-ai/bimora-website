// Thiệp quà biết nói: lưu lời chúc ghi âm (≤ 1,5 MB) vào Netlify Blobs và phát lại theo mã.
// POST /api/voice?from=..&to=..   body: âm thanh (audio/webm, audio/mp4, audio/ogg…) → { id }
// GET  /api/voice?id=xxxxxxxxxxxx           → tệp âm thanh
// GET  /api/voice?id=xxxxxxxxxxxx&meta=1    → { from, to, at }
import { getStore } from '@netlify/blobs';

const ID = /^[a-f0-9]{12}$/;
const TYPE = /^audio\/(webm|ogg|mp4|mpeg|aac|x-m4a|wav)\b/;
const clean = (s) => String(s || '').replace(/[<>\u0000-\u001f]/g, '').trim().slice(0, 40);

export default async (req) => {
  const store = getStore('voice-cards');
  const url = new URL(req.url);
  if (req.method === 'POST') {
    const type = (req.headers.get('content-type') || '').toLowerCase();
    if (!TYPE.test(type)) return new Response('Định dạng âm thanh không hợp lệ', { status: 415 });
    const buf = await req.arrayBuffer();
    if (buf.byteLength < 800 || buf.byteLength > 1_500_000) return new Response('Tệp quá ngắn hoặc quá lớn', { status: 413 });
    const id = crypto.randomUUID().replace(/-/g, '').slice(0, 12);
    await store.set(id, buf, { metadata: { type: type.split(';')[0], from: clean(url.searchParams.get('from')), to: clean(url.searchParams.get('to')), at: Date.now() } });
    return Response.json({ id });
  }
  const id = url.searchParams.get('id') || '';
  if (!ID.test(id)) return new Response('Không tìm thấy', { status: 404 });
  if (url.searchParams.has('meta')) {
    const m = await store.getMetadata(id);
    if (!m) return new Response('Không tìm thấy', { status: 404 });
    return Response.json({ from: m.metadata.from || '', to: m.metadata.to || '', at: m.metadata.at || 0 });
  }
  const r = await store.getWithMetadata(id, { type: 'arrayBuffer' });
  if (!r) return new Response('Không tìm thấy', { status: 404 });
  return new Response(r.data, { headers: { 'content-type': r.metadata.type || 'audio/webm', 'cache-control': 'public, max-age=31536000, immutable' } });
};

export const config = { path: '/api/voice' };

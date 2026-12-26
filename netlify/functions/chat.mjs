// Netlify Function: /api/chat
// Trả lời khách bằng Claude qua Netlify AI Gateway (Netlify tự cấp ANTHROPIC_API_KEY và ANTHROPIC_BASE_URL).
// Nếu chưa có AI, hàm trả lỗi 503 và trang web tự chuyển sang trả lời theo dữ liệu của shop.
import data from './chat-data.json' with { type: 'json' };

const SYSTEM = `Bạn là ZUMI, trợ lý của cửa hàng BIMORA Little Cosmos (đồ chơi và quà tặng cho mẹ và bé từ series hoạt hình song ngữ WONDERBITS).
Trả lời ngắn gọn, thân thiện, tối đa khoảng 120 từ, bằng ngôn ngữ khách dùng (tiếng Việt hoặc tiếng Anh).
Chỉ dùng thông tin trong dữ liệu dưới đây cho giá, chính sách, sản phẩm. Không bịa giá, ưu đãi, thời gian giao hay chứng nhận.
Nếu không có thông tin, nói rõ là chưa có và mời khách liên hệ shop.
Có thể gợi ý quà theo độ tuổi, kể về nhân vật ZUMI và Karou, gợi ý hoạt động chơi cùng con.
Không tư vấn y tế. Không hỏi thông tin cá nhân nhạy cảm. Đơn hàng được đặt qua nút giỏ hàng trên trang.
Giá đang là giá mẫu nếu dữ liệu ghi samplePrices = true; khi đó hãy nói giá có thể thay đổi.
DỮ LIỆU CỬA HÀNG (JSON):
${JSON.stringify(data)}`;

const json = (o, status = 200) => new Response(JSON.stringify(o), { status, headers: { 'content-type': 'application/json; charset=utf-8' } });

export default async (req) => {
  if (req.method !== 'POST') return json({ error: 'method' }, 405);
  let body;
  try { body = await req.json(); } catch { return json({ error: 'bad-request' }, 400); }
  let msgs = (Array.isArray(body.messages) ? body.messages : [])
    .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string' && m.content.trim())
    .slice(-10)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 600) }));
  while (msgs.length && msgs[0].role !== 'user') msgs.shift();
  if (!msgs.length || msgs[msgs.length - 1].role !== 'user') return json({ error: 'bad-request' }, 400);

  const key = process.env.ANTHROPIC_API_KEY;
  if (!key) return json({ error: 'no-ai' }, 503);
  const base = (process.env.ANTHROPIC_BASE_URL || 'https://api.anthropic.com').replace(/\/$/, '');
  try {
    const r = await fetch(base + '/v1/messages', {
      method: 'POST',
      headers: { 'content-type': 'application/json', 'x-api-key': key, 'anthropic-version': '2023-06-01' },
      body: JSON.stringify({ model: process.env.CHAT_MODEL || 'claude-haiku-4-5', max_tokens: 500, system: SYSTEM, messages: msgs }),
    });
    if (!r.ok) return json({ error: 'upstream', status: r.status }, 502);
    const d = await r.json();
    const reply = (d.content || []).filter((c) => c.type === 'text').map((c) => c.text).join('\n').trim();
    return reply ? json({ reply }) : json({ error: 'empty' }, 502);
  } catch {
    return json({ error: 'network' }, 502);
  }
};

export const config = { path: '/api/chat' };

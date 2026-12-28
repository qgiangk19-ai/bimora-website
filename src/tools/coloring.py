"""Tạo bộ trang tô màu BIMORA (PDF A4 + ảnh xem trước).
Chạy: python3 src/tools/coloring.py   (cần cairocffi, opencv-python, pillow và font Baloo 2, Be Vietnam Pro)
Kết quả ghi vào src/static/to-mau/.
"""
import math, io, pathlib
import cairocffi as cairo
import cv2, numpy as np
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parents[1]
C = ROOT / 'static' / 'assets' / 'c'
OUT = ROOT / 'static' / 'to-mau'
OUT.mkdir(parents=True, exist_ok=True)
W, H = 595.28, 841.89  # A4 (pt)
INK = (0.17, 0.14, 0.25)


def line_art(name, size=1500):
    im = Image.open(C / f'{name}.webp').convert('RGBA')
    s = size / max(im.size)
    im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    a = np.array(im)
    rgb = cv2.cvtColor(a[:, :, :3], cv2.COLOR_RGB2BGR)
    al = a[:, :, 3]
    m = al[:, :, None] / 255.0
    comp = (rgb * m + 255 * (1 - m)).astype(np.uint8)
    sm = cv2.pyrMeanShiftFiltering(cv2.bilateralFilter(comp, 9, 60, 60), 12, 28)
    e = cv2.Canny(cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY), 45, 120)
    outline = cv2.Canny((al > 128).astype(np.uint8) * 255, 50, 150)
    outline = cv2.dilate(outline, np.ones((3, 3), np.uint8), 1)
    e = cv2.dilate(e, np.ones((2, 2), np.uint8), 1)
    e = cv2.bitwise_or(e, outline)
    n, lab, st, _ = cv2.connectedComponentsWithStats(e, 8)
    keep = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 260]).astype(np.uint8) * 255
    keep = cv2.GaussianBlur(keep, (3, 3), 0)
    rgba = np.zeros((*keep.shape, 4), np.uint8)
    rgba[:, :, 0], rgba[:, :, 1], rgba[:, :, 2] = 43, 35, 64
    rgba[:, :, 3] = keep
    buf = io.BytesIO(); Image.fromarray(rgba).save(buf, 'PNG'); buf.seek(0)
    return cairo.ImageSurface.create_from_png(buf)


def text(cr, s, x, y, size, font='Baloo 2', weight=cairo.FONT_WEIGHT_NORMAL, align='center', color=INK):
    cr.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight)
    cr.set_font_size(size)
    xb, _, tw, *_ = cr.text_extents(s)
    dx = {'center': -tw / 2 - xb, 'left': 0, 'right': -tw}[align]
    cr.set_source_rgb(*color); cr.move_to(x + dx, y); cr.show_text(s); cr.new_path()


def outline_text(cr, s, x, y, size):
    cr.select_font_face('Baloo 2'); cr.set_font_size(size)
    xb, _, tw, *_ = cr.text_extents(s)
    cr.move_to(x - tw / 2 - xb, y); cr.text_path(s)
    cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); cr.set_source_rgb(*INK); cr.set_line_width(2.2); cr.stroke()


def stroke(cr, w=3):
    cr.set_source_rgb(*INK); cr.set_line_width(w); cr.set_line_cap(cairo.LINE_CAP_ROUND); cr.set_line_join(cairo.LINE_JOIN_ROUND); cr.stroke()


def star(cr, x, y, r):
    cr.move_to(x, y - r)
    for a, b in [(x + r * .25, y - r * .25), (x + r, y), (x + r * .25, y + r * .25), (x, y + r), (x - r * .25, y + r * .25), (x - r, y), (x - r * .25, y - r * .25)]:
        cr.line_to(a, b)
    cr.close_path(); stroke(cr, 2.2)


def note(cr, x, y, s=1):
    cr.arc(x, y, 9 * s, 0, 2 * math.pi); stroke(cr, 2.4)
    cr.move_to(x + 9 * s, y); cr.line_to(x + 9 * s, y - 38 * s); cr.line_to(x + 26 * s, y - 30 * s); stroke(cr, 2.4)


def ring(cr, cx, cy, rx, ry, rot, th):
    for d in (-th / 2, th / 2):
        cr.new_path(); cr.save(); cr.translate(cx, cy); cr.rotate(rot); cr.scale(rx + d, ry + d); cr.arc(0, 0, 1, 0, 2 * math.pi); cr.restore(); stroke(cr, 2.6)


def frame(cr, title, sub, n):
    cr.set_source_rgb(1, 1, 1); cr.paint()
    cr.set_source_rgb(*INK); cr.set_line_width(2)
    cr.rectangle(24, 24, W - 48, H - 48); cr.set_dash([2, 6]); cr.stroke(); cr.set_dash([])
    outline_text(cr, title, W / 2, 92, 40)
    text(cr, sub, W / 2, 122, 14, font='Be Vietnam Pro')
    text(cr, 'BIMORA Little Cosmos · WONDERBITS · bimora.netlify.app', W / 2, H - 40, 10, font='Be Vietnam Pro', color=(.45, .42, .52))
    text(cr, f'{n}/5', W - 44, H - 40, 10, font='Be Vietnam Pro', align='right', color=(.45, .42, .52))
    text(cr, 'Tên bé: ....................................', 48, H - 66, 12, font='Be Vietnam Pro', align='left')


def put(cr, surf, cx, top, maxw, maxh):
    s = min(maxw / surf.get_width(), maxh / surf.get_height())
    cr.save(); cr.translate(cx - surf.get_width() * s / 2, top); cr.scale(s, s); cr.set_source_surface(surf, 0, 0); cr.paint(); cr.restore()


def p_zumi(cr):
    frame(cr, 'Tô màu cùng ZUMI', 'Color with ZUMI · Mỗi vòng quỹ đạo một màu con thích nhất', 1)
    cx, cy = W / 2, 430
    ring(cr, cx, cy, 190, 70, -.35, 22); ring(cr, cx, cy, 185, 64, .45, 22); ring(cr, cx, cy, 175, 58, 1.45, 20)
    cr.arc(cx, cy, 92, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); stroke(cr, 3.5)
    cr.arc(cx, cy, 46, 0, 2 * math.pi); stroke(cr, 3); cr.arc(cx, cy, 24, 0, 2 * math.pi); stroke(cr, 3)
    cr.arc(cx - 14, cy - 16, 8, 0, 2 * math.pi); stroke(cr, 2)
    cr.arc(cx - 52, cy + 46, 12, 0, 2 * math.pi); stroke(cr, 2); cr.arc(cx + 54, cy + 44, 12, 0, 2 * math.pi); stroke(cr, 2)
    for x, y, r in [(110, 210, 16), (470, 230, 22), (120, 650, 20), (480, 640, 14), (300, 190, 10)]: star(cr, x, y, r)
    note(cr, 90, 420); note(cr, 500, 470, 1.2); note(cr, 440, 690)
    text(cr, 'Nếu âm thanh có màu sắc thì sao?', W / 2, 712, 18)
    text(cr, 'What if sounds had colors?', W / 2, 734, 12, font='Be Vietnam Pro')


def p_karou(name, title, sub, line_vi, line_en, n):
    def draw(cr):
        frame(cr, title, sub, n)
        put(cr, line_art(name), W / 2, 150, 420, 530)
        text(cr, line_vi, W / 2, 712, 18)
        text(cr, line_en, W / 2, 734, 12, font='Be Vietnam Pro')
    return draw


def p_sounds(cr):
    frame(cr, 'Tô màu âm thanh', 'Color the sounds · Con nghĩ mỗi âm thanh có màu gì?', 4)
    boxes = [(60, 150), (305, 150), (60, 445), (305, 445)]
    labels = [('Leng keng', 'Ding!'), ('Tí tách', 'Pitter-patter'), ('Líu lo', 'Tweet!'), ('Tích tắc', 'Tick-tock')]
    for (x, y), (vi, en) in zip(boxes, labels):
        cr.set_source_rgb(*INK); cr.set_line_width(2.4)
        r = 18; w, h = 230, 280
        cr.new_sub_path(); cr.arc(x + w - r, y + r, r, -math.pi / 2, 0); cr.arc(x + w - r, y + h - r, r, 0, math.pi / 2); cr.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cr.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2); cr.close_path(); cr.stroke()
        text(cr, vi, x + w / 2, y + h - 42, 20); text(cr, en, x + w / 2, y + h - 20, 12, font='Be Vietnam Pro')
    # chuông
    x, y = 175, 290
    cr.move_to(x - 55, y + 40); cr.curve_to(x - 50, y - 10, x - 45, y - 70, x, y - 72); cr.curve_to(x + 45, y - 70, x + 50, y - 10, x + 55, y + 40); cr.close_path(); stroke(cr)
    cr.arc(x, y + 52, 12, 0, 2 * math.pi); stroke(cr); cr.arc(x, y - 82, 9, 0, 2 * math.pi); stroke(cr)
    for i in range(3): cr.arc(x, y, 80 + i * 14, -.6, .1); stroke(cr, 2)
    # mây mưa
    x, y = 420, 250
    for cx_, cy_, rr in [(x - 40, y, 30), (x, y - 20, 40), (x + 42, y, 30)]: cr.arc(cx_, cy_, rr, math.pi * .9, math.pi * 2.1); stroke(cr)
    cr.move_to(x - 70, y + 22); cr.line_to(x + 72, y + 22); stroke(cr)
    for i in range(5):
        dx = x - 56 + i * 28; dy = y + 50 + (i % 2) * 22
        cr.move_to(dx, dy - 14); cr.curve_to(dx - 9, dy + 2, dx - 6, dy + 12, dx, dy + 12); cr.curve_to(dx + 6, dy + 12, dx + 9, dy + 2, dx, dy - 14); stroke(cr, 2.2)
    # chim
    x, y = 175, 590
    cr.save(); cr.translate(x, y); cr.scale(1.2, 1); cr.arc(0, 0, 42, 0, 2 * math.pi); cr.restore(); stroke(cr)
    cr.arc(x + 40, y - 34, 26, 0, 2 * math.pi); stroke(cr); cr.arc(x + 48, y - 38, 4, 0, 2 * math.pi); cr.fill()
    cr.move_to(x + 64, y - 34); cr.line_to(x + 84, y - 28); cr.line_to(x + 64, y - 24); stroke(cr)
    cr.move_to(x - 20, y - 6); cr.curve_to(x - 10, y + 30, x + 20, y + 24, x + 16, y - 4); stroke(cr)
    cr.move_to(x - 50, y); cr.line_to(x - 80, y - 20); cr.line_to(x - 74, y + 10); cr.close_path(); stroke(cr)
    note(cr, x - 70, y - 60, .8)
    # đồng hồ
    x, y = 420, 585
    cr.arc(x, y, 70, 0, 2 * math.pi); stroke(cr, 3); cr.arc(x, y, 58, 0, 2 * math.pi); stroke(cr, 2)
    for i in range(12):
        a = i * math.pi / 6; cr.move_to(x + math.cos(a) * 48, y + math.sin(a) * 48); cr.line_to(x + math.cos(a) * 54, y + math.sin(a) * 54); stroke(cr, 2.4)
    cr.move_to(x, y); cr.line_to(x, y - 36); stroke(cr, 3); cr.move_to(x, y); cr.line_to(x + 26, y + 8); stroke(cr, 3)
    cr.arc(x - 52, y - 62, 16, 0, 2 * math.pi); stroke(cr); cr.arc(x + 52, y - 62, 16, 0, 2 * math.pi); stroke(cr)


def p_draw(cr):
    frame(cr, 'Wonderbit của con', 'My own Wonderbit · Vẽ người bạn sinh ra từ câu hỏi của con', 5)
    cr.set_source_rgb(*INK); cr.set_line_width(2.4); cr.set_dash([10, 8])
    cr.rectangle(60, 150, W - 120, 470); cr.stroke(); cr.set_dash([])
    text(cr, 'Nếu', 64, 670, 22, align='left')
    cr.move_to(112, 672); cr.line_to(W - 140, 672); stroke(cr, 1.6)
    text(cr, 'thì sao?', W - 64, 670, 22, align='right')
    for i, l in enumerate(['Tên Wonderbit:', 'Siêu năng lực:']):
        text(cr, l, 64, 712 + i * 32, 14, font='Be Vietnam Pro', align='left')
        cr.move_to(190, 714 + i * 32); cr.line_to(W - 64, 714 + i * 32); stroke(cr, 1.4)
    s = 0.32; cx, cy = W - 110, 590
    ring(cr, cx, cy, 190 * s, 70 * s, -.35, 6); cr.arc(cx, cy, 92 * s, 0, 2 * math.pi); cr.set_source_rgb(1, 1, 1); cr.fill_preserve(); stroke(cr, 2); cr.arc(cx, cy, 14, 0, 2 * math.pi); stroke(cr, 2)


PAGES = [p_zumi,
         p_karou('k06', 'Karou đá bóng', 'Karou plays ball · Áo khoác của Karou màu vàng mù tạt đấy!', 'Bịch! Bịch! Quả bóng lăn đi đâu nhỉ?', 'Thump! Thump! Where is the ball rolling?', 2),
         p_karou('k12', 'Máy bay giấy bay cao', 'The paper plane flies high · Tô thêm bầu trời cho Karou nhé', 'Vút! Máy bay bay lên tận Wonderlandia!', 'Whoosh! All the way up to Wonderlandia!', 3),
         p_sounds, p_draw]

pdf = cairo.PDFSurface(str(OUT / 'bimora-to-mau.pdf'), W, H)
cr = cairo.Context(pdf)
for i, fn in enumerate(PAGES):
    fn(cr); cr.show_page()
    img = cairo.ImageSurface(cairo.FORMAT_RGB24, int(W * 1.2), int(H * 1.2))
    c2 = cairo.Context(img); c2.scale(1.2, 1.2); fn(c2)
    buf = io.BytesIO(); img.write_to_png(buf); buf.seek(0)
    Image.open(buf).convert('RGB').save(OUT / f'trang-{i + 1}.webp', quality=82)
pdf.finish()
print('Đã tạo', OUT)

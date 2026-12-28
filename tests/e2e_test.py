"""Kiểm thử giao diện tự động cho BIMORA (Playwright + Chromium).
Chạy: python3 -m http.server 8765 -d dist   (cửa sổ khác)
      python3 tests/e2e_test.py [http://localhost:8765]
Kết quả: in bảng ra màn hình và ghi tests/ket-qua.json
"""
import asyncio, json, sys, pathlib
from playwright.async_api import async_playwright

BASE = sys.argv[1] if len(sys.argv) > 1 else 'http://localhost:8765'
R = []

def rec(tc, feature, data, expect, actual, ok):
    R.append({'tc': tc, 'feature': feature, 'data': data, 'expect': expect, 'actual': actual, 'pass': bool(ok)})
    print(f"{tc:5} {'PASS' if ok else 'FAIL'}  {feature}: {actual}")

async def fresh(b, w=1366, h=860, path='/'):
    ctx = await b.new_context(viewport={'width': w, 'height': h})
    pg = await ctx.new_page(); errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    await pg.goto(BASE + path); await pg.wait_for_timeout(700)
    return ctx, pg, errs

async def names(pg):
    return await pg.eval_on_selector_all('#grid .card h3', 'els => els.map(e => e.textContent.trim())')

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        ctx, pg, errs = await fresh(b)
        await pg.fill('#q', 'den ngu'); await pg.wait_for_timeout(300); n = await names(pg)
        rec('TC01', 'Tìm kiếm không dấu', 'Từ khoá "den ngu"', '2 kết quả có nhắc tới đèn ngủ: Đèn ngủ ZUMI và Hộp quà (có đèn ngủ bên trong)', f'{len(n)} kết quả: {", ".join(n)}', len(n) == 2 and any('Đèn ngủ' in x for x in n))
        await pg.fill('#q', ''); await pg.click('#ages [data-age="0-2"]'); await pg.wait_for_timeout(300); n = await names(pg)
        rec('TC02', 'Lọc theo tuổi', 'Chọn 0–2 tuổi', 'Chỉ hiện 3 món cho 0–2 tuổi', f'{len(n)} món: {", ".join(n)}', len(n) == 3)
        await pg.click('#ages [data-age="all"]'); await pg.click('[data-who="karou"]'); await pg.wait_for_timeout(300); n = await names(pg)
        rec('TC03', 'Lọc theo nhân vật', 'Chọn Karou', '5 món của Karou', f'{len(n)} món', len(n) == 5)
        await pg.click('[data-who="all"]'); await pg.select_option('#sort', 'asc'); await pg.wait_for_timeout(300); n = await names(pg)
        rec('TC04', 'Sắp xếp giá', 'Giá thấp đến cao', 'Món đầu là Sổ câu hỏi 159.000 ₫', 'Món đầu: ' + n[0], 'Sổ câu hỏi' in n[0])
        await pg.evaluate("localStorage.setItem('bimora-cart', JSON.stringify({journal:1}))"); await pg.reload(); await pg.wait_for_timeout(600)
        await pg.click('#openCart'); await pg.wait_for_timeout(300); tot = await pg.inner_text('#cartFoot .sum.big')
        rec('TC05', 'Giỏ hàng và phí giao', '1 Sổ câu hỏi (159.000 ₫)', 'Tổng 189.000 ₫ (cộng phí giao 30.000 ₫)', tot.replace('\n', ' '), '189.000' in tot)
        await pg.fill('#cpIn', 'ZUMI10'); await pg.click('#cpForm .btn'); await pg.wait_for_timeout(300); err = await pg.inner_text('#cpErr')
        rec('TC06', 'Mã giảm giá dưới mức tối thiểu', 'ZUMI10 với đơn 159.000 ₫', 'Báo mã áp dụng cho đơn từ 300.000 ₫', err, '300.000' in err)
        await pg.evaluate("localStorage.setItem('bimora-cart', JSON.stringify({lamp:1})); localStorage.setItem('bimora-coupon', JSON.stringify('ZUMI10'))"); await pg.reload(); await pg.wait_for_timeout(600)
        await pg.click('#openCart'); await pg.wait_for_timeout(300); txt = await pg.inner_text('#cartFoot')
        rec('TC07', 'Mã giảm giá hợp lệ', 'ZUMI10 với Đèn ngủ 590.000 ₫', 'Giảm 59.000 ₫, miễn phí giao, tổng 531.000 ₫', ' '.join(l for l in txt.split('\n') if '₫' in l), '59.000' in txt and '531.000' in txt)
        await pg.click('#goCo'); await pg.wait_for_timeout(300); await pg.click('#coForm button.btn'); await pg.wait_for_timeout(200); e1 = await pg.inner_text('#coErr')
        rec('TC08', 'Kiểm tra form đặt hàng', 'Bấm Gửi khi để trống', 'Báo lỗi yêu cầu điền đủ thông tin', e1, 'Vui lòng' in e1)
        await pg.fill('#cn', 'Nguyễn Văn A'); await pg.fill('#cp', 'abc'); await pg.fill('#ca', 'Thái Nguyên'); await pg.click('#coForm button.btn'); await pg.wait_for_timeout(200); e2 = await pg.inner_text('#coErr')
        rec('TC09', 'Số điện thoại sai', 'Điện thoại "abc"', 'Báo lỗi số điện thoại', e2, 'số điện thoại' in e2)
        await pg.fill('#cp', '0912345678'); await pg.click('#coForm button.btn'); await pg.wait_for_timeout(900); h = await pg.inner_text('#coH')
        rec('TC10', 'Gửi đơn ngoài Netlify', 'Đủ thông tin, chạy ở máy cá nhân', 'Hiện nội dung đơn để sao chép (không mất đơn)', h, 'Chưa gửi được' in h)
        await ctx.close()

        ctx, pg, errs2 = await fresh(b); errs += errs2
        await pg.click('.hero [data-gf]'); await pg.click('[data-gfa="0-2"]'); await pg.click('[data-gfa="hi"]'); await pg.click('[data-gfa="bday"]'); await pg.wait_for_timeout(300)
        ids = await pg.eval_on_selector_all('#gf [data-open]', 'els => [...new Set(els.map(e => e.dataset.open))]')
        safe = all(i in ('stacker', 'plush', 'cards') for i in ids)
        rec('TC11', 'Tìm quà cho bé 0–2 tuổi', 'Tuổi 0–2, trên 600 nghìn, sinh nhật', 'Chỉ gợi ý món dành cho 0–2 tuổi', 'Gợi ý: ' + ', '.join(ids), safe)
        await pg.click('#gf [data-close]'); await pg.click('#tb-tu-ghep')
        for i in ['lamp', 'kplush', 'cards']: await pg.click(f'[data-bxp="{i}"]')
        price = await pg.inner_text('#bxP'); dis = await pg.get_attribute('[data-bxp="bag"]', 'disabled')
        rec('TC12', 'Tự ghép hộp quà', 'Đèn ngủ + Thú bông Karou + Thẻ (1.179.000 ₫)', 'Giá hộp 1.061.000 ₫ (giảm 10%)', 'Giá hộp ' + price, '1.061.000' in price)
        rec('TC13', 'Giới hạn 3 món mỗi hộp', 'Chọn thêm món thứ 4', 'Các món còn lại bị khoá', 'Nút Balo bị khoá' if dis is not None else 'Không khoá', dis is not None)
        await pg.click('#bxAdd'); await pg.wait_for_timeout(300); cart = await pg.evaluate("localStorage.getItem('bimora-cart')")
        rec('TC14', 'Thêm hộp vào giỏ', 'Bấm Thêm hộp quà vào giỏ', 'Giỏ có 1 hộp gồm 3 món', cart, 'box-lamp.kplush.cards' in cart)
        await pg.click('#tb-hop-mu'); await pg.evaluate("localStorage.removeItem('bimora-bb')")
        for _ in range(3):
            await pg.click('#bbGo'); await pg.wait_for_timeout(2300)
        d = await pg.get_attribute('#bbGo', 'disabled'); left = await pg.inner_text('#bbLeft')
        rec('TC15', 'Hộp mù: giới hạn lượt', 'Mở 3 lần trong ngày', 'Nút bị khoá, báo hết lượt', left.split('!')[0], d is not None and 'Hết lượt' in left)
        await pg.click('#tb-ten-be'); await pg.fill('#nbI', 'Bông'); await pg.wait_for_timeout(200)
        ch = await pg.eval_on_selector_all('#nbL span', 'els => els.map(e => e.childNodes[0].textContent)')
        rec('TC16', 'Bài hát tên bé', 'Tên "Bông"', '4 nốt: B Ô N G', 'Nốt: ' + ' '.join(ch), ch == ['B', 'Ô', 'N', 'G'])
        await pg.click('#chatBtn', force=True); await pg.wait_for_timeout(300); await pg.fill('#chI', 'ZUMI là ai?'); await pg.press('#chI', 'Enter'); await pg.wait_for_timeout(1800)
        msg = await pg.eval_on_selector_all('#chL .msg.bot', 'els => els.at(-1).textContent')
        rec('TC17', 'Chat khi không có AI', '"ZUMI là ai?" (máy cá nhân, không có /api/chat)', 'Trả lời về nhân vật ZUMI, không nhầm sang đèn ngủ', msg[:70] + '…', 'Wonderbit' in msg)
        await pg.click('[data-lang="en"]'); await pg.wait_for_timeout(200); nav = await pg.inner_text('nav[aria-label=Menu] a')
        rec('TC18', 'Đổi ngôn ngữ', 'Bấm EN', 'Menu chuyển sang tiếng Anh', 'Mục đầu: ' + nav, nav == 'Shop')
        await ctx.close()

        ctx, pg, errs3 = await fresh(b, path='/#phong-mau'); errs += errs3; await pg.wait_for_timeout(300)
        hid = await pg.evaluate("document.querySelector('#tp-phong-mau').hidden")
        rec('TC19', 'Link sâu tới thẻ', 'Mở /#phong-mau', 'Tự mở thẻ Phòng màu', 'Thẻ đang mở' if not hid else 'Thẻ vẫn ẩn', not hid)
        await ctx.close()
        ctx, pg, errs4 = await fresh(b, path='/san-pham/lamp/'); errs += errs4
        await pg.click('#add'); c = await pg.evaluate("localStorage.getItem('bimora-cart')"); t = await pg.title()
        rec('TC20', 'Trang riêng sản phẩm', 'Mở /san-pham/lamp/, bấm Thêm vào giỏ', 'Tiêu đề đúng, giỏ dùng chung có lamp', t + ' · giỏ ' + c, 'Đèn ngủ' in t and 'lamp' in c)
        await ctx.close()
        ctx, pg, errs5 = await fresh(b, 390, 844); errs += errs5
        sw = await pg.evaluate('document.documentElement.scrollWidth'); bn = await pg.is_visible('.bn')
        rec('TC21', 'Giao diện điện thoại', 'Màn hình 390 × 844', 'Không tràn ngang, có thanh điều hướng dưới', f'Chiều rộng trang {sw}px, thanh dưới {"hiện" if bn else "ẩn"}', sw == 390 and bn)
        await ctx.close()
        rec('TC22', 'Không có lỗi JavaScript', 'Toàn bộ các lượt trên', '0 lỗi trên trang', f'{len(errs)} lỗi', len(errs) == 0)
        await b.close()
    pathlib.Path(__file__).with_name('ket-qua.json').write_text(json.dumps(R, ensure_ascii=False, indent=1), encoding='utf-8')
    print(f"\nTổng: {sum(r['pass'] for r in R)}/{len(R)} đạt")

asyncio.run(main())

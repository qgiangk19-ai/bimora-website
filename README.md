# BIMORA Little Cosmos – Website cửa hàng WONDERBITS

Website bán đồ chơi và quà tặng cho mẹ và bé từ series hoạt hình WONDERBITS (nhân vật ZUMI và Karou).

- Link chạy thật: https://bimora.netlify.app
- Hosting: Netlify (tải thư mục `dist` lên bằng Netlify Drop)

## Cấu trúc thư mục

```
bimora-website/
├── dist/                  Website hoàn chỉnh, đưa thẳng lên hosting
│   ├── index.html         Toàn bộ HTML, CSS, JavaScript của trang
│   ├── assets/            Ảnh WebP: nhân vật, sản phẩm (p/), 16 figure Karou (fig/)
│   ├── favicon.svg        Biểu tượng tab
│   ├── og-image.jpg       Ảnh xem trước khi chia sẻ link
│   ├── robots.txt, sitemap.xml
├── netlify/functions/     Hàm chat.mjs (/api/chat) gọi Claude qua Netlify AI Gateway + chat-data.json
├── netlify.toml           Cấu hình Netlify: publish dist/, thư mục functions
└── src/                   Mã nguồn để sửa và build lại
    ├── template.html      Khung giao diện (HTML + CSS + JS), có các chỗ {{DATA}}, {{LD}}, {{DEFS}}, {{SITE}}
    ├── build.py           Dữ liệu sản phẩm, bản dịch, câu hỏi thường gặp + script ghép ra dist/
    ├── tales.py           Dữ liệu và tranh SVG của dòng Ngoại truyện Wonderlandia
    ├── zumi-defs.svg      Hình vẽ SVG của ZUMI dùng cho logo và biểu tượng
    └── static/            File tĩnh được chép nguyên vào dist/
```

## Công nghệ

- HTML, CSS, JavaScript thuần, không dùng framework, không cần cài thư viện để chạy.
- Python 3 (chỉ thư viện chuẩn) để build trang từ dữ liệu: `python src/build.py`.
- Font Google Fonts (Baloo 2, Be Vietnam Pro); ảnh WebP nén để tải nhanh.
- SEO: thẻ meta, Open Graph, dữ liệu cấu trúc Schema.org (Organization, Product), sitemap.

## Cách chạy và chỉnh sửa

1. Xem trang: mở `dist/index.html` bằng trình duyệt (hoặc chạy `python -m http.server` trong thư mục `dist`).
2. Sửa giá, thêm sản phẩm, đổi thông tin liên hệ: sửa `SHOP` và danh sách `P` trong `src/build.py`.
3. Sửa giao diện: sửa `src/template.html`.
4. Build lại: `python src/build.py` → thư mục `dist/` được tạo mới.
5. Đưa lên Netlify: nên liên kết project **bimora** với kho GitHub này (Project configuration → Build & deploy → Link repository) để mỗi lần push là tự deploy và hàm chat AI chạy được. Cách kéo thả thư mục `dist` vẫn dùng được nhưng không có hàm chat AI.

## Tính năng chính

- Mục **Ngoại truyện Wonderlandia**: 6 sản phẩm sưu tầm sắp ra mắt, cảnh minh hoạ có chuyển động dùng hình 3D của Karou và ZUMI, truyện ngắn song ngữ, đăng ký nhận tin khi mở bán (Netlify Forms).
- Trò chơi **Chạm để nghe màu**: sân khấu dùng hình 3D thật của ZUMI và Karou (đã tách nền), 8 màn diễn. ZUMI: chuông rơi đung đưa, gió thổi lá bay làm ZUMI nghiêng, mưa màu thấm vào ZUMI rồi hiện cầu vồng, chim bay đến đậu và hót; quầng sáng quanh ZUMI đổi màu theo âm thanh. Karou đổi đúng tư thế blind box: đá bóng, phóng máy bay giấy nhào lộn, tưới cây cho hoa nở, ngủ gật theo tiếng đồng hồ rồi bật dậy khi chuông reng. Âm thanh tạo bằng Web Audio; có **Bản nhạc màu** ghi lại tối đa 12 lần chạm và phát lại.
- Hộp chat **Hỏi ZUMI**: dùng Claude qua Netlify Function và AI Gateway khi web được deploy từ GitHub; nếu chưa có AI thì tự trả lời theo dữ liệu shop (gợi ý quà theo tuổi, giá, giao hàng, đổi trả, blind box, nhân vật).
- Đầu trang có hạt sáng bay, câu hỏi “What if…?” đổi liên tục, dải chữ chạy.

- Song ngữ Việt / English, nhớ ngôn ngữ đã chọn.
- 12 sản phẩm, lọc theo độ tuổi và nhân vật (ZUMI / Karou), tìm kiếm có dấu hoặc không dấu, sắp xếp theo giá.
- Trang chi tiết sản phẩm với thư viện ảnh nhiều góc (vuốt, mũi tên, ảnh nhỏ, phóng to khi rê chuột), gợi ý tặng kèm.
- Danh sách yêu thích, giỏ hàng (tăng giảm số lượng, mua kèm, thanh miễn phí giao hàng, mã giảm giá).
- Gửi đơn hàng và câu hỏi của bé tự động qua Netlify Forms (cần bật Form detection); nếu không gửi được, trang hiện nội dung đơn để sao chép gửi qua Zalo.
- Bộ lọc độ tuổi, nhân vật, yêu thích, từ khoá kết hợp được với nhau, có nút Xoá bộ lọc.
- Bảng sưu tầm 16 figure Blind Box Karou Series 1 với mẫu bí mật.
- Giới thiệu nhân vật ZUMI, Karou, quy trình “Một Wonderbit ra đời”, video tập 1, góc của mẹ, hỏi đáp, ô gửi câu hỏi của bé.
- Hiệu ứng: hiện dần khi cuộn, ZUMI nhìn theo con trỏ, vòng màu khi chạm, thẻ nghiêng 3D, pháo giấy; tự tắt khi người dùng bật giảm chuyển động.
- Responsive cho điện thoại, có chế độ tối theo cài đặt máy.

## Hạn chế hiện tại

1. **Backend đơn giản:** đơn hàng và câu hỏi gửi qua Netlify Forms, chỉ chạy khi web đặt trên Netlify và đã bật Form detection; shop xem đơn trong trang quản lý Netlify hoặc email thông báo, chưa có hệ thống xử lý đơn và trạng thái đơn.
2. **Chưa thanh toán trực tuyến:** chỉ có COD và chuyển khoản thủ công, chưa tích hợp VNPay, MoMo hay thẻ.
3. **Chưa có quản trị:** không có trang admin, quản lý kho, tài khoản khách hàng hay lịch sử đơn; thêm hoặc sửa sản phẩm phải sửa code rồi build lại.
4. **Dữ liệu mẫu:** giá, phí giao hàng, mã giảm giá ZUMI10, thời gian giao và chính sách đổi trả là số liệu mẫu; thông tin liên hệ (Zalo, email, fanpage) còn trống.
5. **Lưu trữ cục bộ:** giỏ hàng, yêu thích và bảng sưu tầm lưu trong trình duyệt (localStorage), đổi máy hoặc xoá dữ liệu trình duyệt là mất.
6. **Ảnh minh hoạ:** ảnh sản phẩm là ảnh dựng bằng AI, chưa phải ảnh chụp sản phẩm thật.
7. **Chat AI phụ thuộc Netlify:** chỉ chạy khi deploy từ GitHub và tài khoản có AI Gateway; chưa giới hạn số lượt hỏi nên có thể tốn credit nếu bị gọi nhiều.
8. **Ngoại truyện là bản thiết kế:** tranh minh hoạ SVG, giá dự kiến, chưa có ảnh sản phẩm thật.
9. **Video chưa có:** nút xem tập 1 chỉ hiện thông báo “sắp ra mắt”.
10. **SEO hạn chế:** trang đơn (single-page), từng sản phẩm mở bằng `#sp-…` nên Google khó lập chỉ mục riêng từng sản phẩm; sitemap chỉ có một địa chỉ.
11. **Phụ thuộc bên ngoài:** font tải từ Google Fonts; mạng chậm thì chữ hiện font thay thế trong chốc lát.
12. **Kiểm thử:** mới kiểm thử thủ công trên Chrome/Chromium (máy tính và kích thước điện thoại); chưa kiểm thử tự động, chưa thử trên Safari/iPhone thật và chưa đo Lighthouse chính thức.

## Hướng phát triển

- Kết nối backend (ví dụ Firebase, Supabase) hoặc chuyển sang nền tảng thương mại điện tử (Haravan, Sapo, Shopify) để nhận đơn tự động và thanh toán online.
- Trang quản trị sản phẩm, đơn hàng, kho.
- Mỗi sản phẩm một trang riêng để tối ưu SEO; thêm blog “Góc của mẹ”.
- Ảnh chụp sản phẩm thật, video tập 1, dòng sản phẩm Ngoại truyện Wonderlandia.

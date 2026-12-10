# BÁO CÁO GIAI ĐOẠN 2: HOÀN THIỆN CHỨC NĂNG VÀ DỮ LIỆU ĐỘNG
Chưa tích hợp Supabase (đúng yêu cầu). Chưa chuyển sang Giai đoạn 3.

## 1. Trong ZIP có gì
- `Du an cafe/`: dự án đã nâng cấp (chạy ngay được).
- `backup-truoc-giai-doan-2/`: bản gốc nguyên vẹn (SHA-256 khớp 100% với file bạn gửi).
- `kiem-thu/`: kịch bản kiểm thử tự động, kết quả `.json`, ảnh chụp màn hình.
- `HUONG_DAN_CHAY.md`: cách chạy.

## 2. Thay đổi cấu trúc (đã nêu ở kế hoạch)
Thêm thư mục `js/`: `data-service.js` (mọi đọc/ghi dữ liệu đi qua đây, để Giai đoạn 3 chỉ thay phần bên trong), `lofi-rules.js` (quy tắc đặt bàn + chống XSS dùng chung hai trang), `config.js` (tài khoản QR).
Phần JavaScript của `index.html` và `nhanvien.html` được tổ chức lại theo lớp này, **giữ nguyên tên hàm, giao diện và bố cục**. Ba file này không còn truy cập `localStorage` trực tiếp.

## 3. Đã sửa (theo thứ tự ưu tiên của bạn)
| # | Vấn đề (từ báo cáo GĐ1) | Kết quả |
|---|---|---|
| 1 | Khách không đăng ký được (nút trùng tên hàm) | Đã sửa. Thêm kiểm tra tên đăng nhập và chặn `__proto__` |
| 2 | XSS | Đã sửa mọi chỗ in dữ liệu người dùng nhập (đặt bàn, order, menu, kho, hóa đơn, điểm thưởng); địa chỉ ảnh chỉ nhận http/https |
| 3 | Chữ khó đọc | Đã sửa. Quét toàn bộ màn hình (3 trạng thái trang khách, 6 trạng thái trang nhân viên): 0 chỗ dưới chuẩn WCAG AA. Bản gốc bị quét ra 14 chỗ |
| 4 | Quy tắc đặt bàn | Bàn không còn khóa cả ngày: khóa theo khung giờ khách chọn; lưới bàn cập nhật khi đổi ngày/giờ; thêm kiểm tra số người ≤ số chỗ |
| 5 | Thanh toán gộp với trả bàn | Tách làm hai: "Thanh Toán" (tạo hóa đơn, bàn giữ trạng thái "chờ trả bàn") và "Trả Bàn" (chỉ khi hết món chưa thanh toán) |
| 6 | Dòng giảm giá còn hiện sau thanh toán | Đã sửa |
| 7 | Tiền hiển thị lúc dấu phẩy lúc dấu chấm | Thống nhất `vi-VN` (70.000 đ) |
| 8 | Mở `file://` chỉ có 1 món | Đã sửa (có thực đơn dự phòng) |
| 9 | Hai tab nhân viên ghi đè nhau | Mỗi thao tác đọc dữ liệu mới nhất trước khi ghi. Test đã bắt được 1 lỗi ghi đè do chính mình gây ra ở `selectTable` và đã sửa |
| 10 | Đặt 23:30 nhưng sáng không bán được, hoặc thanh toán nhầm đóng lịch của khách khác | Bàn chỉ bị giữ từ 60 phút trước giờ hẹn; thanh toán/trả bàn chỉ đóng lượt đang ngồi |

## 4. Chức năng mới/hoàn thiện
- **QR**: chọn "Chuyển khoản/QR" mở khung hiện số tiền, nội dung chuyển khoản, mã VietQR (khi đã điền `js/config.js`); nhân viên bấm "Đã nhận tiền" mới tạo hóa đơn.
- **Doanh thu**: thêm thẻ tháng này/năm nay, báo cáo theo ngày/tháng/năm, lọc lịch sử hóa đơn (hôm nay/7 ngày/tháng/tất cả), cột phương thức thanh toán, CSV đầy đủ hơn.
- **Kho**: thêm/sửa/xóa nguyên liệu, sửa định mức từng món, lịch sử nhập/xuất, hoàn kho khi xóa món đã pha, cảnh báo khi thiếu nguyên liệu. Thêm nguyên liệu mẫu "Bánh Tiramisu" và định mức cho món số 8.
- **Thực đơn**: thêm món có mô tả/ảnh, khung ảnh thay thế khi không có ảnh; báo hết/xóa món cập nhật ngay trên trang khách đang mở.
- Từ chối order, hủy đặt bàn, điểm thưởng: đã chạy thử.

## 5. Quy tắc mình tự đặt (cần bạn xác nhận)
Hai lượt đặt cùng bàn cách nhau tối thiểu 120 phút (giữ nguyên quy tắc cũ); bàn được giữ từ 60 phút trước giờ hẹn; số người không vượt số chỗ. Đổi con số ở `js/lofi-rules.js`.

## 6. Đã kiểm thử bằng trình duyệt thật (Chromium, qua server cục bộ)
Kết quả lần chạy cuối: **99 mục đạt, 0 mục lỗi**, 6 mục ghi nhận thông tin. Phạm vi: đăng ký/đăng nhập/đăng xuất; quy tắc đặt bàn; XSS; luồng nhận khách → gọi món → pha chế → thanh toán → trả bàn; QR; mã giảm giá; điểm thưởng; từ chối order; hủy đặt bàn; CSV; doanh thu theo kỳ; kho; thực đơn; hai tab nhân viên; tương phản; điện thoại 390px (không tràn ngang); `file://`; **chuyển dữ liệu từ bản cũ sang bản mới** (dữ liệu tạo bằng bản cũ, mở bằng bản mới).
Giờ hệ thống trong test được giả lập (10:00, 17:30) để kiểm quy tắc theo giờ.

## 7. CHƯA kiểm thử / hạn chế của việc kiểm thử
- Chưa thử trên 2 thiết bị thật (bản này lưu trong trình duyệt nên không đồng bộ được; làm ở Giai đoạn 3). Đồng bộ chỉ kiểm giữa các tab cùng trình duyệt.
- Mã QR: mình kiểm đường dẫn VietQR được tạo đúng (số tiền, nội dung); **máy chủ VietQR được giả lập** vì môi trường không có mạng, nên chưa xem được ảnh QR thật.
- Chỉ chạy Chromium; chưa thử Safari/Firefox, giao diện điện thoại mới kiểm không tràn ngang.
- Ảnh món (Unsplash) không tải được trong môi trường test, nên chưa kiểm hiển thị ảnh thật.

## 8. Lỗi/hạn chế CÒN TỒN TẠI (hẹn Giai đoạn 3-4)
1. Giả vai trò nhân viên bằng console vẫn vào được trang nhân viên (cần Supabase Auth + RLS).
2. Mật khẩu nhân viên viết cứng trong code; mật khẩu khách lưu chữ thường trong trình duyệt.
3. Giá món trong order do trình duyệt khách gửi lên, có thể bị sửa (cần kiểm tra ở server).
4. Dữ liệu chưa đồng bộ giữa các thiết bị.
5. Thực đơn mặc định và danh sách bàn còn viết ở nhiều nơi; `tables.json` vẫn chưa được dùng. Sẽ gom về database.
6. Mã giảm giá viết cứng trong code.
7. Người đã dùng bản cũ: kho cũ không có "Bánh Tiramisu"; bấm "Thêm nguyên liệu" mã NL05 nếu muốn dùng định mức món bánh.

## 9. Cần bạn quyết định
- Thông tin ngân hàng: đã điền **DEMO** trong `js/config.js` (VCB · 0123456789 · LOFI CAFE DEMO). Đây không phải tài khoản thật, chỉ dùng để trình diễn; đừng chuyển tiền thật vào mã QR này. Khi dùng thật hãy thay bằng tài khoản của quán.
- Xác nhận quy tắc ở mục 5.
- Xác nhận để bắt đầu Giai đoạn 3 (Supabase).

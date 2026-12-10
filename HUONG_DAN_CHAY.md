# Cách chạy website LOFI CAFÉ trên máy bạn

## Cách 1: VS Code + Live Server (dễ nhất)
1. Giải nén file ZIP.
2. Mở VS Code → File → Open Folder → chọn thư mục `Du an cafe`.
3. Cài tiện ích **Live Server** (biểu tượng ô vuông bên trái → gõ "Live Server" → Install).
4. Chuột phải vào `index.html` → **Open with Live Server**.
5. Trang nhân viên: đăng nhập tab "Nhân viên" (tài khoản `nhanvien` / `lofi2026`).

## Cách 2: dùng Python (nếu đã cài Python)
Mở Terminal trong thư mục `Du an cafe`, chạy: `python -m http.server 8000`
rồi mở trình duyệt: http://localhost:8000/index.html

## Lưu ý quan trọng
- Nên chạy bằng Live Server/Python như trên. Mở file trực tiếp (file://) vẫn hiện thực đơn mẫu nhưng không khuyến khích.
- Trang khách và trang nhân viên phải mở **cùng một trình duyệt và cùng địa chỉ**. `localhost:5500` và `127.0.0.1:5500` được tính là hai nơi khác nhau, dữ liệu sẽ không chung.
- Dữ liệu vẫn lưu trong trình duyệt nên chưa đồng bộ giữa 2 thiết bị (việc của Giai đoạn 3).
- Muốn xóa sạch dữ liệu thử: F12 → Application → Local Storage → Clear.
- Tài khoản mẫu: khách `khachhang` / `lofi2026`; nhân viên `nhanvien` / `lofi2026`.
- Để hiện mã QR chuyển khoản: mở `js/config.js`, điền `bankId`, `accountNo`, `accountName` của quán.

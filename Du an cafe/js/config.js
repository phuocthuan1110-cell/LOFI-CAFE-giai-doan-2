/* ============================================================
   LOFI CAFÉ · CẤU HÌNH TÀI KHOẢN NHẬN CHUYỂN KHOẢN QR
   Điền thông tin ngân hàng THẬT của quán để nhân viên hiển thị mã QR VietQR khi thanh toán.
   - bankId: mã ngân hàng (ví dụ 'VCB', 'MB', 'ACB', 'TCB', 'BIDV', 'TPB') hoặc mã BIN 6 số
   - accountNo: số tài khoản
   - accountName: tên chủ tài khoản (viết hoa, không dấu)
   Để trống thì hệ thống chỉ hiện số tiền + nội dung, nhân viên vẫn bấm "Đã nhận tiền" được.
   ĐÂY LÀ THÔNG TIN CÔNG KHAI (số tài khoản nhận tiền), tuyệt đối KHÔNG ghi mật khẩu hay khóa bí mật vào đây.
   ============================================================ */
/* >>> THÔNG TIN DEMO cho báo cáo/thuyết trình. Đây KHÔNG phải tài khoản thật. <<<
   Khi dùng thật, thay bằng tài khoản ngân hàng của quán. */
window.LOFI_BANK = { bankId: 'VCB', accountNo: '0123456789', accountName: 'LOFI CAFE DEMO' };

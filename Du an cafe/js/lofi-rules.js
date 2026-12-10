/* ============================================================
   LOFI CAFÉ · QUY TẮC DÙNG CHUNG (lofi-rules.js)
   Quy tắc đặt bàn + hàm tiện ích, dùng cho cả trang khách và nhân viên
   để hai bên luôn hiểu giống nhau.
   ============================================================ */
(function () {
  'use strict';
  var R = {
    BOOKING_GAP_MIN: 120,   // hai lượt đặt cùng bàn, cùng ngày phải cách nhau tối thiểu 120 phút
    HOLD_BEFORE_MIN: 60,    // bàn được "giữ" cho khách từ 60 phút trước giờ hẹn
    ACTIVE: ['upcoming', 'booked', 'serving'],

    pad: function (n) { return String(n).padStart(2, '0'); },
    dateKey: function (d) { d = d || new Date(); return d.getFullYear() + '-' + R.pad(d.getMonth() + 1) + '-' + R.pad(d.getDate()); },
    validTime: function (t) { return typeof t === 'string' && /^\d{2}:\d{2}$/.test(t); },
    mins: function (t) { return R.validTime(t) ? Number(t.slice(0, 2)) * 60 + Number(t.slice(3, 5)) : 0; },
    nowMins: function () { var d = new Date(); return d.getHours() * 60 + d.getMinutes(); },

    /* Chống chèn mã HTML (XSS): luôn dùng khi đưa chữ do người dùng nhập vào innerHTML */
    esc: function (v) {
      return String(v == null ? '' : v).replace(/[&<>"']/g, function (c) {
        return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
      });
    },
    /* Chỉ cho phép địa chỉ ảnh http/https hoặc data:image */
    safeUrl: function (u) {
      u = String(u == null ? '' : u).trim();
      return /^(https?:\/\/|data:image\/)/i.test(u) ? u : '';
    },
    noAccent: function (s) { return String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/đ/g, 'd').replace(/Đ/g, 'D'); },

    /* Tìm lượt đặt cùng bàn, cùng ngày, cách giờ hẹn mới dưới 120 phút */
    findConflict: function (bookings, tableId, date, time, ignoreId) {
      return bookings.find(function (b) {
        return String(b.tableId) === String(tableId) && b.date === date && R.validTime(b.time) &&
          R.ACTIVE.indexOf(b.status) >= 0 && b.id !== ignoreId &&
          Math.abs(R.mins(b.time) - R.mins(time)) < R.BOOKING_GAP_MIN;
      });
    },
    /* Lượt đặt này có đang "giữ" bàn ngay lúc này không?
       - serving: khách đã ngồi -> có
       - booked: chỉ giữ bàn từ 60 phút trước giờ hẹn (đặt 23:30 thì sáng sớm bàn vẫn bán được) */
    holdsNow: function (b) {
      if (b.status === 'serving') return true;
      if (b.status !== 'booked') return false;
      var today = R.dateKey();
      if (b.date && b.date < today) return true;     // lượt đặt cũ chưa xử lý -> nhân viên cần Hủy/Hoàn tất
      if (b.date && b.date > today) return false;
      if (!R.validTime(b.time)) return true;
      return R.nowMins() >= R.mins(b.time) - R.HOLD_BEFORE_MIN;
    }
  };
  window.LofiRules = R;
})();

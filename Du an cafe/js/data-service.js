/* ============================================================
   LOFI CAFÉ · LỚP DỮ LIỆU TRUNG GIAN (data-service.js)
   ------------------------------------------------------------
   Toàn bộ việc đọc/ghi dữ liệu của website đều đi qua file này.
   Giai đoạn 2: dữ liệu vẫn lưu trong trình duyệt (localStorage).
   Giai đoạn 3: chỉ cần thay phần bên trong file này bằng Supabase,
   các màn hình (index.html, nhanvien.html) không phải viết lại.
   ============================================================ */
(function () {
  'use strict';
  var K = {
    customers: 'lofiCustomers',   // tài khoản khách
    bookings:  'lofiBookings',    // đặt bàn
    orders:    'lofiOrders',      // order khách gửi
    state:     'lofiCafeState',   // giỏ từng bàn, hóa đơn, kho, thực đơn...
    loyalty:   'lofiLoyalty'      // điểm thưởng
  };
  var S = { role: 'lofiRole', name: 'lofiName', cart: 'lofiGuestCart', lastOrder: 'lofiLastOrder' };

  function readJson(store, key, fallback) {
    try { var v = JSON.parse(store.getItem(key)); return v == null ? fallback : v; }
    catch (e) { return fallback; }
  }
  function writeJson(store, key, value) {
    try { store.setItem(key, JSON.stringify(value)); return true; }
    catch (e) { console.error('Không lưu được dữ liệu', key, e); return false; }
  }

  var LofiData = {
    KEYS: K,
    hasOwn: function (obj, key) { return Object.prototype.hasOwnProperty.call(obj, key); },

    /* ----- Phiên đăng nhập (mất khi đóng tab) ----- */
    getSession: function () { return { role: sessionStorage.getItem(S.role), name: sessionStorage.getItem(S.name) }; },
    setSession: function (role, name) { sessionStorage.setItem(S.role, role); sessionStorage.setItem(S.name, name); },
    clearSession: function () { sessionStorage.removeItem(S.role); sessionStorage.removeItem(S.name); },

    /* ----- Giỏ tạm của khách & order gần nhất ----- */
    getGuestCart: function () { var c = readJson(sessionStorage, S.cart, []); return Array.isArray(c) ? c : []; },
    saveGuestCart: function (cart) { writeJson(sessionStorage, S.cart, cart); },
    getLastOrderId: function () { return sessionStorage.getItem(S.lastOrder); },
    setLastOrderId: function (id) { sessionStorage.setItem(S.lastOrder, id); },

    /* ----- Tài khoản khách ----- */
    getCustomers: function () { var c = readJson(localStorage, K.customers, {}); return (c && typeof c === 'object' && !Array.isArray(c)) ? c : {}; },
    saveCustomers: function (obj) { return writeJson(localStorage, K.customers, obj); },

    /* ----- Điểm thưởng ----- */
    getLoyalty: function () { var l = readJson(localStorage, K.loyalty, {}); return (l && typeof l === 'object' && !Array.isArray(l)) ? l : {}; },
    saveLoyalty: function (obj) { return writeJson(localStorage, K.loyalty, obj); },

    /* ----- Đặt bàn ----- */
    getBookings: function () { var b = readJson(localStorage, K.bookings, []); return Array.isArray(b) ? b : []; },
    saveBookings: function (list) { return writeJson(localStorage, K.bookings, list); },
    /* đặt bàn "Sắp tới" tự chuyển thành "Đã đặt" khi đến ngày */
    promoteBookings: function (todayKey) {
      var list = this.getBookings(), changed = false;
      list.forEach(function (b) { if (b.status === 'upcoming' && b.date <= todayKey) { b.status = 'booked'; changed = true; } });
      if (changed) this.saveBookings(list);
      return changed;
    },

    /* ----- Order khách gửi ----- */
    getOrders: function () { var o = readJson(localStorage, K.orders, []); return Array.isArray(o) ? o : []; },
    saveOrders: function (list) { return writeJson(localStorage, K.orders, list); },

    /* ----- Trạng thái chung (giỏ, hóa đơn, kho, thực đơn, bàn đã thanh toán...) ----- */
    getState: function () { var s = readJson(localStorage, K.state, {}); return (s && typeof s === 'object' && !Array.isArray(s)) ? s : {}; },
    saveState: function (state) { return writeJson(localStorage, K.state, state); },

    /* ----- Lắng nghe thay đổi từ tab/trang khác (cùng trình duyệt) ----- */
    onChange: function (callback) { window.addEventListener('storage', function (e) { callback(e.key); }); }
  };
  window.LofiData = LofiData;
})();

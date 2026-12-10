from common import *
e=Env('2026-12-09T10:00:00'); reqs=[]
def mock(route):
    reqs.append(route.request.url)
    route.fulfill(status=200,content_type='image/png',body=bytes.fromhex('89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c4890000000d49444154789c6360000002000001e221bc330000000049454e44ae426082'))
try:
    e.ctx.route('https://img.vietqr.io/**',mock)
    s=e.staff(); s.click('#table-container .table-box >> nth=0'); s.click('#pos-menu-container .menu-card >> nth=1'); s.select_option('#payMethod','Chuyển khoản/QR')
    s.click('button[onclick="sendToBar()"]'); s.click('button[onclick="checkoutOrder()"]'); s.wait_for_timeout(300)
    rec('Q5','Cấu hình demo từ js/config.js: khung QR có ảnh và đúng thông tin demo',bool(reqs) and 'VCB-0123456789' in reqs[0] and 'amount=35000' in reqs[0] and 'LOFI%20CAFE%20DEMO' in reqs[0],reqs[:1])
    rec('Q5b','Khung QR hiện số tài khoản và tên chủ tài khoản demo','0123456789' in s.inner_text('#qrBody') and 'LOFI CAFE DEMO' in s.inner_text('#qrBody'),s.inner_text('#qrBody').replace('\n',' | '))
    s.click('button[onclick="confirmQrPaid()"]'); s.wait_for_timeout(150)
    rec('Q5c','Xác nhận đã nhận tiền -> tạo hóa đơn QR',st(s,'lofiCafeState')['transactions'][0]['method']=='Chuyển khoản/QR' and not e.errs,e.errs)
finally: e.close()

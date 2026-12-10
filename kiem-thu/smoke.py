from common import *
e=Env()
try:
    g=e.page('index.html'); n=g.locator('#productGrid .product').count()
    rec('S1','index tải, 8 món',n==8,n)
    s=e.staff(); rec('S2','nhanvien tải không lỗi JS',not e.errs and 'nhanvien' in s.url,e.errs)
    print(s.inner_text('#table-container')[:200].replace('\n',' | '))
finally: e.close()

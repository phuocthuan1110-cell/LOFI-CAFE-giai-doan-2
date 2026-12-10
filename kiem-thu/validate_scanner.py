# Kiểm chứng chính công cụ quét tương phản: chạy trên BẢN GỐC (trước khi sửa) phải phát hiện lỗi
import subprocess,time,re
from playwright.sync_api import sync_playwright
src=open('part2.py',encoding='utf-8').read(); js=re.search(r'CONTRAST_JS=r"""(.*?)"""',src,re.S).group(1)
srv=subprocess.Popen(['python3','-m','http.server','8767'],cwd='/home/claude/work/p2/backup-truoc-giai-doan-2',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1366,'height':900}); pg.goto('http://localhost:8767/index.html'); pg.evaluate("sessionStorage.setItem('lofiRole','staff')"); pg.goto('http://localhost:8767/nhanvien.html'); pg.wait_for_timeout(500)
    pg.click('#table-container .table-box >> nth=0'); r=pg.evaluate(js); print('BẢN GỐC (trước sửa): phát hiện',len({(x['text'],x['el']) for x in r}),'chỗ thiếu tương phản, ví dụ:',[(x['text'],x['ratio']) for x in r][:5]); b.close()
srv.terminate()

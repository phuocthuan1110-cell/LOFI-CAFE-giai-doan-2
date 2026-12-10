from common import *
CONTRAST_JS=r"""()=>{
 const parse=c=>{const m=c.match(/rgba?\(([^)]+)\)/);if(!m)return null;const p=m[1].split(',').map(parseFloat);return{r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1}};
 const over=(f,b)=>({r:f.r*f.a+b.r*(1-f.a),g:f.g*f.a+b.g*(1-f.a),b:f.b*f.a+b.b*(1-f.a),a:1});
 const bgOf=el=>{const L=[];let e=el;while(e){const c=parse(getComputedStyle(e).backgroundColor);if(c&&c.a>0)L.push(c);if(c&&c.a>=1)break;e=e.parentElement}let b={r:255,g:255,b:255,a:1};for(let i=L.length-1;i>=0;i--)b=over(L[i],b);return b};
 const lum=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c.r)+.7152*f(c.g)+.0722*f(c.b)};
 const out=[],seen=new Set(),w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT);
 while(w.nextNode()){const n=w.currentNode;if(!n.textContent.trim())continue;const el=n.parentElement;if(!el||seen.has(el))continue;seen.add(el);
  if(el.closest('script,style,noscript'))continue;
  const r=el.getBoundingClientRect();if(!r.width||!r.height)continue;const cs=getComputedStyle(el);if(cs.visibility==='hidden')continue;
  if(el.closest('button:disabled'))continue;
  const fg0=parse(cs.color);if(!fg0)continue;const bg=bgOf(el),fg=over(fg0,bg);
  const a=lum(fg),b=lum(bg),ratio=(Math.max(a,b)+.05)/(Math.min(a,b)+.05);
  const size=parseFloat(cs.fontSize),bold=parseInt(cs.fontWeight)>=700,large=size>=24||(size>=18.66&&bold);
  if(ratio<(large?3:4.5))out.push({text:n.textContent.trim().slice(0,38),ratio:+ratio.toFixed(2),color:cs.color,bg:`rgb(${Math.round(bg.r)},${Math.round(bg.g)},${Math.round(bg.b)})`,el:el.tagName.toLowerCase()+(el.className&&typeof el.className==='string'?'.'+el.className.split(' ')[0]:'')})}
 return out}"""
e=Env('2026-12-09T10:00:00')
try:
    s=e.staff()
    # ===== F. Doanh thu theo ngày/tháng/năm =====
    s.evaluate("""()=>{const st=LofiData.getState();const mk=(y,m,d,h,min,total,disc)=>({id:'HDT'+y+m+d+h+min,tableId:'1',tableName:'Trong nhà 01',timestamp:new Date(y,m-1,d,h,min).toISOString(),total,subtotal:total+disc,discount:disc,method:'Tiền mặt',items:[{name:'Bạc Xỉu Sài Gòn',qty:1,price:total}]});
      st.transactions=[mk(2026,12,9,9,30,50000,5000),mk(2026,12,9,9,45,30000,0),mk(2026,12,1,12,0,40000,0),mk(2026,11,15,12,0,100000,0),mk(2025,6,10,12,0,200000,0)];LofiData.saveState(st)}""")
    s.reload(); s.wait_for_timeout(500); s.click('nav button:has-text("Doanh Thu")')
    t=lambda i:s.inner_text(i).replace('\xa0',' ')
    rec('F1','Doanh thu hôm nay = 80.000đ, 2 đơn',t('#total-revenue-text')=='80.000 đ' and t('#total-orders-text')=='2 đơn',(t('#total-revenue-text'),t('#total-orders-text')))
    rec('F2','Doanh thu THÁNG này = 120.000đ (chức năng mới)',t('#month-revenue-text')=='120.000 đ',t('#month-revenue-text'))
    rec('F3','Doanh thu NĂM nay = 220.000đ (chức năng mới)',t('#year-revenue-text')=='220.000 đ',t('#year-revenue-text'))
    s.select_option('#rrMode','day'); rec('F4','Báo cáo theo ngày: 4 ngày',s.locator('#rrBody tr').count()==4,s.locator('#rrBody tr').count())
    s.select_option('#rrMode','month'); rows=[r.replace('\xa0',' ') for r in s.locator('#rrBody tr').all_inner_texts()]
    rec('F5','Báo cáo theo tháng: 3 tháng, Tháng 12/2026 = 120.000đ (3 đơn)',len(rows)==3 and 'Tháng 12/2026' in rows[0] and '120.000 đ' in rows[0] and '3' in rows[0],rows)
    s.select_option('#rrMode','year'); rows=[r.replace('\xa0',' ') for r in s.locator('#rrBody tr').all_inner_texts()]
    rec('F6','Báo cáo theo năm: Năm 2026 = 220.000đ (4 đơn), Năm 2025 = 200.000đ',len(rows)==2 and 'Năm 2026' in rows[0] and '220.000 đ' in rows[0] and '200.000 đ' in rows[1],rows)
    cnt={}
    for f in ['today','7d','month','all']: s.select_option('#histFilter',f); cnt[f]=s.locator('#revenue-table-body tr').count()
    rec('F7','Lọc lịch sử hóa đơn: hôm nay 2 · 7 ngày 2 · tháng 3 · tất cả 5',cnt=={'today':2,'7d':2,'month':3,'all':5},cnt)
    s.select_option('#histFilter','all'); rec('F8','Lịch sử có cột phương thức thanh toán','Tiền mặt' in s.inner_text('#revenue-table-body'),'')
    # ===== G. Kho =====
    s.click('nav button:has-text("Quản Lý Kho")')
    def inv(code): return next((x for x in st(s,'lofiCafeState')['inventory'] if x['code']==code),None)
    e.answers[:]=['a b']; s.click('button[onclick="addInventoryItem()"]'); s.wait_for_timeout(100)
    rec('G1','Thêm nguyên liệu: mã sai định dạng bị từ chối',inv('A B') is None and 'Mã chỉ gồm' in e.dlg[-1][1],e.dlg[-1])
    e.answers[:]=['nl06','Đường cát','kg','10','2']; s.click('button[onclick="addInventoryItem()"]'); s.wait_for_timeout(150)
    rec('G2','Thêm nguyên liệu mới NL06 (10 kg)',inv('NL06') and inv('NL06')['qty']==10,inv('NL06'))
    e.answers[:]=['NL06']; s.click('button[onclick="addInventoryItem()"]'); s.wait_for_timeout(100)
    rec('G3','Thêm mã trùng bị từ chối','đã tồn tại' in e.dlg[-1][1],e.dlg[-1])
    e.answers[:]=['Đường cát trắng','3']; s.click('#inventory-table-body tr:has-text("NL06") button:has-text("Sửa")'); s.wait_for_timeout(100)
    rec('G4','Sửa tên và mức cảnh báo',inv('NL06')['name']=='Đường cát trắng' and inv('NL06')['min']==3,inv('NL06'))
    e.answers[:]=['5']; s.click('#inventory-table-body tr:has-text("NL06") button:has-text("Nhập")'); s.wait_for_timeout(100)
    rec('G5','Nhập thêm 5 -> tồn 15',inv('NL06')['qty']==15,inv('NL06')['qty'])
    e.answers[:]=['20']; s.click('#inventory-table-body tr:has-text("NL06") button:has-text("Xuất")'); s.wait_for_timeout(100)
    rec('G6','Xuất vượt tồn kho bị từ chối',inv('NL06')['qty']==15 and 'vượt quá' in e.dlg[-1][1],e.dlg[-1])
    e.answers[:]=['NL01:0.02, NL06:0.1']; s.click('#recipe-table-body tr:has-text("Espresso Phin") button'); s.wait_for_timeout(100)
    rec('G7','Sửa định mức món Espresso (thêm NL06)',len(st(s,'lofiCafeState')['recipes']['1'])==2,st(s,'lofiCafeState')['recipes']['1'])
    e.answers[:]=['ZZ9:1']; s.click('#recipe-table-body tr:has-text("Espresso Phin") button'); s.wait_for_timeout(100)
    rec('G8','Định mức có mã không tồn tại bị từ chối',len(st(s,'lofiCafeState')['recipes']['1'])==2 and 'Không có mã' in e.dlg[-1][1],e.dlg[-1])
    def make(card_nth,table_nth=0):
        s.click('nav button:has-text("Bán Hàng")'); s.click(f'#table-container .table-box >> nth={table_nth}'); s.click(f'#pos-menu-container .menu-card >> nth={card_nth}')
        s.click('button[onclick="sendToBar()"]'); s.click('nav button:has-text("Phục Vụ Món")'); s.click('#serve-board button:has-text("Bắt đầu pha")'); s.wait_for_timeout(100)
    make(0)
    rec('G9','Pha Espresso: trừ NL01 0.02 và NL06 0.1 theo định mức mới',abs(inv('NL06')['qty']-14.9)<1e-9 and abs(inv('NL01')['qty']-14.98)<1e-9,(inv('NL01')['qty'],inv('NL06')['qty']))
    s.click('nav button:has-text("Bán Hàng")'); s.click('#cart-items-box button:has-text("Xóa")'); s.wait_for_timeout(150)
    log=st(s,'lofiCafeState')['stockLog']
    rec('G10','Xóa món đã pha -> HOÀN kho đúng số lượng (lỗi kho đã sửa)',abs(inv('NL06')['qty']-15)<1e-9 and abs(inv('NL01')['qty']-15)<1e-9 and any('Hoàn kho' in x['reason'] for x in log),(inv('NL01')['qty'],inv('NL06')['qty']))
    e.answers[:]=['NL04:5']; s.click('nav button:has-text("Quản Lý Kho")'); s.click('#recipe-table-body tr:has-text("Trà Đào") button'); s.wait_for_timeout(100)
    n=len([d for d in e.dlg if d[0]=='confirm']); make(3)
    cf=[d for d in e.dlg if d[0]=='confirm'][n:]
    rec('G11','Thiếu nguyên liệu khi pha -> hỏi xác nhận; tồn kho không âm','Không đủ nguyên liệu' in str(cf) and inv('NL04')['qty']==0,(cf,inv('NL04')['qty']))
    make(7)
    rec('G12','Món 8 (Bánh Tiramisu) giờ có định mức, trừ NL05 10 -> 9',inv('NL05')['qty']==9,inv('NL05')['qty'])
    s.click('nav button:has-text("Quản Lý Kho")'); n=len(e.dlg); s.click('#inventory-table-body tr:has-text("NL06") button:has-text("Xóa")'); s.wait_for_timeout(150)
    rec('G13','Xóa nguyên liệu: cảnh báo món đang dùng; xóa khỏi kho và định mức','Espresso' in e.dlg[n][1] and inv('NL06') is None and all(c!='NL06' for c,_ in st(s,'lofiCafeState')['recipes']['1']),e.dlg[n][1][:100])
    rec('G14','Lịch sử nhập/xuất kho có ghi chép',s.locator('#stock-log-body tr').count()>=6,s.locator('#stock-log-body tr').count())
    # ===== H. Thực đơn =====
    s.click('nav button:has-text("Quản Lý Thực Đơn")'); g=e.page('index.html')
    e.answers[:]=['Bánh <b>Flan</b>','25000','Bánh','Mềm mịn','javascript:alert(1)']
    s.click('button[onclick="addMenuItem()"]'); s.wait_for_timeout(200)
    it=[m for m in st(s,'lofiCafeState')['menu'] if 'Flan' in m['name']]
    rec('H1','Thêm món mới: ảnh javascript: bị bỏ, món vẫn được tạo',len(it)==1 and it[0]['img']=='' and it[0]['price']==25000 and it[0]['desc']=='Mềm mịn',it)
    rec('H2','Tên món chứa HTML hiển thị nguyên văn trong bảng quản lý','<b>Flan</b>' in s.inner_text('#admin-menu-table-body'),'')
    g.wait_for_timeout(300)
    gt=g.inner_text('#productGrid'); rec('H3','Trang khách thấy món mới NGAY (không cần tải lại), có khung ảnh thay thế','<b>Flan</b>' in gt and g.locator('#productGrid .noimg').count()==1,g.locator('#productGrid .noimg').count())
    e.answers[:]=['Bánh Flan caramel','27000','Bánh','Mềm mịn thơm béo']; s.click('#admin-menu-table-body tr:has-text("Flan") button:has-text("Sửa")'); s.wait_for_timeout(150)
    it=[m for m in st(s,'lofiCafeState')['menu'] if 'Flan' in m['name']][0]
    rec('H4','Sửa món (tên, giá, mô tả)',it['name']=='Bánh Flan caramel' and it['price']==27000 and it['desc']=='Mềm mịn thơm béo',it)
    s.click('#admin-menu-table-body tr:has-text("Flan") button:has-text("Báo hết")'); g.wait_for_timeout(300)
    rec('H5','Báo hết -> trang khách đang mở cập nhật ngay "Hết món"','Hết món' in g.inner_text('#productGrid'),'')
    n=len(e.dlg); g.evaluate("addGuestCart(%d)"%it['id']); rec('H6','Khách không thêm được món đã hết','đã hết' in e.dlg[n][1],e.dlg[n])
    s.click('#admin-menu-table-body tr:has-text("Flan") button:has-text("Xóa")'); s.wait_for_timeout(150)
    rec('H7','Xóa món khỏi thực đơn',not any('Flan' in m['name'] for m in st(s,'lofiCafeState')['menu']),'')
    # ===== I. Hai tab nhân viên =====
    A=e.staff(); B=e.staff()
    A.click('#table-container .table-box >> nth=5'); A.click('#pos-menu-container .menu-card >> nth=1'); A.wait_for_timeout(250)
    B.evaluate("tableCarts={};transactionHistory=[];paidTables={}")  # giả lập tab B bị lỡ sự kiện, dữ liệu trong bộ nhớ đã cũ
    B.click('#table-container .table-box >> nth=8'); B.click('#pos-menu-container .menu-card >> nth=2'); B.wait_for_timeout(250)
    carts=st(A,'lofiCafeState')['carts']
    rec('I1','Hai tab nhân viên: thao tác của tab B không ghi đè dữ liệu tab A (lỗi ghi đè đã sửa)',len(carts.get('3',[]))==1 and len(carts.get('4',[]))==1,{k:len(v) for k,v in carts.items() if v})
    A.wait_for_timeout(300); rec('I2','Tab A tự cập nhật hiển thị bàn của tab B (đồng bộ)','Đang phục vụ' in A.locator('#table-container .table-box').nth(8).inner_text(),A.locator('#table-container .table-box').nth(8).inner_text().replace('\n',' '))
    # ===== J. Tương phản =====
    allf=[]
    gi=e.page('index.html'); gi.wait_for_timeout(400)
    def scan(pg,label):
        r=pg.evaluate(CONTRAST_JS); uniq={(x['text'],x['el']):x for x in r}.values()
        for x in uniq: allf.append((label,x))
        return len(list(uniq))
    scan(gi,'index/trang chủ')
    gi.click('#accountBtn'); gi.wait_for_timeout(150); scan(gi,'index/đăng nhập'); gi.evaluate("closeAuth()")
    gi.evaluate("addGuestCart(2)"); gi.evaluate("openCart()"); gi.wait_for_timeout(150); scan(gi,'index/giỏ món'); gi.evaluate("closeCart()")
    S=e.staff(); S.click('#table-container .table-box >> nth=0'); S.click('#pos-menu-container .menu-card >> nth=1'); scan(S,'nhanvien/bán hàng')
    for sec in ['Phục Vụ Món','Quản Lý Kho','Doanh Thu','Thực Đơn']:
        S.click(f'nav button:has-text("{sec}")'); S.wait_for_timeout(120); scan(S,'nhanvien/'+sec)
    S.click('nav button:has-text("Bán Hàng")'); S.evaluate("window.LOFI_BANK={};openQrModal()"); S.wait_for_timeout(100); scan(S,'nhanvien/khung QR')
    info('J0','Số phần tử chữ được quét độ tương phản','index 3 trạng thái + nhân viên 6 trạng thái')
    rec('J1','Không còn chữ nào dưới chuẩn tương phản WCAG AA (4,5 cho chữ thường, 3 cho chữ lớn)',len(allf)==0,[ (l,x['text'],x['ratio']) for l,x in allf][:8])
    # ===== K. Điện thoại & file:// & bảo mật còn tồn tại =====
    mctx=e.br.new_context(viewport={'width':390,'height':844}); mp=mctx.new_page(); mp.goto(BASE+'index.html'); mp.wait_for_timeout(500)
    w=mp.evaluate("[document.documentElement.scrollWidth,window.innerWidth]"); rec('K1','Điện thoại 390px: trang khách không bị tràn ngang',w[0]<=w[1]+1,w)
    mp.screenshot(path='/home/claude/work/p2/test/mobile_guest.png')
    mp.evaluate("LofiData.setSession('staff','NV')"); mp.goto(BASE+'nhanvien.html'); mp.wait_for_timeout(500); w=mp.evaluate("[document.documentElement.scrollWidth,window.innerWidth]")
    info('K2','Điện thoại 390px: trang nhân viên (scrollWidth, innerWidth)',w); 
    fp=e.ctx.new_page(); fp.goto('file://'+PROJECT+'/index.html'); fp.wait_for_timeout(600)
    rec('K3','Mở bằng file:// vẫn hiện đủ 8 món (lỗi #8 đã sửa)',fp.locator('#productGrid .product').count()==8,fp.locator('#productGrid .product').count())
    c2=e.br.new_context(); b2=c2.new_page(); b2.goto(BASE+'nhanvien.html'); b2.wait_for_timeout(400)
    rec('K4','Chưa đăng nhập vào nhanvien.html -> bị chuyển về trang chủ','index.html' in b2.url,b2.url)
    b2.goto(BASE+'index.html'); b2.evaluate("sessionStorage.setItem('lofiRole','staff')"); b2.goto(BASE+'nhanvien.html'); b2.wait_for_timeout(400)
    info('K5','CÒN TỒN TẠI (cố ý để Giai đoạn 3-4): giả vai trò bằng console vẫn vào được trang nhân viên','nhanvien.html' in b2.url)
    b2.goto(BASE+'pos.html'); b2.wait_for_timeout(400); info('K6','pos.html (đã đăng nhập giả) chuyển hướng tới',b2.url)
    rec('K7','Không có lỗi JavaScript trong phần 2',not e.errs,e.errs[:3])
    json.dump([[l,x] for l,x in allf],open('/home/claude/work/p2/test/contrast_fail.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
finally:
    save('results_part2'); e.close()

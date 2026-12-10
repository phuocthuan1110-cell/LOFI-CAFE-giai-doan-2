from common import *
e=Env('2026-12-09T10:00:00')
try:
    g=e.page('index.html'); g.fill('#bookingTime','23:30'); g.click('#guestTableGrid .table-choice >> nth=0'); g.fill('#bookingName','Nguyễn Văn An'); g.fill('#bookingPhone','0905123456'); g.fill('#bookingGuests','2'); g.click('#bookingForm button[type=submit]'); g.wait_for_timeout(200)
    g.evaluate("document.getElementById('booking').scrollIntoView()"); g.wait_for_timeout(300); g.screenshot(path='shot_guest_booking.png')
    s=e.staff(); s.click('#table-container .table-box >> nth=3'); s.click('#pos-menu-container .menu-card >> nth=1'); s.click('#pos-menu-container .menu-card >> nth=2')
    s.click('button[onclick="sendToBar()"]'); s.evaluate("window.scrollTo(0,300)"); s.wait_for_timeout(200); s.screenshot(path='shot_staff_pos.png')
    s.click('nav button:has-text("Quản Lý Kho")'); s.wait_for_timeout(200); s.screenshot(path='shot_staff_inventory.png',full_page=True)
finally: e.close()

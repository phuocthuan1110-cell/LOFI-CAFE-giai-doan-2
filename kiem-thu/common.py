import subprocess, time, json, datetime, collections
from playwright.sync_api import sync_playwright
BASE='http://localhost:8766/'
PROJECT='/home/claude/work/p2/Du an cafe'
R=[]
def rec(i,name,ok,detail=''):
    R.append([i,name,'PASS' if ok else 'FAIL',str(detail)[:300]]); print(('PASS' if ok else 'FAIL'),i,name,'|',str(detail)[:200],flush=True)
def info(i,name,detail=''):
    R.append([i,name,'INFO',str(detail)[:300]]); print('INFO',i,name,'|',str(detail)[:200],flush=True)
class Env:
    def __init__(s,now='2026-12-09T10:00:00',vp=(1366,900)):
        s.srv=subprocess.Popen(['python3','-m','http.server','8766'],cwd=PROJECT,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
        s.p=sync_playwright().start(); s.br=s.p.chromium.launch()
        s.ctx=s.br.new_context(viewport={'width':vp[0],'height':vp[1]}); s.ctx.set_default_timeout(6000)
        s.ctx.clock.install(time=datetime.datetime.fromisoformat(now))
        s.answers=[]; s.dlg=[]; s.errs=[]
    def hook(s,pg):
        def d(dl):
            s.dlg.append((dl.type,dl.message[:140]))
            if dl.type=='prompt':
                v=s.answers.pop(0) if s.answers else None
                dl.accept(v if v is not None else dl.default_value)
            else: dl.accept()
        pg.on('dialog',d)
        pg.on('pageerror',lambda e:s.errs.append(str(e)[:200]))
        return pg
    def page(s,url=None):
        pg=s.hook(s.ctx.new_page())
        if url: pg.goto(BASE+url); pg.wait_for_timeout(500)
        return pg
    def staff(s):
        g=s.page('index.html'); g.evaluate("LofiData.setSession('staff','Nhân viên')"); g.goto(BASE+'nhanvien.html'); g.wait_for_timeout(600); return g
    def close(s):
        s.br.close(); s.p.stop(); s.srv.terminate()
def st(pg,key): return json.loads(pg.evaluate(f"localStorage.getItem('{key}')||'null'"))
def save(name): json.dump(R,open(f'/home/claude/work/p2/test/{name}.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)

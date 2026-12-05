"""v136: 말다툼 말리기 — 둘 다 등잔불 이상 +1/+1 · 하나만 +1/−1 · 둘 다 아래 −1/−1"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.joinComp('oswin');K.joinComp('kasimir');K.S.loc='base'}")
    def run(ao,ak):
        E(pg,f"()=>{{const K=window.__k2;K.S.aff.oswin={ao};K.S.aff.kasimir={ak};const d=DUO.find(x=>x.id==='osKas');K.SCENE.duoM('t',d,'오스윈','카시미르')}}")
        t=pg.inner_text('#ov');pg.click('#ov.on button:has-text("자리를 뜬다")');pg.wait_for_timeout(50)
        return E(pg,"window.__k2.S.aff.oswin")-ao,E(pg,"window.__k2.S.aff.kasimir")-ak,t
    o,k,t=run(45,45);assert (o,k)==(1,1),(o,k)
    o,k,t=run(45,20);assert (o,k)==(1,-1) and '기울기' in t,(o,k,t)
    o,k,t=run(20,20);assert (o,k)==(-1,-1) and '끼어드실 일은' in t,(o,k,t)
    j=E(pg,"window.__k2.S.jr.slice(-1)[0]");print(j)
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

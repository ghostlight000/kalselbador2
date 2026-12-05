"""v128: 넝마 시장이 2막부터 보인다 · 서리이끼를 묘지 북쪽 비석에서 바로 모은다"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
def win(pg):
    pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.evaluate("()=>{const G=window.__k2.G;G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0)}");pg.evaluate("window.__k2.bact('atk')")
    pg.wait_for_function('!window.__k2.G.on',timeout=10000)
def until(pg,txt):
    for _ in range(5):
        if pg.locator(f'#ov.on button:has-text("{txt}")').count():return
        if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri')
        pg.wait_for_timeout(300)
def go(pg,loc):E(pg,f"()=>{{const K=window.__k2;K.S.loc='{loc}';K.render()}}")
def step(pg,c,a):pg.click(f'.M button[data-c={c}][data-a={a}]')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    # 넝마 시장: 피트가 사라지지 않아도 2막부터 보인다
    assert E(pg,"window.__k2.PL.rag.hide(window.__k2.S)")
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.eda=1;K.S.acad=1;K.render()}");assert not E(pg,"window.__k2.PL.rag.hide(window.__k2.S)")
    # 서리이끼: 묘지 북쪽 비석에서 바로 모은다
    E(pg,"()=>{const K=window.__k2;K.sxStart('moss');K.S.loc='grave';K.render()}")
    if pg.locator('#ov.on .btn').count():pg.locator('#ov.on .btn').last.click()
    assert pg.locator('.M button[data-c=sxcol][data-a=moss]').count()==1,pg.inner_text('.M')[:400]
    assert '(0/3)' in pg.inner_text('.M button[data-c=sxcol]')
    pg.click('.M button[data-c=sxcol]');t=pg.inner_text('#ov');assert '서리이끼' in t and '마르타에게' in t,t;okpop(pg)
    assert E(pg,"window.__k2.S.inv.moss")>=3 and E(pg,"window.__k2.sxQ('moss').i")==1
    assert pg.locator('.M button[data-c=sxcol]').count()==0
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

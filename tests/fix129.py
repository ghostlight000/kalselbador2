"""v129: 곁가지 막힘 점검에서 고친 것 — 보존실 · 시작 조건 · 고해소"""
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
    # 보존실: 오스윈이 없어도 깨어난 뒤 보인다
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.acad=1;K.S.comps=[];K.render()}");assert E(pg,"window.__k2.PL.pres.hide(window.__k2.S)")
    E(pg,"()=>{const K=window.__k2;K.S.mg=1;K.render()}");assert not E(pg,"window.__k2.PL.pres.hide(window.__k2.S)")
    # 이름 없는 종 · 두 어머니는 변두리로 가는 길이 열린 뒤에 시작한다
    assert not E(pg,"window.__k2.SX.bell.hook.when(window.__k2.S)") and not E(pg,"window.__k2.SX.bottle.hook.when(window.__k2.S)")
    E(pg,"()=>{window.__k2.S.outs=1}");assert E(pg,"window.__k2.SX.bell.hook.when(window.__k2.S)") and E(pg,"window.__k2.SX.bottle.hook.when(window.__k2.S)")
    # 상복 입은 신부 첫 단계 단추는 고해소에
    assert E(pg,"window.__k2.SX.bride.steps[0].at")=='confess'
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

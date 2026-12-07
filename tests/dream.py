"""v089: 예전의 베렌 꿈 V1~V3 · 할데온 회랑 다섯"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
E=lambda pg,x:pg.evaluate(x)
def act(pg,c):
    E(pg,"()=>{const K=window.__k2;K.S.hp=1;K.render()}");pg.click(f".M button[data-c={c}]");pg.wait_for_function("!window.__k2.S.act",timeout=20000);pg.wait_for_timeout(700)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.joinComp('oswin');K.S.party='oswin';K.grantBase();K.EV0=null}")
    for _ in range(8):
        pg.wait_for_timeout(120)
        if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri')
        else:break
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{loc:'base',h2:0,a3:0});K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_timeout(600);assert '분필 가루' not in pg.inner_text('body'),'2막 후반 전에는 없음'
    E(pg,"()=>{const K=window.__k2;K.S.h2=1;K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("분필 가루")',timeout=8000);t=pg.inner_text('#ov');assert '손등이 내 손등' in t and '오스윈' in t,t
    choose(pg,'손을 씻는다');okpop(pg);assert E(pg,"window.__k2.S.drm[1]")==1
    E(pg,"()=>{const K=window.__k2;K.S.h2=3;K.S.h2s={ledger:2};K.S.fix.study=1;K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_timeout(600);assert pg.locator('#ov.on h2:has-text("한 박자")').count()==0,'서재가 있으면 책 읽기에서'
    act(pg,'read');
    for _ in range(4):
        if pg.locator('#ov.on h2:has-text("한 박자")').count():break
        if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri')
        pg.wait_for_timeout(500)
    assert '서재 등잔' in pg.inner_text('#ov');choose(pg,'창을 마주 본다');okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.S.h2=6;K.S.aw1=1;K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("선생님 이름")',timeout=8000);t=pg.inner_text('#ov');assert '일곱 갈래' in t and '유리 조각' in t,t
    choose(pg,'이불을 걷는다');okpop(pg);assert E(pg,"window.__k2.S.drm[3]")==1
    act(pg,'rest');okpop(pg);pg.wait_for_timeout(600);assert pg.locator('#ov.on').count()==0 or '선생님' not in pg.inner_text('#ov')
    # 옛 저장: 하그를 끝낸 기록(hq=3)에서도 회랑이 열린다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{hq:3,hm:1,archM:1,eda:1,a2:2,h2:0,loc:'confess'});delete K.S.hdq;K.S.jr=[{t:1,x:'하그에게 주문책을 돌려주었다.'}];K.save();K.load();K.render()}")
    assert E(pg,"window.__k2.S.hdq")==0 and E(pg,"window.__k2.S.hq")==3
    assert pg.locator('.M button[data-c=hald]').count()==1
    print('dream ok',errs);assert not errs
    b.close()

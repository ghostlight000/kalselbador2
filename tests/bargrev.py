"""v092: 정체가 밝혀진 뒤 바르그 영입"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
def listen(pg):
    for _ in range(12):
        if pg.locator('#ov.on button:has-text("말없이 듣는다")').count():choose(pg,'말없이 듣는다')
        else:break
def win(pg):
    pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.evaluate("()=>{const G=window.__k2.G;G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0)}");pg.evaluate("window.__k2.bact('atk')")
    pg.wait_for_function('!window.__k2.G.on',timeout=10000);okpop(pg)
def win2(pg,tgt):
    pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.evaluate("()=>{const G=window.__k2.G;G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0)}");pg.evaluate("window.__k2.bact('atk')")
    pg.wait_for_function('!window.__k2.G.on',timeout=10000);pg.wait_for_timeout(400)
    for _ in range(4):
        if tgt in pg.inner_text('#ov') or pg.locator('#pv.on').count():break
        if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri')
        pg.wait_for_timeout(400)
def skipcine(pg):
    pg.wait_for_selector('#pv.on .eo',timeout=8000);assert pg.locator('#pv .eo').count()==1
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);assert '엔딩' in pg.inner_text('#pv');pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
E=lambda pg,x:pg.evaluate(x)
def act(pg,c):
    E(pg,"()=>{const K=window.__k2;K.S.hp=1;K.render()}");pg.click(f".M button[data-c={c}]");pg.wait_for_function("!window.__k2.S.act",timeout=20000);pg.wait_for_timeout(700)
def go(pg,loc,party):E(pg,f"()=>{{const K=window.__k2;K.S.loc='{loc}';K.S.party='{party}';K.render()}}")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('eno');K.joinComp('kasimir');K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,eda:1,acad:1,fac:1,mg:1,mgh:'hide',rev:1,revd:1,a2:6,h2:5,orx:{kasimir:1,ibre:1},mgt:{kasimir:1,ibre:1},rvt:{kasimir:1,ibre:1},loc:'base'});K.S.vis.academy=1;K.render()}")
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{rev:1,revd:1,a2:6,loc:'docks',party:'kirien'});delete K.S.bk;K.S.dec={};K.SCENE.bargN()}")
    t=pg.inner_text('#ov');assert '냄새가 같다' in t and '왜 끼어든 거지' not in t,t
    choose(pg,'기억은 없어');assert '한 대 칠 줄' in pg.inner_text('#ov');choose(pg,'함께 저택으로')
    for _ in range(4):
        pg.wait_for_timeout(200)
        if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri')
    assert E(pg,"window.__k2.S.bk")=='stay' and 'barg' in E(pg,"window.__k2.S.comps")
    E(pg,"()=>{const K=window.__k2;K.S.loc='base';K.S.party='barg';K.render();K.CMD.talk('barg')}");pg.wait_for_timeout(300)
    t=pg.inner_text('#ov');assert '이십 년이다. 말 한마디 없이' not in t and not E(pg,"(window.__k2.S.left||{}).barg"),t[:300]
    # 거절했다가 부두 창고에서 다시
    E(pg,"()=>{const K=window.__k2;K.S.comps=K.S.comps.filter(c=>c!=='barg');delete K.S.bk;K.S.dec={barg:1};K.S.loc='docks';K.SCENE.bargAgain()}")
    assert '모르는 척했을 뿐' in pg.inner_text('#ov');choose(pg,'저택에서 지내라')
    assert E(pg,"window.__k2.S.bk")=='stay'
    # 밝혀지기 전에는 그대로
    E(pg,"()=>{const K=window.__k2;K.S.revd=0;delete K.S.bk;K.SCENE.bargN()}");assert '왜 끼어든 거지' in pg.inner_text('#ov')
    print(errs);assert not errs;print('ALL OK')
    b.close()

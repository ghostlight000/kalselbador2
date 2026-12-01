"""v091: 카시미르 「붉은 물의 처음」 · 바르그·에노 「3번 천막의 사람들」"""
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
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('barg');K.joinComp('eno');K.joinComp('kasimir');K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,eda:1,acad:1,fac:1,mg:1,mgh:'hide',rev:1,revd:1,a2:6,h2:5,orx:{kasimir:1,ibre:1},mgt:{kasimir:1,ibre:1},rvt:{kasimir:1,ibre:1},loc:'base'});K.S.vis.academy=1;K.render()}")
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{a3:1,h2:6,rev:1,rvt:{kasimir:1,eno:1,barg:1,kirien:1},zq:4,zqe:'age',bq:3,nq:4,nqe:'live',mgt:{eno:1,barg:1,kasimir:1,kirien:1},bk:'stay',kr:0,bn:0,loc:'base',party:'kasimir'});['furn','silver','under','rag'].forEach(k=>K.S.vis[k]=1);K.render()}")
    E(pg,"()=>window.__k2.CMD.talk('kasimir')");choose(pg,'붉은 병과 촛대');listen(pg);t=pg.inner_text('#ov');assert '한 사람만 살렸고요' in t,t
    choose(pg,'너도 살고 싶었던 거야');listen(pg);assert '3번 노' in pg.inner_text('#ov');choose(pg,'촛불을 끈다');assert E(pg,'window.__k2.S.kr')==1
    go(pg,'furn','kasimir');pg.click('.M button[data-c=kr2]');t=pg.inner_text('#ov');assert '한 사람 몫만' in t and '일곱 매듭 승인' in t,t;choose(pg,'맞선다');win2(pg,'늙은 집사');choose(pg,'기록실을 나선다');assert E(pg,'window.__k2.S.kr')==2
    go(pg,'silver','oswin');assert pg.locator('.M button[data-c=kr3]').is_disabled()
    go(pg,'silver','kasimir');pg.click('.M button[data-c=kr3]');t=pg.inner_text('#ov');assert '연소로 기금' in t and '잔을 내려놓았습니다' in t,t
    choose(pg,'카시미르가 직접');assert '기금 출자를 끊었다' in pg.inner_text('#ov');choose(pg,'언덕을 내려간다');assert E(pg,'window.__k2.S.kr')==3 and E(pg,'window.__k2.S.kre')=='self'
    go(pg,'base','barg');E(pg,"()=>window.__k2.CMD.talk('eno')");pg.wait_for_timeout(300)
    if pg.locator('#ov.on button:has-text("다른 이야기를 한다")').count():choose(pg,'다른 이야기를 한다')
    choose(pg,'물길의 목소리들');listen(pg);assert '털이 다 검어요' in pg.inner_text('#ov');choose(pg,'같이 가자');choose(pg,'이야기를 마친다');assert E(pg,'window.__k2.S.bn')==1
    go(pg,'under','barg');pg.click('.M button[data-c=bn2]');t=pg.inner_text('#ov');assert '하스' in t and '모레크' in t and '리오' in t,t;choose(pg,'말을 걸어 봐');choose(pg,'맞선다');win2(pg,'고개를 돌린다');assert '넝마 시장' in pg.inner_text('#ov');choose(pg,'물길을 나선다')
    go(pg,'rag','barg');pg.click('.M button[data-c=bn3]');assert '늑대 냄새' in pg.inner_text('#ov');choose(pg,'한 방울을 돌려준다');assert '놋단추' in pg.inner_text('#ov');choose(pg,'시장을 나선다')
    assert E(pg,'window.__k2.S.bn')==3 and E(pg,'window.__k2.S.bne')=='give'
    print(errs);assert not errs;print('ALL OK')
    b.close()

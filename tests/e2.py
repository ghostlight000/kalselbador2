"""v090: 3막 「둘째 판」 E1~E5 · 꿈 V4~V6 · 「불 꺼진 회랑」"""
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
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('ibre');K.joinComp('kasimir');K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,eda:1,acad:1,fac:1,mg:1,mgh:'hide',rev:1,revd:1,a2:6,h2:5,orx:{kasimir:1,ibre:1},mgt:{kasimir:1,ibre:1},rvt:{kasimir:1,ibre:1},loc:'base'});K.S.vis.academy=1;K.render()}")
    base="()=>{const K=window.__k2;Object.assign(K.S,{a3:1,a3h:1,h2:6,abel:'i',amn:null,rq:3,rqId:'oswin',taken:null,hdq:5,hald:0,br:5,idM:1,n7:7,n7s:1,e2:0,c3:0,r3a:1,r3b:1,route:null,end:null,loc:'base',party:'kasimir',rom:null,magp:3,rvt:{kirien:1,ibre:1,kasimir:1},mgt:{kirien:1,ibre:1,kasimir:1},aff:Object.assign(K.S.aff,{kirien:40,ibre:40,kasimir:40})});['dome','barracks','furn','square','under'].forEach(k=>K.S.vis[k]=1);K.render()}"
    E(pg,base)
    go(pg,'inn','kasimir');assert pg.locator('.M button[data-c=c3a]').count()==0,'둘째 판 전에는 마지막 잔이 없다'
    assert E(pg,"window.__k2.MS.find(m=>m[4]===3&&!m[2](window.__k2.S))[0]")=='끝 소절'
    go(pg,'base','kasimir');pg.click('.M button[data-c=e21]');t=pg.inner_text('#ov');assert '돔' in t and '끝 소절은 선생님한테' in t and '끝 소절을 삼켰습니다' in t,t
    choose(pg,'따라 부른다');assert '두 음절' in pg.inner_text('#ov');choose(pg,'악보를 접는다');assert E(pg,'window.__k2.S.e2')==1
    go(pg,'street','kasimir');pg.click('.M button[data-c=e22]');t=pg.inner_text('#ov');assert '손등에 작은 흉' in t and '같은 줄에' in t,t;choose(pg,'고맙다고 한다');choose(pg,'등잔 아래를 떠난다')
    assert E(pg,'window.__k2.S.e2')==2 and E(pg,'window.__k2.S.vis.grave')==1
    go(pg,'grave','kasimir');pg.click('.M button[data-c=e23]');choose(pg,'맞선다');win2(pg,'둘째 자리');t=pg.inner_text('#ov');assert '숙소 보관' in t and '오르빌' in t,t;choose(pg,'꼬리표를 챙긴다');assert E(pg,'window.__k2.S.e2')==3
    E(pg,"()=>{const K=window.__k2;K.S.idS=2;K.render()}")
    go(pg,'barracks','kasimir');pg.click('.M button[data-c=e24]');t=pg.inner_text('#ov');assert '처음으로 하는 거짓말' in t and '회색 옷 양반' in t,t;choose(pg,'고맙다');choose(pg,'꾸러미를 품에 넣는다')
    assert E(pg,'window.__k2.S.e2')==4 and E(pg,'window.__k2.S.idS')==3
    E(pg,"()=>{const K=window.__k2;K.S.dv4='a';K.render()}")
    go(pg,'outskirts','kasimir');pg.click('.M button[data-c=e25]');t=pg.inner_text('#ov');assert '오르빌, 열 살' in t and '같은 길이' in t and '다섯째 음' in t and '노래가 그친 이유' in t,t
    choose(pg,'품에 넣는다');choose(pg,'천막을 나선다');assert E(pg,'window.__k2.S.e2')==5 and E(pg,'window.__k2.S.e2p')=='keep'
    go(pg,'inn','kasimir');assert pg.locator('.M button[data-c=c3a]').count()==1
    # 이데른 흔들림이 없으면 금고를 턴다 / 하나면 발치에 던진다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{e2:3,idS:0});K.render()}")
    go(pg,'barracks','kasimir');pg.click('.M button[data-c=e24]');assert '반듯하고 차갑다' in pg.inner_text('#ov');choose(pg,'맞선다');win2(pg,'헝겊');choose(pg,'담을 넘는다');assert E(pg,'window.__k2.S.e2')==4
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{e2:3,idS:1});K.render()}")
    pg.click('.M button[data-c=e24]');assert '보지 못했다' in pg.inner_text('#ov');choose(pg,'꾸러미를 줍는다');assert E(pg,'window.__k2.S.e2')==4 and E(pg,'window.__k2.S.idS')==2
    # 꿈 V4~V6
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{e2:3,dv4:null,drm:{1:1,2:1,3:1},loc:'base'});K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("들었다 듣지 못했다")',timeout=8000);t=pg.inner_text('#ov');assert '너는 들었다. 듣지 못했다' in t,t
    choose(pg,'대답한다');assert '그 소리였다' in pg.inner_text('#ov');okpop(pg);assert E(pg,'window.__k2.S.dv4')=='a' and E(pg,'window.__k2.S.drm[4]')==1
    act(pg,'rest');okpop(pg);pg.wait_for_timeout(600);assert pg.locator('#ov.on h2:has-text("일곱 의자의 방")').count()==0,'둘째 판 전에는 V5 없음'
    E(pg,"()=>{const K=window.__k2;K.S.e2=5;K.render()}")
    act(pg,'rest');okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("일곱 의자의 방")',timeout=8000);t=pg.inner_text('#ov');assert '흰 흉이 일곱 줄' in t and '판이 뜨거워진다' in t,t;choose(pg,'손을 쥔다');okpop(pg)
    act(pg,'rest');okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("돌아오라")',timeout=8000);t=pg.inner_text('#ov');assert '돌아와. 돌아오라.' in t,t;choose(pg,'끝까지 듣는다');assert '이미 오고 있다' in pg.inner_text('#ov');okpop(pg)
    assert E(pg,'window.__k2.S.drm[6]')==1
    # 불 꺼진 회랑
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{c3:4,hc:0,hcA:null,hald:0,route:null});K.render()}")
    go(pg,'base','kasimir');assert pg.locator('.M button[data-c=c3r]').count()==0,'회랑 전에는 세 통의 부름이 없다'
    assert E(pg,"window.__k2.MS.find(m=>m[4]===3&&!m[2](window.__k2.S))[0]")=='불 꺼진 회랑'
    go(pg,'church','kasimir');pg.click('.M button[data-c=hcv]');t=pg.inner_text('#ov');assert '선생님을 내놓으라고' in t and '붉은 앙금' in t and '어느 쪽에 서겠습니까' in t and '첫 병' in t,t
    choose(pg,'불을 키우는 쪽에 설게');assert '첫 불씨' in pg.inner_text('#ov');choose(pg,'회랑을 나선다')
    assert E(pg,'window.__k2.S.hc')==1 and E(pg,'window.__k2.S.hald')==1
    go(pg,'base','kasimir');pg.click('.M button[data-c=c3r]');assert '그 말로 화로를 다시 지폈습니다' in pg.inner_text('#ov');choose(pg,'아직 정하지 않는다')
    E(pg,"()=>window.__k2.SCENE.c3fire()");assert '판을 꽂자' in pg.inner_text('#ov')
    # 옛 저장: 마지막 잔을 지났으면 둘째 판을 건너뛰고 길을 골랐으면 회랑도 건너뛴다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{c3:4,route:'ret'});delete K.S.e2;delete K.S.hc;K.save();K.load();K.render()}")
    assert E(pg,'window.__k2.S.e2')==5 and E(pg,'window.__k2.S.hc')==1
    print(errs);assert not errs;print('ALL OK')
    b.close()

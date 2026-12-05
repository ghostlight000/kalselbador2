"""v130: 한 목표에 길 여럿 — 2막 공급 검사실 · 정화자 숙소 · 장로의 천막"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
def go(pg,k):pg.eval_on_selector(f'.map .node[data-a={k}]',"e=>e.dispatchEvent(new MouseEvent('click',{bubbles:true}))");choose(pg,'간다');pg.wait_for_function(f"window.__k2.S.loc==='{k}'",timeout=10000);pg.wait_for_timeout(650);(pg.is_visible('#ov.on h2:has-text("대성당")') and (choose(pg,'고개를 숙인다'),choose(pg,'대성당을 나선다')));(pg.is_visible('#ov.on h2:has-text("문 앞의 상자")') and (choose(pg,'서랍 깊이'),choose(pg,'서랍을 닫는다')))
def win(pg):
    pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.evaluate("()=>{const G=window.__k2.G;G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0)}");pg.evaluate("window.__k2.bact('atk')")
    pg.wait_for_function('!window.__k2.G.on',timeout=10000);okpop(pg)
def drain(pg):
    for _ in range(8):
        if pg.locator('#ov.on button:has-text("말없이 듣는다")').count():choose(pg,'말없이 듣는다')
        else:break
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');E(pg,"window.__k2.endBattle('tut')");okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;['kirien','oswin','ibre','kasimir','barg','eno'].forEach(k=>K.joinComp(k));K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.grantPit();}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.S.eda=1;K.S.acad=1;K.S.vis.academy=1;K.S.mg=1;K.S.mgh='open';K.S.oq=4;K.S.fac=1;K.S.oq0=1;K.S.aevT=Date.now();K.S.archM=1;K.S.gift=1;K.S.coin=5;K.S.loc='insp';K.render()}")
    if pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1')
    # 검사실: 키리엔과 · 동전 없음 → 두 길 다 흐림
    pg.click('button[data-c=a2a]');t=pg.inner_text('#ov');assert '오스윈과 함께라면' in t and '동전 30이 있어야 한다' in t,t
    assert pg.locator('#ov.on button:has-text("오스윈이 학술원")').is_disabled();choose(pg,'물러난다')
    E(pg,"()=>{const K=window.__k2;K.S.party='oswin';K.render()}");xp=E(pg,"window.__k2.S.xp")
    pg.click('button[data-c=a2a]');choose(pg,'오스윈이 학술원 검사관 서식을 꺼낸다');t=pg.inner_text('#ov');assert '감사 사본' in t and '징수 명단' in t and '경험 +15' in t,t;okpop(pg)
    s=E(pg,"window.__k2.S");assert s['a2']==1 and s['pth']['a2osw']==1 and s['xp']>xp
    # 숙소: 그림자의 길로 숨어들면 경계가 오르지 않는다
    E(pg,"()=>{const K=window.__k2;K.S.party='kirien';K.S.loc='barracks';K.render()}");pg.click('button[data-c=a2e]');assert pg.locator('#ov.on button:has-text("담장 그늘로")').is_disabled();choose(pg,'물러난다')
    E(pg,"()=>{const K=window.__k2;K.S.tk=Object.assign(K.S.tk||{},{p_light:1});K.render()}");pg.click('button[data-c=a2e]');choose(pg,'담장 그늘로 숨어든다');t=pg.inner_text('#ov');assert '숫자 사이에 끼어' in t and '운반 일지' in t,t;okpop(pg)
    assert E(pg,"window.__k2.S.a2s.bar")==1 and E(pg,"window.__k2.S.a2q.bar")==1
    E(pg,"()=>{const K=window.__k2;K.S.loc='confess';K.render()}");pg.click('button[data-c=a2d]');assert '장부부터 덮는다' not in pg.inner_text('#ov');choose(pg,'노인을 말린다');okpop(pg)
    # 장로의 천막: 노래를 끝까지 들었으면 투리의 노래로
    E(pg,"()=>{const K=window.__k2;K.S.loc='outskirts';K.render()}");pg.click('button[data-c=a2b]');choose(pg,'노래를 끝까지 듣는다');okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.S.loc='elder';K.render()}");pg.click('button[data-c=a2c]');t=pg.inner_text('#ov');assert '바르그나 이브레와 함께라면' in t,t
    choose(pg,'투리와 아이들이 노래를 시작한다');t=pg.inner_text('#ov');assert '이름에 묻힌다' in t and '재의 형제단' in t,t;okpop(pg)
    assert E(pg,"window.__k2.S.a2s.camp")==2 and E(pg,"window.__k2.S.pth.a2song")==1
    # ---- 2막 후반 · 3막 (장면을 바로 연다)
    S0="()=>{const K=window.__k2;K.S.a2=6;K.S.rev=1;K.S.h2=2;K.S.h2s={ledger:1};K.S.taken=null;K.render()}"
    E(pg,S0);E(pg,"()=>{const K=window.__k2;K.S.party='ibre';K.S.loc='furn';K.render()}");E(pg,"window.__k2.SCENE.furn()")
    t=pg.inner_text('#ov');assert '동전 40이 있어야 한다' in t and '장부를 거리에 뿌렸다면' in t,t
    choose(pg,'이브레가 줄 앞으로 나선다');t=pg.inner_text('#ov');assert '결투장의 3번' in t and '집게' in t and '국자가 바닥을 구르자' not in t,t
    assert pg.locator('#ov.on button:has-text("맞선다")').count()==1;E(pg,"()=>{window.__k2.EV0&&0}")
    E(pg,"()=>{const K=window.__k2;K.S.party='kasimir';K.S.hald=0;K.S.loc='grave';K.render()}");E(pg,"window.__k2.SCENE.e23()")
    assert pg.locator('#ov.on button:has-text("목자의 손님")').is_disabled();choose(pg,'카시미르가 하인 묘역 길로 이끈다');t=pg.inner_text('#ov');assert '하인들만 압니다' in t and '회수 — 둘째 자리' in t,t
    E(pg,"()=>{const K=window.__k2;K.S.party='kirien';K.S.mgB='h';K.S.loc='docks';K.render()}");E(pg,"window.__k2.SCENE.n7d()")
    choose(pg,'녹슨 닻 여관 지하 통로로 간다');t=pg.inner_text('#ov');assert '밀수 통로' in t and '운반 일지' in t,t
    E(pg,"()=>{const K=window.__k2;K.S.party='eno';K.S.loc='base';K.render()}");E(pg,"window.__k2.SCENE.n7w()")
    choose(pg,'에노가 물을 달랜다');t=pg.inner_text('#ov');assert '겨울 시대 돌로 쌓은 수로' in t,t
    E(pg,"()=>{const K=window.__k2;K.S.party='kirien';K.S.n7p={};K.S.pth.furnIb=1;K.S.loc='furn';K.render()}");E(pg,"window.__k2.SCENE.n7p()")
    choose(pg,'일꾼이 먼저 알아본다');t=pg.inner_text('#ov');assert '줄을 흩던 사람' in t and '노르엘' in t,t
    assert E(pg,"window.__k2.S.n7p.furn")==1
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

"""v128: 4막 열린 판 — 갈래마다 2부 단계를 순서 없이 · 순서가 남기는 장면"""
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
    # ---- 목자의 길 2부
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{night:3,a3:1,c3:4,route:'shep',sh:2,hg:1,shW:1,shC:1,shI:1,shE1:1,shCt:1,shBl:1,bd:2,hald:3,end:null,loc:'docks'});K.render()}")
    o=E(pg,"window.__k2.shOpen()");assert o==['walk','sh2','acad','alley','ulrik'],o
    r=E(pg,"routeStep0(window.__k2.S)");assert '2부' in r[0] and '꺼진 등의 골목 — 가스등 거리' in r[1] and '형제단 토벌' in r[1] and '5가지' in r[1],r
    # 골목 먼저 → 거래에서 골목이 떠오른다
    go(pg,'street');step(pg,'shx','alley');choose(pg,'아이를 함께 데운다');okpop(pg)
    assert E(pg,"window.__k2.shOpen()")==['bottle'];E(pg,"()=>{const K=window.__k2;K.S.bd=3;K.render()}")
    go(pg,'academy');step(pg,'shx','acad');assert '등 열둘이다' in pg.inner_text('#ov');choose(pg,'아무도 내주지 않는다');okpop(pg)
    # 토벌 먼저 → 도둑맞은 병은 맨발 노인이 돌려준다
    go(pg,'chapel');step(pg,'shx','ulrik');t=pg.inner_text('#ov');assert '병은 돌려주었다' not in t;choose(pg,'물러난다')
    E(pg,"window.__k2.SCENE.shuW()");okpop(pg);assert E(pg,"window.__k2.S.shU")==1
    E(pg,"()=>{const K=window.__k2;K.S.sh=3;K.S.shGf=1;K.S.bd=4;K.render()}")
    o=E(pg,"window.__k2.shOpen()");assert o==['walk','theft'],o
    E(pg,"window.__k2.SCENE.shthE()");t=pg.inner_text('#ov');assert '맨발 노인' in t and '회색 옷에 끌려갔소' in t,t;okpop(pg)
    # 2부를 다 끝내야 3부(겨울의 기록)
    E(pg,"()=>{const K=window.__k2;K.S.shWk=3;K.S.bd=5;K.render()}");assert E(pg,"window.__k2.shOpen()")==['winter'],E(pg,"window.__k2.shOpen()")
    assert E(pg,"window.__k2.S.r4o")==['alley','acad','ulrik'],E(pg,"window.__k2.S.r4o")
    L=E(pg,"R4EP('shepF')");assert any('꺼진 골목에서 살아난 아이' in x for x in L) and any('멈춘 노의 거리' in x for x in L),L
    # ---- 돌아오는 이의 길 2부
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{route:'ret',sh:0,rt:2,rtM:1,rburn:[],fmd:9,end:null,loc:'sanat'});K.render()}")
    o=E(pg,"window.__k2.rtOpen()");assert o==['tent','lesson','raid','rt2','spell','chase'],o
    step(pg,'rtx','raid');choose(pg,'맞선다');win(pg);until(pg,'이름을 지어 준다');choose(pg,'이름을 지어 준다');okpop(pg)
    go(pg,'outskirts');assert pg.locator('.M button[data-c=rtx][data-a=tent]').count()==1 and pg.locator('.M button[data-c=rt2]').count()==1
    step(pg,'rtx','tent');assert '이름을 지어 주던 걸 봤다' in pg.inner_text('#ov');choose(pg,'끈을 다시');okpop(pg)
    go(pg,'street');step(pg,'rtx','chase');assert '표본실 침입' in pg.inner_text('#ov')
    choose(pg,'물러난다')
    # ---- 불을 끄는 길 2부
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{route:'ext',rt:0,xt:2,xtK:1,xdk:['street','square'],xf:{},end:null,loc:'furn'});K.render()}")
    o=E(pg,"window.__k2.xtOpen()");assert o==['curfew','dockv','acadv','xt2'],o
    pg.click('.M button[data-c=xt2]');assert '어느 관도 아직 식지 않았다' in pg.inner_text('#ov');choose(pg,'맞선다');win(pg);until(pg,'@@');
    assert E(pg,"window.__k2.S.xt")==3
    o=E(pg,"window.__k2.xtOpen()");assert o==['curfew','dockv','acadv'],o
    go(pg,'docks');step(pg,'xtx','dockv');assert '3번 노가 꺼진 뒤라' in pg.inner_text('#ov')
    assert E(pg,"window.__k2.S.r4o")[-2:]==['xt2','dockv'],E(pg,"window.__k2.S.r4o")
    L=E(pg,"R4EP('extF')");assert any('3번 노였다' in x for x in L),L
    # ---- 같은 밤에 두 곳 (불을 끄는 길)
    for _ in range(3):
        if pg.locator('#ov.on button').count():pg.locator('#ov.on button').first.click();pg.wait_for_timeout(150)
    E(pg,"()=>{const K=window.__k2;['eno','barg','kirien'].forEach(c=>K.joinComp(c));K.S.party='kirien';K.S.aff.eno=90;K.S.aff.barg=5;K.S.r4o=['xt2','dockv','acadv'];K.S.twin=null;K.S.loc='base';K.render()}")
    for _ in range(3):
        if pg.locator('#ov.on button').count():pg.locator('#ov.on button').first.click();pg.wait_for_timeout(150)
    assert pg.locator('.M button[data-c=twin]').count()==1
    pg.click('.M button[data-c=twin]');choose(pg,'내가 헌병 초소의 아이에 간다');t=pg.inner_text('#ov');assert '이 일에 맞는다' in t and '그저 그렇다' in t,t
    choose(pg,'에노를 보낸다');t=pg.inner_text('#ov');assert '에노가 밸브를 제때' in t,t;okpop(pg)
    s=E(pg,"window.__k2.S");assert s['twin']['a']=='me' and s['twin']['b']=='good' and s['twin']['c']=='eno' and not s.get('cHurt')
    assert pg.locator('.M button[data-c=twin]').count()==0
    L=E(pg,"R4EP('extF')");assert any('에노는 그 일을 길게' in x for x in L),L
    # 맞지 않는 동료면 반만 풀린다(v136): 호감 −2 · 다음 싸움 두 번 쉼 · 엔딩 한 줄 · 마지막 싸움에서 거들지 못함 · 꺼지는 날이 늦음
    a0=E(pg,"window.__k2.S.aff.barg")
    E(pg,"()=>{const K=window.__k2;K.S.twin=null;K.render()}");pg.click('.M button[data-c=twin]');choose(pg,'내가 헌병 초소의 아이에 간다');choose(pg,'바르그를 보낸다');t=pg.inner_text('#ov');assert '다음 싸움 두 번을 쉬어야' in t and '내 칼이 늦었다' in t and '골목 사람 셋' in t,t;okpop(pg)
    assert E(pg,"window.__k2.S.cHurt")=='barg' and E(pg,"window.__k2.S.aff.barg")==a0-2 and E(pg,"window.__k2.S.twinLate")==1
    L=E(pg,"R4EP('extF')");assert any('이름 셋이 가스와 함께' in x for x in L),L
    E(pg,"()=>{const K=window.__k2;K.S.party='barg';K.startBattle('fight','dog')}");assert E(pg,"bcomp()") is None and E(pg,"window.__k2.S.cHurt")=='barg'
    E(pg,"()=>{window.__k2.endBattle('fight')}");pg.wait_for_timeout(200)
    E(pg,"()=>{const K=window.__k2;K.S.party='barg';K.startBattle('fight','dog')}");assert E(pg,"bcomp()") is None and E(pg,"window.__k2.S.cHurt") is None
    E(pg,"()=>{window.__k2.endBattle('fight')}");pg.wait_for_timeout(200)
    # 결실을 받은 동료라면 마지막 싸움에서 빠지고 한 줄이 남는다
    E(pg,"()=>{const K=window.__k2;K.S.pay={eno:'ext',barg:'ext'};K.S.bqe='new'}")
    ids=E(pg,"payLines().length");no=E(pg,"payNo()");assert no in ('barg',None),no
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

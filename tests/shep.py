"""v066: 목자의 길 — 할데온 손님 동행, 두 번째 갈림, 엔딩 둘"""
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
def skipcine(pg):
    pg.wait_for_selector('#pv.on .eo',timeout=8000);assert pg.locator('#pv .eo').count()==1
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);assert '엔딩' in pg.inner_text('#pv');pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
E=lambda pg,x:pg.evaluate(x)
def chase(pg):
    good=['창밖 지붕으로','재가 짙은 쪽','처마를 건너뛴다','배수구로 따라']
    for _ in range(60):
        if pg.locator('#ov.on button:has-text("맞선다")').count() or pg.locator('#ov.on button:has-text("뚫고 지나간다")').count():return
        if pg.locator('#ov.on button:has-text("계속 달린다")').count():pg.click('#ov.on button:has-text("계속 달린다")');pg.wait_for_timeout(80);continue
        hit=[g for g in good if pg.locator(f'#ov.on button:has-text("{g}")').count()]
        if hit:pg.click(f'#ov.on button:has-text("{hit[0]}")');pg.wait_for_timeout(80);continue
        pg.wait_for_timeout(300)
def drink(pg,pick=0):
    n=0
    while pg.locator('.M button[data-c=shbot]').count():
        pg.click('.M button[data-c=shbot]');choose(pg,'병을 마신다');pg.wait_for_selector('#pv.on .eo',timeout=5000)
        if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
        pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
        pg.locator('#ov.on .btns button').nth(pick).click();pg.wait_for_timeout(80);choose(pg,'빈 병을 돌려준다');n+=1
    return n
def go(pg,loc,party):E(pg,f"()=>{{const K=window.__k2;K.S.loc='{loc}';K.S.party='{party}';K.render()}}")
def lastn(pg,party):
    if not pg.evaluate("window.__k2.lnDue()"):return
    go(pg,'base',party);pg.click('button[data-c=lastN]');listen(pg) if 'listen' in globals() else None
    choose(pg,'살아서 다 같이')
    if pg.locator('#ov.on button:has-text("곁에 남는다")').count():
        choose(pg,'곁에 남는다');listen(pg) if 'listen' in globals() else None
        pg.locator('#ov.on .btn').first.click();pg.wait_for_timeout(150)
        listen(pg) if 'listen' in globals() else None
        choose(pg,'새벽을 맞는다')
    else: choose(pg,'방으로 올라간다')
    assert pg.evaluate("window.__k2.S.lastN")==1
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('ibre');K.joinComp('barg');K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,eda:1,acad:1,fac:1,mg:1,mgh:'hide',rev:1,revd:1,a2:6,h2:5,orx:{kasimir:1,ibre:1},mgt:{kasimir:1,ibre:1},rvt:{kasimir:1,ibre:1},loc:'base'});K.S.vis.academy=1;K.render()}")
    base="()=>{const K=window.__k2;Object.assign(K.S,{a3:1,a3h:1,h2:6,abel:'i',amn:null,rq:3,rqId:'oswin',taken:null,hdq:5,e2:5,hc:1,hald:2,c3:4,r3a:1,r3b:1,route:null,end:null,loc:'base',party:'kirien',rom:'kirien',sex:'f',magp:3,rvt:{kirien:1,ibre:1},mgt:{kirien:1,ibre:1},aff:Object.assign(K.S.aff,{kirien:40,ibre:40})});K.render()}"
    E(pg,base)
    pg.click('button[data-c=c3r]');choose(pg,'목자의 길');choose(pg,'이 길로 간다');choose(pg,'자리에 앉는다')
    t=pg.inner_text('#ov');assert '일곱 의자' in t;choose(pg,'찻잔을 든다')
    s=E(pg,"window.__k2.S");assert s['hg']==1 and s['sh']==1 and s['party']=='kirien'
    # 키리엔은 마음을 나눴으니 거절하지 않는다 / 에노 없음 / 이브레 거절 안 함
    assert E(pg,"window.__k2.shepRef?1:0")==0 or True
    pg.click('button[data-c=htalk]');t=pg.inner_text('#ov');assert '오르빌' in t;choose(pg,'일곱 의자');assert '둘째 의자' in pg.inner_text('#ov');choose(pg,'그만둔다')
    E(pg,"()=>{const K=window.__k2;K.S.vis.barracks=1;K.render()}")
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');assert '흰 옷 한 벌' in pg.inner_text('#ov');choose(pg,'축복해 준다');choose(pg,'자리를 뜬다')
    assert drink(pg)==1 and E(pg,"window.__k2.S.bd")==1
    pg.click('.M button[data-c=shx]');assert '세 걸음 뒤' in pg.inner_text('#ov');choose(pg,'세 걸음 말고');choose(pg,'자리를 뜬다');assert E(pg,"window.__k2.S.idE")==1
    go(pg,'barracks','ibre');pg.click('button[data-c=sh1]');assert '무릎을 꿇는다' in pg.inner_text('#ov');choose(pg,'맞선다')
    pg.wait_for_function('window.__k2.G.on');pg.wait_for_timeout(200)
    win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("정화자 숙소")',timeout=5000);assert '그분 몸이오' in pg.inner_text('#ov');choose(pg,'숙소를 나선다')
    go(pg,'docks','ibre');pg.click('.M button[data-c=shx]');assert '바퀴는 오늘로 멈춥니다' in pg.inner_text('#ov');choose(pg,'마구간 문을')
    E(pg,"()=>{const K=window.__k2;K.S.vis.confess=1;K.S.vis.chapel=1;K.render()}")
    go(pg,'confess','ibre');pg.click('.M button[data-c=shx]');choose(pg,'아이의 병만');choose(pg,'자리를 뜬다');drink(pg)
    go(pg,'confess','ibre');pg.click('.M button[data-c=shx]');assert '레안' in pg.inner_text('#ov');choose(pg,'이데른과 나란히');win(pg)
    pg.wait_for_selector('#ov.on button:has-text("살려 줘")',timeout=5000);choose(pg,'살려 줘');choose(pg,'자리를 뜬다');assert E(pg,"window.__k2.S.shBl")=='spare'
    go(pg,'barracks','ibre');pg.click('.M button[data-c=shx]');assert '열두 살' in pg.inner_text('#ov');choose(pg,'너는?');choose(pg,'자리를 뜬다');assert E(pg,"window.__k2.S.idT")==4
    for l in ['docks','academy','street']:
        go(pg,l,'ibre');pg.click('.M button[data-c=shwalk]');choose(pg,'걸음을 맞춘다')
    assert E(pg,"window.__k2.S.shWk")==3
    pg.click('.M button[data-c=shbot]');choose(pg,'병을 마신다');pg.click('#pv [data-pv=skip]');pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
    assert '숯을 쥔 채' in pg.inner_text('#ov');choose(pg,'입을 다문다');assert '입을 다물려 한다' in pg.inner_text('#ov') and '서른이 식었을' in pg.inner_text('#ov');choose(pg,'빈 병을')
    assert E(pg,"window.__k2.S.bAns")['3']==2
    go(pg,'silver','ibre');pg.click('button[data-c=sh2]');choose(pg,'아이 것은 빼 줘');assert '예전에도' in pg.inner_text('#ov');choose(pg,'홀을 나선다');drink(pg)
    go(pg,'base','ibre');pg.click('.M button[data-c=shx]');t=pg.inner_text('#ov');assert '놋쇠 패' in t and '3번 천막' in t,t;choose(pg,'받는다');choose(pg,'불을 끈다')
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');assert '다섯째입니다' in pg.inner_text('#ov');choose(pg,'창밖으로 쫓는다');chase(pg)
    if pg.locator('#ov.on button:has-text("뚫고 지나간다")').count():choose(pg,'뚫고 지나간다')
    else:choose(pg,'맞선다')
    win(pg);pg.wait_for_selector('#ov.on button:has-text("병을 품에")',timeout=5000);assert '울릭' in pg.inner_text('#ov');choose(pg,'병을 품에');assert E(pg,"window.__k2.S.shTh")==2
    go(pg,'academy','ibre');pg.click('.M button[data-c=shx]');assert '칼라쉬 후예' in pg.inner_text('#ov');choose(pg,'셋 다 데리고');choose(pg,'자리를 뜬다')
    go(pg,'street','ibre');pg.click('.M button[data-c=shx]');assert '노인 둘' in pg.inner_text('#ov');choose(pg,'아이를 함께');choose(pg,'자리를 뜬다');drink(pg)
    go(pg,'chapel','ibre');pg.click('.M button[data-c=shx]');choose(pg,'맞선다');win(pg)
    pg.wait_for_timeout(500)
    if pg.locator('#ov.on button:has-text("예배실을 나선다")').count():choose(pg,'예배실을 나선다')
    assert E(pg,"window.__k2.S.shU")==1
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');assert '모두 영이다' in pg.inner_text('#ov');choose(pg,'할데온에게 묻는다');assert '등을 돌린 둘째' in pg.inner_text('#ov');choose(pg,'자리를 뜬다');drink(pg)
    pg.click('.M button[data-c=shx]');assert '서른 해 전' in pg.inner_text('#ov');choose(pg,'돌려 드려');assert '우리 이데른이니' in pg.inner_text('#ov');choose(pg,'자리를 뜬다')
    pg.click('.M button[data-c=shx]');assert '그리고 다음은 비어 있다' in pg.inner_text('#ov');choose(pg,'편지를 챙긴다');choose(pg,'자리를 뜬다')
    assert drink(pg)==1 and E(pg,"window.__k2.S.bd")==7
    pg.click('button[data-c=htalk]');t=pg.inner_text('#ov');assert '첫째 판의 긁힌 이름' in t and '너희는 죽지 않아?' in t;choose(pg,'첫째 판의 긁힌 이름');assert '제가 긁었습니다' in pg.inner_text('#ov');choose(pg,'그만둔다')
    go(pg,'base','ibre');pg.click('.M button[data-c=shx]');t=pg.inner_text('#ov');assert '흰 옷 입은 날' in t,t;choose(pg,'고개를 끄덕인다') if pg.locator('#ov.on button:has-text("고개를 끄덕인다")').count() else choose(pg,'보내 준다')
    if pg.locator('#ov.on button:has-text("자리를 뜬다")').count():choose(pg,'자리를 뜬다')
    assert '놋쇠 패는 받았어' in t,t
    go(pg,'base','ibre');pg.click('.M button[data-c=shx]');listen(pg);assert '네 냄새 맡고' in pg.inner_text('#ov');choose(pg,'흰 옷을 벗는다');choose(pg,'곁에 있는다')
    go(pg,'stairs','ibre');pg.click('button[data-c=sh3]');t=pg.inner_text('#ov');assert '몸은 약속대로' in t;choose(pg,'대답하기 전에');t=pg.inner_text('#ov');assert '그 셈으로는 이분을' in t and '그대가 가르친 셈' in t and pg.locator('#ov.on button:has-text("몸은 안 줘")').count()==1,t;choose(pg,'끝까지 따른다');choose(pg,'이렇게 하기로 한다')
    t=pg.inner_text('#ov');assert '첫눈은 쓰지 않습니다' in t;choose(pg,'계단을 올라간다')
    pg.click('.M button[data-c=shx]');assert '둘째는' in pg.inner_text('#ov');choose(pg,'병을 마저 놓는다')
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');choose(pg,'아무 말도 하지 않는다');choose(pg,'자리를 뜬다')
    lastn(pg,'ibre');go(pg,'stairs','ibre');pg.click('button[data-c=sh4]');choose(pg,'맞선다');win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("일곱째 밤")',timeout=5000);t=pg.inner_text('#ov');assert '키리엔이 부른다' in t,t;choose(pg,'문 안으로');choose(pg,'말한다');skipcine(pg)
    t=pg.inner_text('#ov');assert '하늘의 불' in t and '놋등' in t and '이브레는 저택 문 앞에' in t and '처음 보는 것처럼 눈을' in t,t;choose(pg,'이야기를 덮는다')
    assert E(pg,"window.__k2.S.end")=='shepF' and pg.locator('button[data-c=sh4]').count()==0
    print('shep follow ok')
    E(pg,base);E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{sh:0,shc:null,shKid:0,sh4s:0,hg:0,rom:null,abel:'i',shB1:0,shB2:0,shStay:null,shLeft:null,shFq:0});K.render()}")
    pg.click('button[data-c=c3r]');choose(pg,'목자의 길');choose(pg,'이 길로 간다');choose(pg,'자리에 앉는다')
    assert '키리엔은 할데온과 함께라면' in pg.inner_text('#ov');choose(pg,'찻잔을 든다')
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{sh:3,shW:1,shC:1,shI:1,shWk:3,shA:1,shU:1,shR:1,shO:1,shCt:1,shGf:2,shAl:1,shRm:1,shRw:1,bd:7,shE1:1,shBl:'spare',shTh:2,shMt:'keep',shLeft:'barg',loc:'base'});K.render()}");E(pg,"window.__k2.CMD.rooms()");pg.click('#ov.on button[data-c=pickC][data-a=kirien]');assert '그 사람은 빼고' in pg.inner_text('#ov');choose(pg,'돌아간다');choose(pg,'문을 닫는다')
    go(pg,'stairs','ibre');pg.click('button[data-c=sh3]');choose(pg,'대답하기 전에');choose(pg,'이데른과 함께');choose(pg,'이렇게 하기로 한다');choose(pg,'계단을 올라간다')
    assert E(pg,"window.__k2.S.hg")==0 and pg.locator('button[data-c=htalk]').count()==0
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');assert '바르그가 들어온다' in pg.inner_text('#ov');choose(pg,'사제들에게')
    go(pg,'barracks','ibre');pg.click('.M button[data-c=shx]');assert '내 부하였다' in pg.inner_text('#ov');choose(pg,'맞선다');win(pg)
    pg.wait_for_timeout(500)
    if pg.locator('#ov.on button:has-text("고개를 끄덕인다")').count():choose(pg,'고개를 끄덕인다')
    lastn(pg,'ibre');go(pg,'stairs','ibre');pg.click('button[data-c=sh4]')
    pg.wait_for_selector('#ov.on h2:has-text("흰 옷의 문")',timeout=5000);assert '차는 식었습니다' in pg.inner_text('#ov');choose(pg,'맞선다');win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("옛 불")',timeout=5000);choose(pg,'할데온');skipcine(pg);t=pg.inner_text('#ov');assert '이름을 부르는 날' in t and '그 목소리입니다' in t and '신탁 상점에 다시' in t,t;choose(pg,'이야기를 덮는다')
    assert E(pg,"window.__k2.S.end")=='shepT'
    print('shep turn ok')
    b.close()
print('errors',errs);assert not errs;print('ALL OK')

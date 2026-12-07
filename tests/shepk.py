"""v097: 목자의 길 — 베렌의 병 일곱, 불 앞의 고백 셋째 고름, 엔딩 「둘째 의자」"""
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
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('ibre');K.joinComp('kasimir');K.S.party='ibre';K.grantBase()}");okpop(pg)
    st="()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,eda:1,acad:1,fac:1,mg:1,rev:1,revd:1,a2:6,h2:6,a3:1,a3h:1,abel:'i',amn:null,rq:3,rqId:'kirien',taken:null,hdq:5,e2:5,hc:1,c3:4,r3a:1,r3b:1,route:'shep',end:null,hg:1,sh:3,shc:null,shW:1,shC:1,shI:1,shWk:3,shA:1,shU:1,shR:1,shO:1,shCt:1,shGf:1,shAl:1,shE1:1,idE:1,shBl:'spare',shTh:2,shMt:'give',rom:null,loc:'base',party:'ibre',hald:%d,bd:6,bAns:{1:1,2:2,3:2,4:2,5:1,6:2},shRm:0,zqe:'name',rvt:{kirien:1,ibre:1,kasimir:1},mgt:{kirien:1,ibre:1,kasimir:1},orx:{kasimir:1,ibre:1}});K.S.vis.stairs=1;K.S.vis.church=1;K.render()}"
    # 1) 신뢰가 모자라면 셋째 고름이 흐리다
    E(pg,st%1)
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');choose(pg,'그대로 둔다');choose(pg,'자리를 뜬다')
    drink(pg,1);assert E(pg,"window.__k2.S.bd")==7
    pg.click('button[data-c=htalk]');choose(pg,'몇 번째 얼굴');tt=pg.inner_text('#ov');assert '오르빌이 선생님이라' in tt and '걸음을 셉니다' in tt,tt;choose(pg,'그만둔다')
    t=pg.inner_text('#ov') if pg.locator('#ov.on').count() else ''
    go(pg,'stairs','ibre');pg.click('button[data-c=sh3]');choose(pg,'대답하기 전에')
    assert pg.locator('#ov.on button[disabled]:has-text("몸은 안 줘")').count()==1 and '아직 그 말을 믿지 못한다' in pg.inner_text('#ov')
    # 2) 신뢰 3이면 열린다
    E(pg,st%3);E(pg,"()=>{const K=window.__k2;K.S.shRm=1;K.S.shLt=1;K.S.bd=7;K.S.bAns[7]=2;K.S.loc='stairs';K.render();K.SCENE.sh3()}")
    choose(pg,'대답하기 전에');choose(pg,'몸은 안 줘');assert '병 일곱으로 되찾은 기억' in pg.inner_text('#ov');choose(pg,'이렇게 하기로 한다')
    t=pg.inner_text('#ov');assert '셈할 수 없어서' in t,t;choose(pg,'계단을 오른다')
    s=E(pg,"window.__k2.S");assert s['shc']=='keep' and s['sh']==4 and s['hg']==1
    pg.click('.M button[data-c=shx]');assert '할데온이 병을 하나씩 거둔다' in pg.inner_text('#ov');choose(pg,'병을 함께 거둔다')
    go(pg,'church','ibre');pg.click('.M button[data-c=shx]');choose(pg,'그의 이름부터');assert '수천 개의 목소리' in pg.inner_text('#ov');choose(pg,'자리를 뜬다')
    lastn(pg,'ibre');go(pg,'stairs','ibre');pg.click('button[data-c=sh4]');assert '약속을 깨겠습니다' in pg.inner_text('#ov');choose(pg,'맞선다')
    pg.wait_for_function('window.__k2.G.on');assert E(pg,"window.__k2.G.foe")=='oldB'
    pg.click('#bov .btn.pri');E(pg,"()=>{const G=window.__k2.G;G.fhp=0}");E(pg,"window.__k2.bact('atk')");pg.wait_for_function('!window.__k2.G.on',timeout=10000)
    pg.wait_for_timeout(300)
    if pg.locator('#ov.on .btn.pri').count():okpop(pg)
    skipcine(pg);t=pg.inner_text('#ov');assert '둘째 의자' in t and '이제 같이 세자' in t and '다른 대답을 여러 번' in t,t;assert '이름부터 묻는다' in t and '아들의 숨을 센다' in t,t;choose(pg,'이야기를 덮는다')
    assert E(pg,"window.__k2.S.end")=='shepK'
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(150);t=pg.inner_text('.M');assert '베렌의 병' in t and '7/7' in t and '떠나던 밤' in t,t[:400]
    E(pg,"()=>{const K=window.__k2;K.S.hp=999;K.S.bstory='shbl';K.startBattle('fight','squad')}");pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.wait_for_timeout(100)
    E(pg,"()=>{const G=window.__k2.G;G.fhp=G.fmax=9999}");E(pg,"window.__k2.bact('atk')");pg.wait_for_timeout(1500)
    lg=pg.inner_text('#bov') if False else pg.inner_text('body');assert '이데른 —' in lg and '흰 불이 적을' not in lg,lg[-400:]
    b.close()
print('errors',errs);assert not errs;print('ALL OK')

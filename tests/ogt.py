"""v133: 남은 실마리 회수 — 출신의 흔적 여덟 · 일곱째 문의 병(할데온) · 하그의 한 줄(하그의 화로)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def slides(pg):
    pg.wait_for_selector('#pv.on .eo',timeout=5000)
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
BAD=['undefined','이(가)','을(를)','은(는)','NaN','null']
def clean(t):
    for x in BAD:assert x not in t,(x,t[:400])
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{night:3,base:1,mg:1,acad:1,outs:1,fac:1,kq:2,a3:1});['kirien','oswin','barg','ibre','kasimir','eno'].forEach(c=>K.joinComp(c));K.S.party='oswin';K.render()}")
    # 옛 불 전에는 없다
    E(pg,"()=>{const K=window.__k2;K.S.og=0;K.S.c3=2;K.S.loc='works';K.render()}")
    assert pg.locator('.M button[data-c=ogt]').count()==0
    seen=set()
    for og in range(8):
        for k in (1,2):
            E(pg,f"()=>{{const K=window.__k2;K.S.og={og};K.S.c3=3;K.S.ogT=0;K.S.route=null;K.S.loc=K.ogtLoc();K.render()}}")
            loc=E(pg,"window.__k2.S.loc");seen.add(loc)
            assert pg.locator('.M button[data-c=ogt]').count()==1,(og,loc)
            pg.click('.M button[data-c=ogt]');clean(pg.inner_text('#ov'));choose(pg,'떠올려 본다')
            cl=pg.get_attribute('#pv','class');assert 'sepia' in cl,cl
            slides(pg);t=pg.inner_text('#ov');clean(t);assert '편지를 쓰던 밤' in t,t[:300]
            a=E(pg,f"window.__k2.OGT[{og}].a[{k-1}]");choose(pg,a)
            t=pg.inner_text('#ov');clean(t);assert '출신 칸' in t,t[:300]
            choose(pg,'자리를 뜬다')
            assert E(pg,"window.__k2.S.ogT")==k
            assert pg.locator('.M button[data-c=ogt]').count()==0
            ep=E(pg,"R4EP('shep4')");assert E(pg,f"window.__k2.OGT[{og}].ep[{k-1}]") in ep,ep
    print('places',seen)
    # 실험체 · 베렌이 아닌 이름
    E(pg,"()=>{const K=window.__k2;K.S.name='세라';K.S.og=3;K.S.ogT=0;K.S.loc=K.ogtLoc();K.render()}")
    pg.click('.M button[data-c=ogt]');choose(pg,'떠올려 본다');slides(pg);t=pg.inner_text('#ov');assert '세라라는 이름' in t,t[:300];choose(pg,'일지의')
    choose(pg,'자리를 뜬다')
    # 보존실이 안 보이면 학술원 언덕으로
    E(pg,"()=>{const K=window.__k2;K.S.mg=0;K.S.ogT=0}");assert E(pg,"window.__k2.ogtLoc()")=='academy';E(pg,"()=>{window.__k2.S.mg=1}")
    # 일곱째 문의 병
    E(pg,"()=>{const K=window.__k2;K.S.gvU=1;K.S.c3=4;K.S.hc=0;K.S.route=null;K.S.loc='church';K.render()}")
    E(pg,"window.__k2.SCENE.hcv()");t=pg.inner_text('#ov');assert '맨 앞에 선 손이 제 손' in t,t[:200];clean(t)
    choose(pg,'아직 모르겠어');choose(pg,'회랑을 나선다');E(pg,"()=>{const K=window.__k2;K.S.gvU=0}");E(pg,"window.__k2.SCENE.hcv()");assert '맨 앞에 선 손' not in pg.inner_text('#ov');choose(pg,'아직 모르겠어');choose(pg,'회랑을 나선다')
    # 하그의 화로
    E(pg,"()=>{const K=window.__k2;K.S.hagL=0;K.S.hagF=0;K.S.loc='outskirts';K.S.hm=1;K.render()}")
    assert pg.locator('.M button[data-c=hagF]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.hagL=1;K.S.spl=(K.S.spl||[]).concat(['nightsong']);K.render()}")
    assert pg.locator('.M button[data-c=hagF]').count()==1
    pg.click('.M button[data-c=hagF]');t=pg.inner_text('#ov');clean(t);assert '둘째 소절은 네가' in t and '장부에 적기 싫은' in t
    choose(pg,'아이들 곁에');t=pg.inner_text('#ov');assert '이어 부른다' in t;choose(pg,'천막을 나선다')
    assert E(pg,"window.__k2.S.hagF")==2 and pg.locator('.M button[data-c=hagF]').count()==0
    # 하그가 밤새의 노래를 줄 때 한 줄
    E(pg,"()=>{const K=window.__k2;K.S.hm=0;K.S.spl=[]}");E(pg,"window.__k2.SCENE.hagM2(1)");assert '제 몫이 따로' in pg.inner_text('#ov')
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

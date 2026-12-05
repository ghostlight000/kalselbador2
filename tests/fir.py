"""v131: 옛 불 뒤 동료 일대일 장면 여섯"""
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
    E(pg,"()=>{const K=window.__k2;K.S.night=3;['kirien','oswin','barg','ibre','kasimir','eno'].forEach(c=>K.joinComp(c));K.S.c3=3;K.S.bqe='new';K.S.loc='base';K.S.party='kirien';K.render()}")
    for c in ['kirien','oswin','barg','ibre','kasimir','eno']:
        assert E(pg,f"QTALK('{c}').some(x=>x[1]==='fir_{c}')"),c
        E(pg,f"CMD.fir_{c}()")
        for _ in range(30):
            bs=pg.locator('#ov.on button')
            if bs.count()>=2:break
            if bs.count()==1:bs.first.click();pg.wait_for_timeout(40)
        t=pg.inner_text('#ov');assert 'undefined' not in t and '이(가)' not in t,t
        a0=E(pg,f"window.__k2.S.aff['{c}']");pg.locator('#ov.on button').first.click();pg.wait_for_timeout(80)
        t2=pg.inner_text('#ov');assert 'undefined' not in t2,t2
        pg.locator('#ov.on button').last.click();pg.wait_for_timeout(80)
        assert E(pg,f"window.__k2.S.fir['{c}']")==1 and E(pg,f"window.__k2.S.aff['{c}']")>a0 and not E(pg,f"QTALK('{c}').some(x=>x[1]==='fir_{c}')"),c
    # 저택의 동료끼리: 새 일곱 쌍
    r=E(pg,"DUO.filter(d=>['kirKas','kirEno','oswBarg','oswIbre','oswEno','bargKas','bargEno'].includes(d.id)).map(d=>[d.id,duoLn(d.p)+(d.A?duoLn(d.A[1])+duoLn(d.Bs[1])+duoLn(d.M[1]):'')])")
    assert len(r)==7,r
    for k,h in r:assert 'undefined' not in h and '— “' in h,(k,h[:200])
    pairs={tuple(sorted([d[0],d[1]])) for d in E(pg,"DUO.map(d=>[d.a,d.b])")}
    assert len(pairs)==15,pairs
    # 호감 9단계: 3막 전에는 없고 3막부터 등대불이면 뜬다
    E(pg,"()=>{const K=window.__k2;K.S.aev={kirien:8,oswin:8,barg:8,ibre:8,kasimir:8,eno:8};K.S.aevT=0;K.S.aff.kirien=85;K.S.a3=0;K.S.c3=0;K.render()}")
    assert E(pg,"aevFor('kirien')") is None
    E(pg,"()=>{const K=window.__k2;K.S.a3=1;K.S.eda=1;K.S.rev=1;K.render()}")
    assert E(pg,"aevFor('kirien')")=='kirien:9',E(pg,"aevFor('kirien')")
    for c in ['kirien','oswin','barg','ibre','kasimir','eno']:
        E(pg,f"()=>{{const K=window.__k2;K.S.aevT=0;K.S.aff['{c}']=85;K.S.aevK='{c}:9';K.SCENE.aev()}}")
        for _ in range(30):
            bs=pg.locator('#ov.on button')
            if bs.count()>=2:break
            if bs.count()==1:bs.first.click();pg.wait_for_timeout(40)
        assert 'undefined' not in pg.inner_text('#ov')
        pg.locator('#ov.on button').first.click();pg.wait_for_timeout(60)
        for _ in range(30):
            bs=pg.locator('#ov.on button')
            if not bs.count():break
            bs.last.click();pg.wait_for_timeout(40)
        assert E(pg,f"window.__k2.S.aev['{c}']")==9,c
    E(pg,"()=>{const K=window.__k2;K.S.rom='kirien';K.S.c3=4;K.S.route=null;K.S.r3b=0;K.S.hald=1;K.S.hc=1;K.render()}")
    h=E(pg,"c3Council()");assert '내 손을 놓지 않는다' in h and '냄새로도 못 찾아' in h,h[:400]
    E(pg,"window.__k2.SCENE.c3r()");assert pg.locator('#ov.on button:has-text("먼저 키리엔에게 간다")').count()==1
    pg.click('#ov.on button:has-text("먼저 키리엔에게 간다")');pg.wait_for_timeout(100);assert '현관 계단' in pg.inner_text('#ov'),pg.inner_text('#ov')[:200]
    E(pg,"()=>{const K=window.__k2;K.S.r3b=1;K.S.rom=null;K.render()}")
    E(pg,"window.__k2.SCENE.c3r()");assert pg.locator('#ov.on button:has-text("먼저")').count()==0
    h=E(pg,"c3Council()");assert '편지 셋을 돌려 읽는다' in h and h.count('— “')==6,h[:300]
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

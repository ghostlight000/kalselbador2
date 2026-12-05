"""v127: 2막 후반 길 셋 — 순서 바꾸기 · 늦은 구출 · 옛 저장"""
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
E=lambda pg,x:pg.evaluate(x)
def good(pg):
    return E(pg,"(()=>{const N=CHASES[CHS.id].nodes[CHS.i];return N.o.findIndex(o=>o[2]>0)})()")
def runchase(pg,ok=True):
    while E(pg,"!!CHS"):
        if E(pg,"!!CHASES[CHS.id].nodes[CHS.i].q"):
            E(pg,"(()=>{const t=CHS.tok;EV0=null;CHS.q0=Date.now()-1200;chQ(t)})()" if ok else "(()=>{const t=CHS.tok;EV0=null;chQ(t,1)})()")
        else:
            i=good(pg) if ok else (1-good(pg) if len(E(pg,"CHASES[CHS.id].nodes[CHS.i].o"))==2 else (0 if good(pg)!=0 else 1))
            E(pg,"(()=>{const t=CHS.tok;EV0=null;chPick(t,IDX)})()".replace('IDX',str(i)))
        if E(pg,"!!CHS"):choose(pg,'계속 달린다')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.joinComp('kirien');K.joinComp('oswin');K.joinComp('barg');K.S.party='kirien';K.grantBase()}");okpop(pg)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{pit:1,manor:1,mr:3,ring:1,eda:1,acad:1,mg:1,a2:6,rev:1,revd:1,hunt:1,h2:1,h2s:{},taken:'oswin',gift:'d',hdq:2,archM:1});K.S.aff={kirien:10,oswin:30,barg:5};K.S.dec.ibre=1;K.S.dec.kasimir=1;K.S.vis.academy=1;K.S.vis.works=1;K.S.loc='outskirts';K.render()}")
    t=pg.inner_text('.goalc');assert '일곱째 문으로 가는 길' in t and '(0/3)' in t and '천막촌 끝에 맨발들' in t,t
    # 셋 다 처음부터 열린다
    assert pg.locator('button[data-c=h2broth]').count()==1
    assert E(pg,"window.__k2.PL.furn.hide(window.__k2.S)")
    # 맨발 먼저 — 울릭은 종지기 이야기를 흘린다
    E(pg,"()=>{const S=window.__k2.S;S.party='barg';window.__k2.render()}");pg.click('button[data-c=h2broth]');choose(pg,'맞선다');win(pg);pg.wait_for_selector('#ov.on h2:has-text("천막촌 끝")',timeout=5000);t=pg.inner_text('#ov');assert '흰 옷 종지기가 길을 안다' in t;okpop(pg)
    assert E(pg,"window.__k2.S.h2")==2 and '(1/3)' in pg.inner_text('.goalc')
    # 대성당 둘째 — 아벨은 형제단이 흩어졌다고
    E(pg,"()=>{const S=window.__k2.S;S.party='kirien';S.loc='church';window.__k2.render()}");assert pg.locator('button[data-c=h2abel]').count()==0
    pg.click('button[data-c=idM]');t=pg.inner_text('#ov');assert '성벽 밖에서 들어온 사람들' in t;choose(pg,'곁에 앉는다');choose(pg,'빵을 나눠 먹는다');okpop(pg)
    pg.click('button[data-c=h2abel]');choose(pg,'광장을 빠져나간다');t=pg.inner_text('#ov');assert '울릭을 잃고 흩어졌대' in t;choose(pg,'고맙다고');okpop(pg)
    assert E(pg,"window.__k2.S.h2")==3 and '(2/3)' in pg.inner_text('.goalc')
    # 아직 문은 열리지 않는다
    E(pg,"()=>{const S=window.__k2.S;S.loc='stairs';window.__k2.render()}");assert pg.locator('button[data-c=h2door]').count()==0
    # 장부 셋째 — 늦은 구출(장면만)
    E(pg,"()=>{const S=window.__k2.S;S.loc='base';window.__k2.render()}");pg.click('button[data-c=h2plan]');choose(pg,'3번 노를 찾아간다')
    assert not E(pg,"window.__k2.PL.furn.hide(window.__k2.S)")
    E(pg,"()=>{window.__k2.S.loc='furn';window.__k2.render()}");pg.click('button[data-c=h2furn]');t=pg.inner_text('#ov');assert '노 앞까지 줄었다' in t;choose(pg,'막아선다');win(pg)
    choose(pg,'맞선다');win(pg);pg.wait_for_selector('#ov.on h2:has-text("시험 연소 기록")',timeout=5000);okpop(pg);pg.wait_for_selector('#ov.on h2:has-text("3번 노 뒤 줄")',timeout=5000);t=pg.inner_text('#ov');assert '내 이름이 뭐였지' in t;okpop(pg)
    s=E(pg,"window.__k2.S");assert s['h2']==5 and s['h2late']==2 and s['amn']=='oswin'
    t=pg.inner_text('.goalc');assert '일곱째 문' in t,t
    E(pg,"()=>{const S=window.__k2.S;S.loc='stairs';window.__k2.render()}");assert pg.locator('button[data-c=h2door]').count()==1
    # 늦게 구한 동료는 되찾을 때 한 줄 더
    assert E(pg,"(()=>{const S=window.__k2.S;return S.h2late})()")==2
    # 옛 저장
    assert E(pg,"(()=>{const K=window.__k2;K.S.h2=4;delete K.S.h2s;K.S.idM=1;migrate();return JSON.stringify(K.S.h2s)+K.S.h2})()")=='{"ledger":2,"bell":2,"bare":0}4'
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

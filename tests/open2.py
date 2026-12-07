"""v127: 2막 전반 실마리 셋 — 순서 바꾸기 · 경계 · 옛 저장. (v031·v127: 2막 전반 줄기 — 검사실 → 천막촌의 노래 → 장로의 천막 → 고해소 → 정화자 숙소 → 지하 예배실 → 금서고가 열린다. 작은 장소·곁가지·부탁"""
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
    E(pg,"()=>{const K=window.__k2;K.S.eda=1;K.S.acad=1;K.S.vis.academy=1;K.S.mg=1;K.S.mgh='open';K.S.oq=4;K.S.fac=1;K.S.oq0=1;K.S.aevT=Date.now();K.S.archM=1;K.S.gift=1;K.S.loc='insp';K.S.hp=K.S.mhp;K.render()}")
    if pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1')
    pg.click('button[data-c=a2a]');choose(pg,'장부를 빼앗는다');win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("징수 명단")',timeout=5000);t=pg.inner_text('#ov');assert '회색 마차 번호' in t and '어느 것부터 쫓아도 된다' in t;okpop(pg)
    t=pg.inner_text('.goalc');assert '실마리 셋' in t and '(0/3)' in t and '천막촌 아이들' in t and '정화자 숙소' in t,t
    # 길잡이: 켜면 장소가 보이고 단추가 빛난다 · 끄면 실마리만
    assert '→' in pg.inner_text('.goalc')
    pg.click('button[data-c=settings]');pg.click('#sov button[data-s=guide][data-v=false]');pg.click('#sov button[data-s2=close]')
    assert '→' not in pg.inner_text('.goalc') and '천막촌 아이들' in pg.inner_text('.goalc') and pg.locator('.map .node.goal').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.loc='outskirts';K.render()}");assert pg.locator('button.goal[data-c=a2b]').count()==0 and pg.locator('button[data-c=a2b]').count()==1
    pg.click('button[data-c=settings]');pg.click('#sov button[data-s=guide][data-v=true]');pg.click('#sov button[data-s2=close]')
    assert pg.locator('button.goal[data-c=a2b]').count()==1
    E(pg,"()=>{const K=window.__k2;K.S.loc='insp';K.render()}")
    # 셋 다 지도에 보이고 예배실은 아직
    vis=E(pg,"['elder','confess','barracks','chapel'].map(k=>!window.__k2.PL[k].hide(window.__k2.S))");assert vis==[True,True,True,False],vis
    # 숙소부터 (경계 0: 순례자 혼자)
    E(pg,"()=>{const K=window.__k2;K.S.loc='barracks';K.render()}")
    assert pg.locator('button[data-c=a2b]').count()==0
    pg.click('button[data-c=a2e]');t=pg.inner_text('#ov');assert '복도 끝에 회색 옷 하나' not in t;choose(pg,'맞선다');assert E(pg,"window.__k2.G.pack")is None or len(E(pg,"window.__k2.G.pack"))<=1;win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("운반 일지")',timeout=5000);assert '일지를 품에 넣는다' in pg.inner_text('#ov');okpop(pg)
    assert E(pg,"window.__k2.S.a2")==2 and E(pg,"window.__k2.S.vk")==1
    # 고해소 둘째 (경계 1: 장부를 먼저 덮는다)
    E(pg,"()=>{const K=window.__k2;K.S.loc='confess';K.render()}");pg.click('button[data-c=a2d]');t=pg.inner_text('#ov');assert '장부부터 덮는다' in t;choose(pg,'고해가 끝나기를 기다린다');okpop(pg)
    t=pg.inner_text('.goalc');assert '(1/3)' in t and '차를 청한다' in t,t
    E(pg,"()=>{const K=window.__k2;K.S.loc='confess';K.render()}");pg.click('button[data-c=hald]');choose(pg,'불은 있어야 해');choose(pg,'회랑을 나선다')
    assert '(2/3)' in pg.inner_text('.goalc')
    assert E(pg,"window.__k2.PL.chapel.hide(window.__k2.S)")
    # 천막촌 셋째 (경계 2: 아이 하나가 이미 끌려갔다) · 오르마는 고해소를 다녀온 걸 안다
    E(pg,"()=>{const K=window.__k2;K.S.loc='outskirts';K.render()}");pg.click('button[data-c=a2b]');t=pg.inner_text('#ov');assert '회색 옷이 와서 너를 묻고' in t and '미루네 막내' in t;choose(pg,'노래를 끝까지 듣는다');okpop(pg)
    E(pg,"()=>{const K=window.__k2;K.S.loc='elder';K.render()}");pg.click('button[data-c=a2c]');t=pg.inner_text('#ov');assert '벌써 다녀왔구나' in t;choose(pg,'밖으로 나간다');win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("장로의 천막")',timeout=5000);assert '녹슨 문' in pg.inner_text('#ov');okpop(pg)
    assert E(pg,"window.__k2.S.a2")==5 and not E(pg,"window.__k2.PL.chapel.hide(window.__k2.S)")
    t=pg.inner_text('.goalc');assert '지하 예배실' in t,t
    E(pg,"()=>{const K=window.__k2;K.S.loc='chapel';K.render()}");pg.click('button[data-c=a2f]');assert '인계하는 밤' in pg.inner_text('#ov');choose(pg,'제단 앞으로');win(pg)
    pg.wait_for_selector('#ov.on h2:has-text("비어 있는 의자")',timeout=5000);okpop(pg);assert E(pg,"window.__k2.S.a2")==6
    # 고해소 셋째면 노인은 이미 바쳤다 · 숙소 셋째면 정화자가 붙는다
    E(pg,"()=>{const K=window.__k2;K.S.a2=3;K.S.a2s={camp:2,bar:1};K.S.a2sa={};K.S.loc='confess';K.render()}");pg.click('button[data-c=a2d]');t=pg.inner_text('#ov');assert '이미 바치셨습니다' in t;choose(pg,'꼬리표를 외워 둔다');assert E(pg,"window.__k2.S.cfs")=='late' and E(pg,"window.__k2.S.a2")==5
    E(pg,"()=>{const K=window.__k2;K.S.a2=4;K.S.a2s={camp:2,conf:1};K.S.hdq=1;K.S.a2sa={};K.S.loc='barracks';K.render()}");pg.click('button[data-c=a2e]');assert '교단 정화자' in pg.inner_text('#ov');choose(pg,'맞선다');pg.wait_for_function('window.__k2.G.on');assert len(E(pg,"window.__k2.G.pack"))==2
    # 옛 저장: 숫자에서 줄기로
    assert E(pg,"(()=>{const K=window.__k2,o=K.S;K.S.a2=4;delete K.S.a2s;migrate();return JSON.stringify(K.S.a2s)})()")=='{"camp":2,"conf":1,"bar":0}'
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

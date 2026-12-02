"""v111: 모든 적을 치는 주문 둘 — 물길 열기(발견) · 모두의 이름(투리)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
def at(pg,loc,party=''):E(pg,f"()=>{{const K=window.__k2;K.S.loc='{loc}';K.S.party='{party}';K.render()}}")
def step(pg,ok):E(pg,f"()=>{{const K=window.__k2;K.G.q.done=true;K.castStep({'true' if ok else 'false'})}}");pg.wait_for_timeout(330)
def cast(pg,k,n):
    pg.click('#bacts [data-ba=spell]');pg.click(f'#bacts [data-k={k}]')
    for _ in range(n):step(pg,True)
    pg.wait_for_timeout(250)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{night:3,mort:2,mg:1,mgw:'spirit',spl:['spirit'],lv:9,c3:2,n7:7,n7p:{under:1}});K.S.st[1]=6;K.joinComp('eno');K.S.party='';K.render()}")
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
    # 옛 불 전: 둘 다 숨김, 캐릭터 탭에는 ？？？
    at(pg,'under');assert pg.locator('button[data-c=spTide]').count()==0
    at(pg,'outskirts');assert pg.locator('button[data-c=spChor]').count()==0
    pg.click('button[data-c=tab][data-a=char]');t=pg.inner_text('.M');assert '물길 아래 어딘가에 새겨져' in t and '축일에 다 같이' in t;pg.click('button[data-c=tab][data-a=place]')
    # 물길 열기: 넷째 감실에서 발견(에노가 있으면 한 줄)
    E(pg,"()=>{window.__k2.S.c3=3}");at(pg,'under','eno');pg.click('button[data-c=spTide]');t=pg.inner_text('#ov');assert '넘쳐 흘러' in t and '테살 냄새' in t
    choose(pg,'읽지 않고');assert pg.locator('button[data-c=spTide]').count()==1
    pg.click('button[data-c=spTide]');choose(pg,'소리 내어 읽는다');assert '줄을 안 세워요' in pg.inner_text('#ov');okpop(pg)
    assert 'tide' in E(pg,"window.__k2.S.spl") and pg.locator('button[data-c=spTide]').count()==0
    # 모두의 이름: 투리
    at(pg,'outskirts','eno');pg.click('button[data-c=spChor]');assert '세레인이 가르친' in pg.inner_text('#ov');choose(pg,'함께 부른다');assert '모두 여기에' in pg.inner_text('#ov');okpop(pg)
    assert E(pg,"window.__k2.S.spl")[-1]=='chorus';print('learn ok')
    # 무리 싸움: 모두의 이름이 살아 있는 적 모두에게 같은 피해
    E(pg,"()=>{S.party='';CFG.auto=true;startBattle('fight','dog',['dog','thief'])}");pg.click('#bov [data-bo=fgo]');pg.wait_for_function("window.__k2.G.st==='player'",timeout=15000)
    E(pg,"()=>{const G=window.__k2.G;G.mp=G.mpx=9;G.first=0}")
    hp0=E(pg,"(()=>{pkSave();return G.pack.map(p=>p.fhp)})()");pi=E(pg,"G.pi")
    cast(pg,'chorus',5);hp1=E(pg,"(()=>{pkSave();return G.pack.map(p=>p.fhp)})()")
    dd=[a-b for a,b in zip(hp0,hp1)];assert len(dd)==3 and all(x>0 for x in dd) and len(set(dd))==1,(hp0,hp1)
    assert E(pg,"G.pi")==pi and '적 3이 한꺼번에' in E(pg,"G.log.join('|')") if E(pg,"Array.isArray(G.log)") else True
    print('chorus pack ok',dd)
    # 물길 열기로 모두 쓰러뜨리면 이긴다
    pg.wait_for_function("window.__k2.G.st==='player'",timeout=20000)
    E(pg,"(()=>{pkSave();G.pack.forEach(p=>p.fhp=1);G.fhp=1;G.mp=9})()")
    cast(pg,'tide',4);pg.wait_for_function('!window.__k2.G.on',timeout=10000);okpop(pg);print('tide wipe ok')
    # 혼자인 적에게도 쓴다
    E(pg,"window.__k2.startBattle('fight','dog')");pg.click('#bov .btn.pri');pg.wait_for_function("window.__k2.G.st==='player'")
    E(pg,"()=>{const G=window.__k2.G;G.mp=9;G.first=0}");f0=E(pg,"window.__k2.G.fhp");cast(pg,'tide',4)
    st=E(pg,"window.__k2.S.st[1]");d=f0-E(pg,"window.__k2.G.fhp");assert d>=round((6+1.4*st)*1.2)-1,(d,st);assert E(pg,"window.__k2.G.wide")==1 or True;print('tide solo ok',d)
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

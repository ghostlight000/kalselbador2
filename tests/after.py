"""v121: 엔딩 뒤 세계 — 구역 한 줄 · 소문 · 엔딩 뒤 장면, 베렌 뒤 동료의 방"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.pit=1;['kirien','barg'].forEach(c=>joinComp(c));grantBase();S.vis=S.vis||{};['square','church','street','base'].forEach(k=>S.vis[k]=1)})()");clear(pg)
    ends=E(pg,"Object.keys(AESC)");assert sorted(ends)==sorted(['extF','extK','retG','retS','shepF','shepT','shepK']),ends
    for k in ends:
        at=E(pg,f"AESC['{k}'].at")
        E(pg,f"(()=>{{S.end='{k}';S.ae={{}};S.bqe='new';S.left={{}};S.party='kirien';S.loc='{at}';render()}})()")
        if E(pg,f"!!(PLE['{k}']||{{}})['{at}']"):assert E(pg,f"PLE['{k}']['{at}']") in pg.inner_text('.M'),k
        assert E(pg,f"RUE['{k}'].length")==4
        assert pg.locator('button[data-c=aesc]').count()==1,(k,at)
        a0=E(pg,"S.aff.kirien");pg.click('button[data-c=aesc]');pg.wait_for_timeout(60);t=pg.inner_text('#ov');assert E(pg,f"AESC['{k}'].h") in t
        pg.click('#ov.on button >> nth=0');pg.wait_for_timeout(60);clear(pg)
        assert E(pg,f"S.ae['{k}']")==1 and pg.locator('button[data-c=aesc]').count()==0 and E(pg,"S.aff.kirien")>a0,k
        print(k,'ok')
    # 하늘의 불 뒤에도 교단은 내 편
    E(pg,"(()=>{S.end='shepF';S.route='shep';S.shc=null})()");assert E(pg,"shepAlly()")
    E(pg,"(()=>{S.end='shepT'})()");assert not E(pg,"shepAlly()")
    # 베렌 뒤: 동료의 방에 바르그만, 바르그도 없으면 방 단추가 없다
    E(pg,"(()=>{S.end=null;S.beren=0;S.left={};S.bqe='new';S.party='kirien';S.loc='base';render();endShow('retG','<p>x</p>')})()")
    pg.wait_for_selector('#pv.on .eo',timeout=8000)
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150);clear(pg)
    E(pg,"(()=>{S.loc='base';render()})()");r=pg.locator('button[data-c=rooms]');tt=r.get_attribute('title') or '';assert ('1명' in tt or '바르그' in tt) and '키리엔' not in tt,r.evaluate('e=>e.outerHTML')
    pg.click('button[data-c=rooms]');t=pg.inner_text('#ov');assert '바르그' in t and '키리엔' not in t,t[:300];clear(pg)
    E(pg,"(()=>{S.left.barg=1;render()})()");assert pg.locator('button[data-c=rooms]').count()==0
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

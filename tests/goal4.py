"""v113: 4막 할 일 상자 — 갈래 단계 단추와 걷는 날 장소"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.a3=1;S.eda=1;S.rev=1;['kirien','eno'].forEach(c=>joinComp(c));S.party='kirien';grantBase()})()")
    pg.wait_for_timeout(100)
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
    E(pg,"(()=>{const i=MS.findIndex(m=>m[0]==='고른 길');MS.splice(0,i)})()")  # 앞 단계는 끝난 것으로
    # 불을 끄는 길 첫 단계: 아이들의 지도(xtx)가 할 일 단추에 들어간다
    E(pg,"(()=>{Object.assign(S,{route:'ext',c3:4,xt:1});render()})()")
    g=E(pg,"(()=>{const g=goalNow();return g&&{t:g.t,at:g.at,k:g.k}})()")
    assert g and 'xtx' in g['k'],g
    E(pg,"(()=>{S.loc=goalNow().at;render()})()")
    assert pg.locator('button.goal[data-c=xtx]').count()==1,pg.locator('.acts button').all_inner_texts()
    # 목자의 길 걷는 날: 장소가 비어 있지 않고 아직 걷지 않은 구역을 가리킨다
    E(pg,"(()=>{Object.assign(S,{route:'shep',hald:3,sh:2,shW:1,shE1:1,shCt:1,shC:1,shBl:1,shI:1,shWk:0,shWkL:[],bd:7});render()})()")
    if E(pg,"shNext(S)")=='walk':
        at=E(pg,"goalNow().at");assert at in E(pg,"Object.keys(HWALK)"),at
        E(pg,f"(()=>{{S.shWkL=['{at}'];render()}})()");at2=E(pg,"goalNow().at");assert at2 and at2!=at,(at,at2)
        print('walk ok',at,at2)
    else:raise AssertionError(E(pg,'shNext(S)'))
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

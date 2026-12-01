"""v094: 우두머리 둘째 국면 글이 undefined로 나오던 문제(이데른 등 다섯)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    bad=[k for k,f in E(pg,"Object.entries(window.__k2.FOES).filter(([k,f])=>f.ph2).map(([k,f])=>[k,typeof f.ph2==='object'&&!!f.ph2.h&&!!f.ph2.l])") if not f]
    assert not bad,bad
    for foe,word in [('idern','향로가 바닥을 구른다'),('keeper','노가 열린다'),('ulrik',''),('haldF','옛 불이 일어선다'),('oldB','')]:
        E(pg,f"()=>{{const K=window.__k2;K.S.hp=999;K.S.party=null;K.S.bstory=null;K.startBattle('fight','{foe}')}}")
        pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.wait_for_timeout(100)
        E(pg,"()=>{const G=window.__k2.G;G.fhp=Math.floor(G.fmax/2)-1;G.sh=0}");E(pg,"window.__k2.bact('atk')")
        pg.wait_for_selector('.phase',timeout=8000);t=pg.inner_text('.phase');assert word in t and 'undefined' not in t,(foe,t)
        pg.wait_for_timeout(2600);t=pg.inner_text('#blog') if pg.locator('#blog').count() else pg.inner_text('body')
        assert 'undefined' not in t,(foe,t[-300:])
        E(pg,"()=>{const G=window.__k2.G;G.fhp=0}");E(pg,"window.__k2.bact('atk')");pg.wait_for_timeout(300)
        E(pg,"()=>{const K=window.__k2;if(K.G.on)K.endBattle(true)}");pg.wait_for_timeout(200)
        for _ in range(3):
            if pg.locator('#ov.on .btn.pri').count():pg.click('#ov.on .btn.pri');pg.wait_for_timeout(100)
    assert not errs,errs
    b.close();print('OK')

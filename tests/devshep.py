"""v095: 개발 창 「할데온 루트로」"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    pg.evaluate("()=>{const K=window.__k2;K.joinComp('kirien');K.S.party='kirien';K.grantBase()}");pg.click('#ov.on .btn.pri')
    pg.click('button[data-c=devp]');pg.click('#dov [data-dv=shgo]');pg.wait_for_timeout(200)
    assert pg.locator('#dov.on').count()==0
    t=pg.inner_text('#ov');assert '목자의 길' in t and '할데온' in t,t[:200]
    s=pg.evaluate("window.__k2.S");assert s['route']=='shep' and s['hald']>=2 and s['c3']==4,(s['route'],s['hald'])
    pg.click('#ov.on .btn.pri');pg.wait_for_timeout(100)
    assert '목자의 길' in pg.inner_text('body')
    assert not errs,errs
    b.close();print('OK')

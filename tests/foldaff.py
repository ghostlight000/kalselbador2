"""v107: 이야기 탭 도감·일지 접기 · 동료 호감 단계 표시"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.rod=1;K.S.fd={gbung:{n:1,mx:20,t:1}};K.render()}")
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(150)
    t=pg.inner_text('.M');assert '운하 잿빛 붕어' in t and '일지' in t
    jr=E(pg,"window.__k2.S.jr[0].x.slice(0,8)");assert jr in t
    pg.click('h2.fold[data-a=fdex]');pg.wait_for_timeout(100);t=pg.inner_text('.M')
    assert '물고기 도감' in t and '운하 잿빛 붕어' not in t and jr in t
    pg.click('h2.fold[data-a=jr]');pg.wait_for_timeout(100);t=pg.inner_text('.M')
    assert jr not in t and '일지' in t
    pg.click('h2.fold[data-a=jr]');pg.click('h2.fold[data-a=fdex]');pg.wait_for_timeout(100);t=pg.inner_text('.M')
    assert '운하 잿빛 붕어' in t and jr in t
    # 호감 단계
    E(pg,"()=>{const K=window.__k2;K.joinComp('kirien');K.S.party='kirien';K.S.aff.kirien=55;K.S.tab='place';K.render()}")
    pg.click('button[data-c=tab][data-a=place]');pg.wait_for_timeout(100)
    assert '호감 난롯불 6/10' in pg.inner_text('body')
    E(pg,"()=>{const K=window.__k2;K.S.rom='kirien';K.render()}");assert '호감 마음' in pg.inner_text('body')
    assert not errs,errs
    b.close();print('OK')

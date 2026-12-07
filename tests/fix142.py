"""v142: 성벽 밖 개울 칭호 「찬물의 인내」(최대 체력 +5)를 얻으면 그 자리에서 최대 체력이 오른다(전에는 다시 불러와야 올랐다)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    m0=E(pg,"window.__k2.S.mhp")
    E(pg,"()=>{const K=window.__k2;K.S.fd=K.S.fd||{};Object.keys(K.FISH).filter(k=>K.FISH[k].sp==='outskirts').forEach(k=>K.S.fd[k]={n:1,mx:1,t:1});fishTitleNew('outskirts')}")
    assert E(pg,"window.__k2.S.mhp")==m0+5,(m0,E(pg,"window.__k2.S.mhp"))
    assert E(pg,"window.__k2.S.mhp===calcMhp(window.__k2.S.st,window.__k2.S.lv)")
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

"""v126: 게임 중 설정에서 기록 코드 불러오기"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.coin=123;S.night=2;save();render()})()")
    pg.click('button[data-c=settings]');pg.click('#sov button[data-s2=copy]');pg.wait_for_function("document.querySelector('#svd').value.startsWith('KS2.')")
    code=pg.input_value('#svd');assert code.startswith('KS2.')
    pg.click('#sov button[data-s2=close]')
    E(pg,"(()=>{S.coin=999;S.night=3;save();render()})()")
    pg.click('button[data-c=settings]');pg.click('#sov summary:has-text("기록 코드 불러오기")')
    # 빈 칸 · 1편 코드 · 잘못된 코드
    pg.click('#sov button[data-s2=load]');assert '붙여 넣자' in pg.inner_text('#svl')
    pg.fill('#svi','KS1.abcdef');pg.click('#sov button[data-s2=load]');assert '1편의 기록이 있다면' in pg.inner_text('#svl')
    pg.fill('#svi','KS2.zzzz');pg.click('#sov button[data-s2=load]');assert '한 번 더' in pg.inner_text('#svl');pg.click('#sov button[data-s2=load]');pg.wait_for_timeout(200);assert '읽지 못했다' in pg.inner_text('#svl');assert E(pg,"S.coin")==999
    # 한 번 눌러서는 안 바뀌고 두 번 눌러야 불러온다
    pg.fill('#svi',code);pg.click('#sov button[data-s2=load]');assert '한 번 더' in pg.inner_text('#svl');assert E(pg,"S.coin")==999
    pg.click('#sov button[data-s2=load]');pg.wait_for_function("S.coin===123");assert E(pg,"S.night")==2
    assert not pg.is_visible('#sov.on')
    # 싸움 중에는 막는다
    E(pg,"startBattle('fight','dog')");pg.wait_for_function('window.__k2.G.on')
    E(pg,"settings()")
    pg.click('#sov summary:has-text("기록 코드 불러오기")');pg.fill('#svi',code);pg.click('#sov button[data-s2=load]');assert '싸움 중에는' in pg.inner_text('#svl')
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

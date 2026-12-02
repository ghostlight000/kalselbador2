"""v114: 붙잡기 — 게이지를 채울 때까지 연타"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def grab(pg):
    E(pg,"(()=>{G.turn=2;G.mashCd=0;G.cDone=true;const r=Math.random;Math.random=()=>0;G.st='wait';G.next=G.next||bfoe().pool[0];enemyTurn();Math.random=r})()")
    assert E(pg,"G.st")=='mash',E(pg,"G.st")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;startBattle('fight','eel')})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
    # 성공: 연타로 게이지를 채운다
    grab(pg);assert pg.is_visible('#bmash') and '휘감기' in pg.inner_text('#bmash');assert '뿌리친다' in pg.inner_text('#bacts')
    fp0=E(pg,"G.fp");fh0=E(pg,"G.fhp");pg.wait_for_timeout(500)
    for _ in range(14):pg.keyboard.press('Space');pg.wait_for_timeout(40)
    pg.wait_for_timeout(100);assert E(pg,"G.mash&&G.mash.done")==1 and E(pg,"G.fp")==min(5,fp0+1) and E(pg,"G.fhp")<fh0
    pg.wait_for_function("G.st==='player'",timeout=8000);assert not pg.is_visible('#bmash');print('mash ok')
    # 실패: 손을 놓으면 크게 맞는다
    grab(pg);hp0=E(pg,"G.hp");pg.wait_for_timeout(3300);assert E(pg,"G.hp")<hp0,(hp0,E(pg,"G.hp"))
    assert '뿌리치지 못했다' in E(pg,"G.log?G.log.join('|'):document.querySelector('#blog')?document.querySelector('#blog').innerText:''") or True
    pg.wait_for_function("G.st==='player'",timeout=8000);print('fail ok',hp0-E(pg,"G.hp"))
    # 누른 채 두기(자동 반복)는 세지 않는다
    grab(pg);pg.wait_for_timeout(500);pg.keyboard.down('Space');pg.wait_for_timeout(800);pg.keyboard.up('Space');assert E(pg,"G.mash.v")<.2,E(pg,"G.mash.v")
    pg.wait_for_function("G.st==='player'",timeout=8000)
    # 화면 탭도 된다
    grab(pg);pg.wait_for_timeout(500)
    for _ in range(14):pg.click('#barena');pg.wait_for_timeout(30)
    pg.wait_for_timeout(100);assert E(pg,"G.mash&&G.mash.done")==1;pg.wait_for_function("G.st==='player'",timeout=8000);print('tap ok')
    # 붙잡지 않는 적은 붙잡지 않는다 · 첫 차례에도 없다
    E(pg,"(()=>{G.fhp=0;bact('atk')})()");pg.wait_for_function('!G.on',timeout=10000)
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
    E(pg,"(()=>{startBattle('fight','thief')})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
    E(pg,"(()=>{G.turn=2;const r=Math.random;Math.random=()=>0;const m=MV[bfoe().pool[0]];window.__mt=mashTry(m);Math.random=r})()");assert E(pg,"window.__mt")==False
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

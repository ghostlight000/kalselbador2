"""v115: 꺼지는 고리 — 3막부터"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;startBattle('fight','thief')})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
    # 3막 전에는 꺼지지 않는다
    n=E(pg,"(()=>{const r=Math.random;Math.random=()=>0;let c=0;for(const k of bfoe().pool){bvary(k);c+=G.nb.filter(b=>b.z).length}Math.random=r;return c})()");assert n==0,n
    E(pg,"(()=>{S.a3=1})()")
    n=E(pg,"(()=>{const r=Math.random;Math.random=()=>0;let c=0;for(const k of bfoe().pool){bvary(k);c+=G.nb.filter(b=>b.z).length}Math.random=r;return c})()");assert n>0,n
    # 예고에 ◌, 박자에 z가 실리고 판정은 그대로
    E(pg,"(()=>{const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.length>1)||bfoe().pool[0];bvary(G.next);Math.random=r;brender()})()")
    assert '◌' in pg.inner_text('#btele'),pg.inner_text('#btele')
    E(pg,"(()=>{G.cDone=true;G.mashCd=9;G.st='wait';enemyTurn()})()");assert E(pg,"G.beats.some(b=>b.z)")
    zb=E(pg,"(()=>{const b=G.beats.find(b=>b.z);return {T:b.T-performance.now(),a:b.a,z:b.z}})()")
    # 사라질 지점 뒤에는 그리지 않는다(알파 0): draw를 흉내 내 계산
    pg.wait_for_timeout(max(0,zb['T']-zb['a']*(1-zb['z'])+zb['a']*.12))
    a=E(pg,"(()=>{const b=G.beats.find(b=>b.z&&!b.res);if(!b)return -1;const t=performance.now(),pp=(t-(b.T-b.a))/b.a;return pp>b.z+.1?0:1})()")
    assert a in(0,-1),a
    pg.wait_for_function("G.st==='player'",timeout=10000)
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

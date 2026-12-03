"""v117: 새 패턴 첫 만남 안내"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def fight(pg,foe):
    E(pg,f"(()=>{{startBattle('fight','{foe}')}})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
def arm(pg,key):
    E(pg,"(()=>{const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.some(x=>!x.f)&&!MV[k].sig);bvary(G.next);Math.random=r;G.cDone=true;G.mashCd=9;G.hp=999;G.st='wait'})()")
    assert E(pg,f"G.nb.some(b=>{key})"),key
def end(pg):
    pg.wait_for_function("G.st==='player'||!G.on",timeout=12000)
    if not E(pg,'G.on'):
        while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
        return
    E(pg,"(()=>{G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0);bact('atk')})()");pg.wait_for_function('!G.on',timeout=10000)
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{window.__phint=1;S.night=3;S.eda=1;S.ph={};S.party=''})()")
    # ▼: 처음엔 멈추고 알려 준다
    fight(pg,'halfw');arm(pg,"b.o==='h'");E(pg,"enemyTurn()")
    assert E(pg,"G.st")=='hint' and pg.is_visible('#bov.on');t=pg.inner_text('#bov');assert '받아칠 수 없는 일격' in t and '모르텐' in t,t
    pg.click('#bov [data-bo=phgo]');pg.wait_for_function("G.st==='enemy'",timeout=3000);assert E(pg,"G.beats.some(b=>b.o==='h')");pg.wait_for_function("G.st==='player'",timeout=10000)
    # 두 번째는 바로
    arm(pg,"b.o==='h'");E(pg,"enemyTurn()");assert E(pg,"G.st")=='enemy';end(pg);print('h ok')
    # ✕
    fight(pg,'glove');arm(pg,"b.o==='t'");E(pg,"enemyTurn()");assert '피할 수 없는 찌르기' in pg.inner_text('#bov');pg.click('#bov [data-bo=phgo]');pg.wait_for_function("G.st==='enemy'",timeout=3000);end(pg);print('t ok')
    # 붙잡기
    fight(pg,'eel');E(pg,"(()=>{G.turn=2;G.mashCd=0;G.cDone=true;G.hp=999;const r=Math.random;Math.random=()=>0;G.st='wait';G.next=bfoe().pool[0];G.nb=null;enemyTurn();Math.random=r})()")
    assert E(pg,"G.st")=='hint' and '붙잡기' in pg.inner_text('#bov');pg.click('#bov [data-bo=phgo]');pg.wait_for_function("G.st==='mash'",timeout=3000)
    pg.wait_for_timeout(500)
    for _ in range(14):pg.keyboard.press('Space');pg.wait_for_timeout(40)
    pg.wait_for_function("G.st==='player'",timeout=8000);end(pg);print('grab ok')
    # 꺼지는 고리(3막)
    E(pg,"(()=>{S.a3=1})()");fight(pg,'thief');E(pg,"(()=>{const r=Math.random;Math.random=()=>0.99;G.next=bfoe().pool.find(k=>MV[k].b.length>1&&!MV[k].sig)||bfoe().pool[0];bvary(G.next);Math.random=r;G.nb.forEach((x,i)=>{x.o=null;if(i===G.nb.length-1&&!x.f)x.z=.58});G.nbk=G.next;G.cDone=true;G.hp=999;G.st='wait'})()")
    if E(pg,"G.nb.some(b=>b.z)"):
        E(pg,"enemyTurn()");assert '꺼지는 고리' in pg.inner_text('#bov');pg.click('#bov [data-bo=phgo]');pg.wait_for_function("G.st==='enemy'",timeout=3000);print('fade ok')
    assert E(pg,"Object.keys(S.ph).sort().join(',')") in ('fade,grab,h,t','grab,h,t'),E(pg,"S.ph")
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

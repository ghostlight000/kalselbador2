"""v116: 회피만 되는 일격(▼) · 받아치기만 되는 찌르기(✕)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def arm(pg):
    E(pg,"(()=>{const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.some(x=>!x.f)&&!MV[k].sig);bvary(G.next);Math.random=r;G.cDone=true;G.mashCd=9;G.st='wait';brender()})()")
def turn(pg):
    E(pg,"(()=>{G.st='wait';enemyTurn()})()")
def hit_at(pg,kind):
    # 표시가 붙은 박을 그 박의 정확한 때에 누른다
    return E(pg,f"(()=>{{const b=G.beats.find(b=>b.o&&!b.res);G.beats.forEach(x=>{{if(x!==b&&!x.res)x.res='dodge'}});press('{kind}',b.T-CFG.lat);return b.res}})()")
def fight(pg,foe):
    E(pg,f"(()=>{{startBattle('fight','{foe}')}})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
def done(pg):pg.wait_for_function("G.st==='player'",timeout=10000)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3})()")
    # 1막에는 없다
    fight(pg,'halfw');arm(pg);assert not E(pg,"G.nb.some(b=>b.o)")
    E(pg,"(()=>{S.eda=1})()")
    # ▼ 받아칠 수 없다: 받아치면 맞고, 회피하면 피한다
    arm(pg);assert E(pg,"G.nb.some(b=>b.o==='h')");t=pg.inner_text('#btele');assert '▼' in t and '받아칠 수 없다' in t,t
    turn(pg);hp=E(pg,"G.hp");assert hit_at(pg,'parry')=='hit' and E(pg,"G.hp")<hp;done(pg)
    arm(pg);turn(pg);assert hit_at(pg,'dodge')=='dodge';done(pg);print('heavy ok')
    E(pg,"(()=>{G.fhp=0;bact('atk')})()");pg.wait_for_function('!G.on',timeout=10000)
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
    # ✕ 피할 수 없다: 회피하면 맞고, 받아치면 받아친다
    fight(pg,'glove');arm(pg);assert E(pg,"G.nb.some(b=>b.o==='t')");t=pg.inner_text('#btele');assert '✕' in t and '피할 수 없다' in t,t
    turn(pg);hp=E(pg,"G.hp");assert hit_at(pg,'dodge')=='hit' and E(pg,"G.hp")<hp;done(pg)
    arm(pg);turn(pg);fh=E(pg,"G.fhp");assert hit_at(pg,'parry')=='parry' and E(pg,"G.fhp")<fh;done(pg);print('thrust ok')
    # 받아치기만 되는 박은 받아침 판정이 1.25배 넓다
    arm(pg);turn(pg);r=E(pg,"(()=>{const b=G.beats.find(b=>b.o==='t');G.beats.forEach(x=>{if(x!==b&&!x.res)x.res='dodge'});const w=BW();press('parry',b.T-CFG.lat+w.p*fkW(b)*1.15);return b.res})()");assert r=='parry',r;done(pg)
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

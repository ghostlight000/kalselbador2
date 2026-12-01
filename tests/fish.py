"""v092: 낚시 1판 — 노엘, 수동 낚시(챔질·감기·줄 끊김·헛챔질), 드리워 두기, 도감"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
E=lambda pg,x:pg.evaluate(x)
HIT="()=>{const K=window.__k2,F=K.FG,b=F.beats.filter(b=>!b.res&&!b.f).sort((a,b)=>a.T-b.T)[0];F.beats.filter(x=>!x.res&&x.f).forEach(x=>x.res=1);if(!b){K.fishPress();return}b.T=performance.now();K.fishPress()}"
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=1;K.S.loc='docks';K.S.inv.flour=3;K.render()}")
    assert pg.locator('.M button[data-c=noel]').count()==1 and pg.locator('.M button[data-c=fishgo]').count()==0 and pg.locator('.M button[data-c=fishauto]').count()==0
    pg.click('.M button[data-c=noel]');assert '노엘' in pg.inner_text('#ov');choose(pg,'낚싯대를 받는다');choose(pg,'고맙다고 한다')
    assert E(pg,"window.__k2.S.rod")==1
    assert pg.locator('.M button[data-c=fishauto]').count()==0
    pg.click('button[data-c=fishgo]');pg.wait_for_selector('#fov.on [data-fm=auto]')
    assert pg.locator('#fov [data-fm=tut]').count()==0
    # 0) 가르침: 처음 직접 낚기는 노엘의 가르침
    pg.click('#fov [data-fm=hand]');assert '노엘의 가르침' in pg.inner_text('#fov');pg.click('#fov [data-ft]');pg.wait_for_selector('#fcv')
    assert E(pg,"window.__k2.FG.tut") and E(pg,"window.__k2.S.inv.flour")==3
    E(pg,"()=>{const F=window.__k2.FG,b=F.beats.find(x=>x.f);b.T=performance.now();window.__k2.fishPress()}")
    assert E(pg,"window.__k2.FG.st")=='wait'   # 가짜를 채도 끝나지 않는다
    pg.wait_for_timeout(100);E(pg,"()=>{const F=window.__k2.FG;F.ten=3}");
    E(pg,HIT);assert E(pg,"window.__k2.FG.st")=='fight'
    E(pg,"()=>{window.__k2.FG.ten=3}");pg.wait_for_timeout(150);assert E(pg,"window.__k2.FG.st")=='fight'  # 가르침에선 줄이 안 끊긴다
    for _ in range(60):
        if E(pg,"window.__k2.FG.st")=='done':break
        E(pg,HIT);pg.wait_for_timeout(30)
    t=pg.inner_text('#fov');assert '그게 다야' in t and E(pg,"window.__k2.S.ftut")==1,t
    pg.click('#fov [data-fx]');pg.wait_for_timeout(100)
    pg.click('button[data-c=fishgo]');pg.wait_for_selector('#fov [data-fm=tut]')
    pg.click('#fov [data-fm=hand]');pg.wait_for_selector('#fov.on [data-fb=none]')
    # 1) 잡기
    pg.click('#fov [data-fb=none]');pg.wait_for_selector('#fcv')
    assert not E(pg,"window.__k2.FG.tut")
    for _ in range(60):
        if E(pg,"window.__k2.FG.st")=='done':break
        E(pg,HIT);pg.wait_for_timeout(30)
    t=pg.inner_text('#fov');assert 'cm' in t and ('도감에 새로 올랐다' in t or '운하 잿빛 붕어' in t),t
    fd=E(pg,"window.__k2.S.fd");assert 1<=len(fd)<=2,fd
    id0=list(fd)[-1];assert E(pg,f"window.__k2.FISH['{id0}'].r")<=1
    # 2) 헛챔질
    pg.click('#fov [data-fr]');pg.click('#fov [data-fb=flour]');pg.wait_for_selector('#fcv')
    assert E(pg,"window.__k2.S.inv.flour")==2
    E(pg,"()=>{const F=window.__k2.FG;F.beats=[{T:performance.now(),a:600,f:1,bite:1}];window.__k2.fishPress()}")
    assert '헛챔질' in pg.inner_text('#fov')
    # 3) 줄 끊김
    pg.click('#fov [data-fr]');pg.click('#fov [data-fb=none]');pg.wait_for_selector('#fcv');E(pg,HIT)
    assert E(pg,"window.__k2.FG.st")=='fight'
    E(pg,"()=>{const F=window.__k2.FG;F.ten=F.tmax}");pg.wait_for_timeout(200)
    assert '줄이 끊겼다' in pg.inner_text('#fov')
    # 4) 귀한 것: 버티기 · 기억 조각
    pg.click('#fov [data-fr]');pg.click('#fov [data-fb=flour]');pg.wait_for_selector('#fcv')
    E(pg,"()=>{const K=window.__k2,F=K.FG;F.id='carp';F.f=K.FISH.carp;F.hp=F.f.hp;F.sh=F.f.sh}");E(pg,HIT);pg.wait_for_timeout(150)
    assert '버티기' in pg.inner_text('#fhud')
    for _ in range(60):
        if E(pg,"window.__k2.FG.st")=='done':break
        E(pg,HIT);pg.wait_for_timeout(30)
    t=pg.inner_text('#fov');assert '닻 문장 잉어' in t and '열두 척' in t,t
    pg.click('#fov [data-fx]');pg.wait_for_timeout(100);assert pg.locator('#fov.on').count()==0
    # 5) 드리워 두기
    pg.click('.M button[data-c=fishgo]');pg.click('#fov [data-fm=auto]');pg.click('#fov [data-fa=none]')
    assert E(pg,"window.__k2.S.act.t")=='q'
    E(pg,"()=>{const K=window.__k2;K.S.act.t0-=K.S.act.d*1000+10;K.tick()}");pg.wait_for_timeout(300)
    t=pg.inner_text('#ov');assert '낚싯대를 거둔다' in t and '마리' in t,t
    pg.click('#ov.on .btn.pri')
    # 6) 도감
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(200);t=pg.inner_text('.M');assert '물고기 도감' in t and '닻 문장 잉어' in t and '/30' in t,t[:500]
    pg.click('button[data-c=tab][data-a=place]');pg.wait_for_timeout(100)
    pg.click('.M button[data-c=noel]');assert 'cm가 제일 크군' in pg.inner_text('#ov')
    assert not errs,errs
    b.close();print('OK')

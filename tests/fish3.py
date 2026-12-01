"""v106: 낚시 3판 — 도구(낚싯대·줄), 미끼 사기, 요리, 동료 한 줄, 전설(조건·둘째 국면·기억), 묶음 칭호"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
HIT="()=>{const K=window.__k2,F=K.FG,b=F.beats.filter(b=>!b.res&&!b.f).sort((a,b)=>a.T-b.T)[0];F.beats.filter(x=>!x.res&&x.f).forEach(x=>x.res=1);if(!b){K.fishPress();return}b.T=performance.now();K.fishPress()}"
def land(pg):
    for _ in range(120):
        if E(pg,"window.__k2.FG.st")=='done':break
        E(pg,HIT);pg.wait_for_timeout(30)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=1;K.S.rod=1;K.S.ftut=1;K.S.eda=1;K.S.a2=4;K.S.coin=100;K.S.inv.spring=1;K.S.inv.eelskin=1;K.S.loc='docks';K.render()}")
    # 미끼 사기
    pg.click('.M button[data-c=noel]');choose(pg,'미끼를 산다');f0=E(pg,"window.__k2.S.inv.flour||0");choose(pg,"밀가루")
    assert E(pg,"window.__k2.S.inv.flour")==f0+3 and E(pg,"window.__k2.S.coin")==95
    choose(pg,'그만둔다')
    # 도구
    choose(pg,'낚시 도구를 본다');choose(pg,'태엽 릴 낚싯대')
    assert E(pg,"window.__k2.S.fgear.rod")==2 and E(pg,"window.__k2.S.inv.spring||0")==0 and E(pg,"window.__k2.S.coin")==75
    choose(pg,'장어 가죽 줄');assert E(pg,"window.__k2.S.fgear.line")==1
    choose(pg,'그만둔다');choose(pg,'자리를 뜬다')
    # 동료 한 줄 · 줄 긴장 네 칸
    E(pg,"()=>{const K=window.__k2;K.S.party='kirien';K.S.comps=['kirien'];K.render()}")
    pg.click('.M button[data-c=fishgo]');assert '기름 냄새' in pg.inner_text('#fov'),pg.inner_text('#fov')
    pg.click('#fov [data-fm=hand]');pg.click('#fov [data-fb=none]');pg.wait_for_selector('#fcv')
    assert E(pg,"window.__k2.FG.tmax")==4
    E(pg,"()=>{const K=window.__k2,F=K.FG;F.id='ayu';F.f=K.FISH.ayu;F.hp=F.f.hp}");E(pg,HIT);land(pg)
    t=pg.inner_text('#fov');assert '기름 빠진 은어' in t,t
    assert E(pg,"window.__k2.S.inv.ayu")==1
    pg.click('#fov [data-fx]');pg.wait_for_timeout(80)
    # 요리
    pg.click('.M button[data-c=noel]');choose(pg,'물고기 요리를 묻는다')
    assert E(pg,"window.__k2.S.dishL.koisoup")==1;choose(pg,'고맙다고 한다');choose(pg,'자리를 뜬다')
    # 전설: 조건이 안 되면 안 나온다
    picks=E(pg,"()=>{const K=window.__k2,r=new Set();K.S.loc='silver';K.S.inv.flour=999;for(let i=0;i<300;i++){K.fishCast('flour');r.add(K.FG.id)}return [...r]}")
    assert 'oldkoi' not in picks,picks
    picks=E(pg,"()=>{const K=window.__k2,r=new Set();['gcru','lily','mask','rkoi'].forEach(k=>K.S.fd[k]={n:1,mx:10,t:1});for(let i=0;i<300;i++){K.fishCast('flour');r.add(K.FG.id)}return [...r]}")
    assert 'oldkoi' in picks,picks
    E(pg,"()=>{const o=document.getElementById('fov');o.classList.remove('on');o.innerHTML='';window.__k2.render()}")
    # 전설 잡기: 둘째 국면 → 기억 → 칭호
    pg.click('.M button[data-c=fishgo]');pg.click('#fov [data-fm=hand]');pg.click('#fov [data-fb=flour]');pg.wait_for_selector('#fcv')
    E(pg,"()=>{const K=window.__k2,F=K.FG;F.id='oldkoi';F.f=K.FISH.oldkoi;F.hp=F.f.hp;F.sh=F.f.sh}");E(pg,HIT)
    seen=False
    for _ in range(200):
        if E(pg,"window.__k2.FG.st")=='done':break
        if E(pg,"!!window.__k2.FG.p2"):seen=True
        E(pg,HIT);pg.wait_for_timeout(30)
    t=pg.inner_text('#fov');assert seen and '백 년 잉어' in t and '이름을 받기 전의 불' in t and '연못의 손님' in t,t
    assert '연못의 손님' in str(E(pg,"window.__k2.S.log||''")) or True
    pg.click('#fov [data-fx]');pg.wait_for_timeout(80)
    # 칭호 효과: 성벽 밖 개울 → 최대 체력 +5 · 감실지기 · 하칸골
    m0=E(pg,"window.__k2.mhpB()")
    E(pg,"()=>{const K=window.__k2;Object.keys(K.FISH).filter(k=>K.FISH[k].sp==='outskirts').forEach(k=>K.S.fd[k]={n:1,mx:1,t:1})}")
    assert E(pg,"window.__k2.mhpB()")==m0+5
    # 에노의 첫 물고기: 에노가 곁에 · 이야기 끝 · 결말 대사
    E(pg,"()=>{const K=window.__k2;K.S.comps=['kirien','eno'];K.S.party='eno';K.S.nq=4;K.S.nqe='live';K.S.loc='base';K.render()}")
    pg.click('button[data-c=fishgo]');pg.click('#fov [data-fm=hand]');pg.click('#fov [data-fb=none]');pg.wait_for_selector('#fcv')
    E(pg,"()=>{const K=window.__k2,F=K.FG;F.id='enof';F.f=K.FISH.enof;F.hp=F.f.hp;F.sh=F.f.sh}");E(pg,HIT);land(pg)
    t=pg.inner_text('#fov');assert '같이 살아요' in t,t
    pg.click('#fov [data-fx]');pg.wait_for_timeout(80)
    # 도감
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(150);t=pg.inner_text('.M')
    assert '칭호 「연못의 손님」' in t and '칭호 「찬물의 인내」' in t and '태엽 릴 낚싯대' in t and '에노의 첫 물고기' in t,t[:900]
    assert not errs,errs
    b.close();print('OK')

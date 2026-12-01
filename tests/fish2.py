"""v105: 낚시 2판 — 새 낚시터 다섯(열리는 조건), 물고기 서른, 기억 조각, 노엘의 새 낚시터 안내, 도감"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
HIT="()=>{const K=window.__k2,F=K.FG,b=F.beats.filter(b=>!b.res&&!b.f).sort((a,b)=>a.T-b.T)[0];F.beats.filter(x=>!x.res&&x.f).forEach(x=>x.res=1);if(!b){K.fishPress();return}b.T=performance.now();K.fishPress()}"
def land(pg):
    for _ in range(80):
        if E(pg,"window.__k2.FG.st")=='done':break
        E(pg,HIT);pg.wait_for_timeout(30)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    # 데이터: 낚시터 여섯 × 다섯, 전설 셋, 기억 조각은 드묾·귀함마다
    F=E(pg,"Object.values(window.__k2.FISH).map(f=>[f.sp,f.r,!!f.mem])")
    assert len(F)==30,len(F)
    from collections import Counter
    c=Counter(x[0] for x in F);assert all(v==5 for v in c.values()) and len(c)==6,c
    assert sum(1 for x in F if x[1]==3)==3
    assert all(x[2] for x in F if x[1] in (1,2,3)) and not any(x[2] for x in F if x[1]==0)
    # 낚싯대만 있을 때: 부두만
    E(pg,"()=>{const K=window.__k2;K.S.night=1;K.S.rod=1;K.S.ftut=1;K.S.inv.meat=5;K.S.inv.moss=5;K.S.inv.flour=5;K.S.loc='works';K.render()}")
    assert pg.locator('.M button[data-c=fishgo]').count()==0
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(150);t=pg.inner_text('.M')
    assert '아직 열리지 않은 낚시터' in t and '하칸골 냉각수로' not in t and '/30' in t and '기억 조각 0/18' in t,t[:600]
    pg.click('button[data-c=tab][data-a=place]');pg.wait_for_timeout(100)
    # 2막: 하칸골·변두리 · 물길 아래(a2>=2)
    E(pg,"()=>{const K=window.__k2;K.S.eda=1;K.S.a2=2;K.render()}")
    assert pg.locator('.M button[data-c=fishgo]').count()==1
    # 노엘이 새 낚시터를 알려 준다
    E(pg,"()=>{const K=window.__k2;K.S.loc='docks';K.render()}")
    pg.click('.M button[data-c=noel]');t=pg.inner_text('#ov');assert '냉각수로' in t,t
    assert set(E(pg,"Object.keys(window.__k2.S.fsn)"))=={'works','outskirts','under'}
    pg.click('#ov.on button:has-text("자리를 뜬다")');pg.wait_for_timeout(80)
    # 하칸골 냉각수로에서 직접 낚기: 그 낚시터 물고기만 걸린다
    E(pg,"()=>{const K=window.__k2;K.S.loc='works';K.render()}")
    pg.click('.M button[data-c=fishgo]');pg.click('#fov [data-fm=hand]');pg.click('#fov [data-fb=none]');pg.wait_for_selector('#fcv')
    pg.wait_for_timeout(120);assert '김' in pg.inner_text('#fmsg'),pg.inner_text('#fmsg')
    sp=E(pg,"window.__k2.FG.f.sp");assert sp=='works',sp
    land(pg);t=pg.inner_text('#fov');assert 'cm' in t,t
    # 귀함 · 기억 조각: 풀무 수염 메기
    pg.click('#fov [data-fr]');pg.click('#fov [data-fb=meat]');pg.wait_for_selector('#fcv')
    E(pg,"()=>{const K=window.__k2,F=K.FG;F.id='bellow';F.f=K.FISH.bellow;F.hp=F.f.hp;F.sh=F.f.sh}");E(pg,HIT);land(pg)
    t=pg.inner_text('#fov');assert '풀무 수염 메기' in t and '매듭' in t,t
    assert E(pg,"window.__k2.S.fm.bellow")==1
    pg.click('#fov [data-fx]');pg.wait_for_timeout(100)
    # 드리워 두기: 그 낚시터 흔한 것
    pg.click('.M button[data-c=fishgo]');pg.click('#fov [data-fm=auto]');pg.click('#fov [data-fa=none]')
    E(pg,"()=>{const K=window.__k2;K.S.act.t0-=K.S.act.d*1000+10;K.tick()}");pg.wait_for_timeout(300)
    t=pg.inner_text('#ov');assert '하칸골 냉각수로' in E(pg,"document.body.innerText") or '마리' in t,t
    assert any(k in E(pg,"Object.keys(window.__k2.S.fd)") for k in ('gob','slag'))
    pg.click('#ov.on .btn.pri')
    # 전설은 아직 걸리지 않는다
    picks=E(pg,"()=>{const K=window.__k2,r=new Set();K.S.loc='under';for(let i=0;i<400;i++){K.fishCast('flour');r.add(K.FG.id);}return [...r]}")
    assert 'memcat' not in picks and all(E(pg,f"window.__k2.FISH['{k}'].sp")=='under' for k in picks),picks
    E(pg,"()=>{const o=document.getElementById('fov');o.classList.remove('on');o.innerHTML='';}")
    # 은방울 언덕(a2>=4), 저택 지하(nq>=2)
    E(pg,"()=>{const K=window.__k2;K.S.loc='silver';K.render()}");assert pg.locator('.M button[data-c=fishgo]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.a2=4;K.render()}");assert pg.locator('.M button[data-c=fishgo]').count()==1
    E(pg,"()=>{const K=window.__k2;K.S.loc='base';K.render()}");assert pg.locator('button[data-c=fishgo]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.nq=2;K.render()}");assert pg.locator('button[data-c=fishgo]').count()==1
    # 도감
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(150);t=pg.inner_text('.M')
    assert '하칸골 냉각수로' in t and '풀무 수염 메기' in t and '기억 조각 1/' in t and '저택 지하 물길' in t and '아직 열리지 않은 낚시터' not in t,t[:800]
    assert not errs,errs
    b.close();print('OK')

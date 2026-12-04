"""v108: 주문을 기술에서 나눈다 — 마력, 음절 박자, 주문 점수, 이야기 속 주문, 옛 저장 이전"""
import pathlib,json
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
def step(pg,ok):
    pg.wait_for_function('window.__k2.G.q&&!window.__k2.G.q.done',timeout=5000);E(pg,f"()=>{{const K=window.__k2;K.G.q.done=true;K.castStep({'true' if ok else 'false'})}}");pg.wait_for_timeout(330)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    # 깨어나기 전: 주문 카드 없음, 전투에 주문 단추 없음
    pg.click('button[data-c=tab][data-a=char]');assert '주문 점수' not in pg.inner_text('.M');pg.click('button[data-c=tab][data-a=place]')
    E(pg,"window.__k2.startBattle('fight','dog')");pg.click('#bov .btn.pri');pg.wait_for_function("window.__k2.G.st==='player'")
    assert pg.locator('#bacts [data-ba=spell]').count()==0 and pg.is_hidden('#bmprow')
    E(pg,"()=>{const K=window.__k2;K.G.fhp=0;K.endBattle('win')}");pg.click('#ov.on .btn.pri')
    # 깨어남(개발 단추와 같은 상태) + 레벨 7 → 주문 점수 2
    E(pg,"()=>{const K=window.__k2;K.S.mg=1;K.S.mgw='spirit';K.S.spl=['spirit'];K.S.lv=7;K.S.spp=2;K.render()}")
    pg.click('button[data-c=tab][data-a=char]');t=pg.inner_text('.M');assert '주문 점수 2' in t and '이야기 속에서 얻는 주문' in t,t[-800:]
    assert '혼불' in t and pg.locator('button[data-c=splearn][data-a=spirit]').count()==0
    pg.click('button[data-c=splearn][data-a=crack]');pg.click('button[data-c=splearn][data-a=flow]')
    assert E(pg,"window.__k2.S.spl")==['spirit','crack','flow'] and E(pg,"window.__k2.S.spp")==0
    E(pg,"()=>{const K=window.__k2;K.S.lv=9;K.S.xp=0;K.gainXp(9999)}");assert E(pg,"window.__k2.S.spp")==1
    pg.click('button[data-c=tab][data-a=place]')
    # 전투: 마력 칸, 주문 메뉴, 박자
    E(pg,"window.__k2.startBattle('fight','dog')");pg.click('#bov .btn.pri');pg.wait_for_function("window.__k2.G.st==='player'")
    mx=E(pg,"window.__k2.G.mpx");assert mx==E(pg,"window.__k2.mpMax()") and E(pg,"window.__k2.G.mp")==mx and pg.is_visible('#bmprow')
    pg.click('#bacts [data-ba=spell]');assert pg.locator('#bacts [data-ba=sp]').count()==3
    # 금 긋기: 세 음절 중 하나만 맞춤 → 약하게, 다음 공격 강화
    f0=E(pg,"window.__k2.G.fhp");pg.click('#bacts [data-k=crack]');assert '「갈」' in pg.inner_text('#bacts')
    z=[E(pg,"window.__k2.G.q.z[0]")];step(pg,True);z.append(E(pg,"window.__k2.G.q.z[0]"));step(pg,False);z.append(E(pg,"window.__k2.G.q.z[0]"));step(pg,False);pg.wait_for_timeout(200)
    assert abs(z[0]-z[1])>=.14 and abs(z[1]-z[2])>=.14,z
    d=f0-E(pg,"window.__k2.G.fhp");st=E(pg,"window.__k2.S.st[1]");assert d==round((4+st)*.8) or d==int((4+st)*.8+.5),(d,st)
    assert E(pg,"window.__k2.G.mark")==2
    E(pg,"()=>{const K=window.__k2;K.G.fhp=0;K.endBattle('win')}");pg.wait_for_timeout(300);pg.click('#ov.on .btn.pri')
    # 모든 음절이 틀리면 말이 엉킨다(마력만 쓴다)
    E(pg,"window.__k2.startBattle('fight','dog')");pg.click('#bov .btn.pri');pg.wait_for_function("window.__k2.G.st==='player'")
    f0=E(pg,"window.__k2.G.fhp");m0=E(pg,"window.__k2.G.mp");E(pg,"window.__k2.castStart('spirit')");step(pg,False);step(pg,False);pg.wait_for_timeout(250)
    assert E(pg,"window.__k2.G.mp")==m0-2 and '혼불이 적을 감싼다' not in pg.inner_text("#blog")
    assert '말이 엉켰다' in pg.inner_text('#bt') or '엉켜' in pg.inner_text('#blog')
    E(pg,"()=>{const K=window.__k2;K.G.fhp=0;K.endBattle('win')}");pg.wait_for_timeout(300);pg.click('#ov.on .btn.pri')
    # 이야기 속 주문: 둘째 판 → 이름 부르기
    E(pg,"()=>{const K=window.__k2;K.S.e2=5;K.spGiftCheck()}")
    assert 'name' in E(pg,"window.__k2.S.spl") and pg.locator('#ov.on').count()==0
    assert '이름 부르기' in E(pg,"window.__k2.S.jr[0].x") and '✦' in pg.inner_text('.top')
    pg.click('button[data-c=tab][data-a=char]');t=pg.inner_text('.M');assert '새로 떠올랐다' in t and '이름을 가르쳤다' in t
    pg.click('button[data-c=tab][data-a=place]');assert E(pg,"window.__k2.S.spNew")==[]
    # 옛 저장(v12, 깨어남 · 혼불 · 방전 · 바람막이가 기술 목록에)
    old=E(pg,"()=>{const K=window.__k2;const o=JSON.parse(JSON.stringify(K.S));o.v=12;o.mg=1;o.mgw='shock';o.lv=5;o.sk=['stance','shock','spirit','windward'];o.skp=0;delete o.spl;delete o.spp;return JSON.stringify(o)}")
    E(pg,f"()=>{{localStorage.setItem('kalsel2',{json.dumps(old)})}}");pg.goto(url);pg.wait_for_timeout(400)
    s=E(pg,"window.__k2.S");assert s['v']==13 and s['sk']==['stance'] and set(s['spl'])=={'shock','spirit','windward'} and s['skp']==1 and s['spp']==0,(s['sk'],s['spl'],s['skp'],s['spp'])
    assert not errs,errs
    b.close();print('OK')

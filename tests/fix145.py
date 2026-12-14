"""v145: 할 일 점검(goalCheck · 할 일 상자 경고) · 문제 알리기 · 울릭의 선택과 마지막 밤 단둘이가 마지막 싸움 앞과 엔딩에 남는다"""
import pathlib,json
from playwright.sync_api import sync_playwright
url=pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(permissions=['clipboard-read','clipboard-write']);pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.grantBase();['kirien','oswin','kasimir','barg'].forEach(c=>K.joinComp(c))}")
    for _ in range(8):
        if pg.locator('#ov.on').count()==0:break
        pg.locator('#ov.on button').last.click();pg.wait_for_timeout(80)
    J=(pathlib.Path(__file__).parent/'data'/'forgot.json').read_text()
    E(pg,"j=>{S=scrub(JSON.parse(j));migrate();S.loc='base';window.__k2.render()}".replace('j=>','(j)=>')) if False else pg.evaluate("j=>{S=scrub(JSON.parse(j));migrate();S.loc='base';render()}",J)
    print(E(pg,"JSON.stringify([goalNow()&&goalNow().t,goalNow()&&goalNow().at])"))
    assert E(pg,"goalCheck()") is None
    assert pg.locator('.gstk').count()==0
    # v144 같은 꼬임을 일부러 만든다: 잊은 사람 단추가 뜨지 않는다
    E(pg,"()=>{S.rq={shoe:1};render()}")
    r=E(pg,"goalCheck()");assert r and r['why']=='단추가 뜨지 않는다',r
    assert pg.locator('.gstk').count()==1
    # 문제 알리기
    E(pg,"settings()");pg.click('button[data-s2=report]');pg.wait_for_timeout(500)
    t=pg.input_value('#svd');assert '문제 알리기' in t and '잊은 사람' in t and '단추가 뜨지 않는다' in t and 'KS2.' in t,t[:300]
    assert '(여기에 적어 주세요)' in t
    E(pg,"()=>{S.rq=0;closeSettings()}")
    # 울릭의 선택 · 마지막 밤
    E(pg,"()=>{Object.assign(S,{route:'ret',rtUj:1,rom:'kirien',romF:'kirien'});S.amn=null}")
    L=E(pg,"payX()");assert any('대검을 꽂고' in x for x in L) and any('놋등' in x for x in L),L
    ep=' '.join(E(pg,"R4EP('retN')"));assert '계단 아래까지 함께' in ep,ep
    ep=' '.join(E(pg,"R4EP('retG')"));assert '울릭' not in ep or '계단 아래까지' not in ep
    E(pg,"()=>{S.rtUj=0}");assert any('오지 않았다' in x for x in E(pg,"payX()"))
    E(pg,"()=>{S.romF='barg'}");assert not any('놋등' in x for x in E(pg,"payX()"))
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

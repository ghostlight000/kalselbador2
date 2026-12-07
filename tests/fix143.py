"""v143: 일곱째 문을 지났는데 3막 표시(S.a3)가 꺼진 기록에서 「잊은 사람」 첫 단추가 안 뜨던 것 · 개발 창 「이야기 단계」가 3막 표시를 끄지 않는다"""
import pathlib
from playwright.sync_api import sync_playwright
url=pathlib.Path(__file__).resolve().parent.parent.joinpath('index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.grantBase();['kirien','oswin','kasimir'].forEach(c=>K.joinComp(c))}")
    for _ in range(8):
        if pg.locator('#ov.on').count()==0:break
        pg.locator('#ov.on button').last.click();pg.wait_for_timeout(80)
    E(pg,"()=>{const S=window.__k2.S;Object.assign(S,{eda:1,acad:1,mg:1,a2:6,rev:1,revd:1,hunt:1,h2:6,a3:0,br:5,idM:1,amn:'oswin',rq:0,loc:'base',party:'kasimir'});save()}")
    pg.reload();pg.wait_for_timeout(400);E(pg,"window.__k2.render()")
    assert E(pg,"window.__k2.S.a3")==1
    assert pg.locator('.M button:has-text("오스윈의 빈자리")').count()==1
    # 실행 중에 꺼져도 틱에서 바로잡는다
    E(pg,"()=>{window.__k2.S.a3=0}");pg.wait_for_timeout(800);E(pg,"window.__k2.render()")
    assert pg.locator('.M button:has-text("오스윈의 빈자리")').count()==1
    # 개발 창 「이야기 단계」
    E(pg,"()=>{DV.rev()}");assert E(pg,"window.__k2.S.a3")==1
    # 회색 마차는 함께 걷는 동료를 데려가지 않는다(호감이 가장 높아도)
    assert E(pg,"(()=>{const S=window.__k2.S;S.amn=null;S.aff={kirien:10,oswin:90,kasimir:20};S.party='oswin';return takePick()})()")=='kasimir'
    # 끌려간 동료가 함께 걷는 것으로 남은 기록은 다른 동료로 바꾼다
    E(pg,"()=>{const S=window.__k2.S;S.taken='oswin';S.party='oswin'}");pg.wait_for_timeout(800)
    assert E(pg,"window.__k2.S.party")!='oswin'
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

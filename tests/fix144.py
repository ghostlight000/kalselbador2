"""v144: 한 저장 키를 두 기능이 같이 쓰던 것 — 공방 부탁(S.rqo)과 잊은 사람(S.rq) · 베렌의 병 대답(S.bAns)과 브리타(S.bm)"""
import pathlib,json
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
    # 플레이어 기록과 같은 모양: 공방 부탁이 S.rq를 덮었다 · 브리타 뒤 베렌의 병 대답이 S.bm에 섞였다
    E(pg,"()=>{const S=window.__k2.S;Object.assign(S,{eda:1,acad:1,mg:1,a2:6,rev:1,revd:1,hunt:1,h2:6,a3:1,a3h:1,br:5,idM:1,amn:'oswin',rq:{shoe:1,coat:1},loc:'base',party:'kasimir',bm:{1:2,2:1},spl:['windward']});save()}")
    pg.reload();pg.wait_for_timeout(400);E(pg,"window.__k2.render()")
    s=E(pg,"window.__k2.S")
    assert s['rq']==0 and s['rqo']=={'shoe':1,'coat':1},(s['rq'],s.get('rqo'))
    assert s['bAns']=={'1':2,'2':1} and s['bm']==1,(s.get('bAns'),s.get('bm'))
    assert pg.locator('.M button:has-text("오스윈의 빈자리")').count()==1
    # 이제 둘이 서로 덮지 않는다
    E(pg,"()=>{const S=window.__k2.S;S.rq=1;S.rqo={};CMD.rask('shoe')}")
    assert E(pg,"window.__k2.S.rq")==1 and E(pg,"window.__k2.S.rqo.shoe")==1
    E(pg,"()=>{const S=window.__k2.S;S.bm=2;S.bAns={};window.__k2.SCENE.shbotE(3,2)}")
    assert E(pg,"window.__k2.S.bm")==2 and E(pg,"window.__k2.S.bAns['3']")==2
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

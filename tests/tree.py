"""v119: 기술 나무"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1100});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    st=E(pg,"OSK[S.og]");assert E(pg,"S.tkv")==1 and E(pg,"tkPts()")==0
    pg.click('button[data-c=tab][data-a=char]');assert pg.locator('.ktr .ktrn').count()==20
    assert pg.locator(f'.ktrn.own[data-a={st}]').count()==1
    # 레벨 2: 1단계만, 점수 하나
    E(pg,"(()=>{gainXp(xpNeed(1));render()})()");assert E(pg,"S.lv")==2 and E(pg,"tkPts()")==1
    assert '점수 1' in pg.inner_text('.card:has(.ktr)')
    pg.click('button[data-c=tksel][data-a=hamstring]');assert '레벨 4 필요' in pg.inner_text('.ktrd') or '위 단계를 먼저' in pg.inner_text('.ktrd')
    pg.click('button[data-c=tksel][data-a=p_wrist]');pg.click('.ktrd button[data-c=tlearn]');assert E(pg,"S.tk.p_wrist")==1 and E(pg,"tkPts()")==0
    # 지닌 재주가 싸움에 붙는다
    d0=E(pg,"(()=>{const k=G.kind;G.kind='fight';const v=dAtk(SV());G.kind=k;return v})()");E(pg,"S.tk.p_wrist=0");d1=E(pg,"(()=>{const k=G.kind;G.kind='fight';const v=dAtk(SV());G.kind=k;return v})()");assert d0==d1+2;E(pg,"S.tk.p_wrist=1")
    # 레벨 4: 기술, 차례 지키기
    E(pg,"(()=>{S.lv=4;render()})()");assert E(pg,"tkPts()")==2
    assert not E(pg,"tkCan('p_heavy')") and E(pg,"tkCan('hamstring')") or E(pg,"S.sk.includes('hamstring')")
    if not E(pg,"S.sk.includes('hamstring')"):E(pg,"tkLearn('hamstring')");assert 'hamstring' in E(pg,"S.sk")
    # 두꺼운 살갗: 최대 체력 +10
    m0=E(pg,"calcMhp(S.st,S.lv)");E(pg,"tkLearn('p_skin')");assert E(pg,"S.mhp")==m0+10
    # 옛 저장 이주: 가진 기술의 윗단계는 거저, 쓴 점수는 기술 수
    E(pg,"(()=>{S.tkv=0;S.tk={};S.tkF={};S.sk=[OSK[S.og],'pierce','ash'];S.lv=6;S.skp=2;tkMig()})()")
    assert E(pg,"S.tk.p_wrist&&S.tk.p_heavy&&S.sk.includes('hamstring')&&S.tkF.hamstring&&S.tkF.p_wrist") and E(pg,"S.skp")==0
    assert E(pg,"tkSpent()")==(2 if E(pg,"OSK[S.og]")!='ash' else 1),E(pg,"tkSpent()")
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

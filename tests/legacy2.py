"""v138: 1편의 여정 — 비석 · 투리 · 첫 명부 · 할데온 · 동료 질문 · 하그/오틸리에 · 엔딩 한 줄"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
BAD=['undefined','null','NaN','이(가)','을(를)','은(는)','${']
def clean(t):
    for x in BAD:assert x not in t,(x,t[:500])
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=8000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def walk(pg,end_btn):
    for _ in range(40):
        if pg.locator(f'#ov.on button:has-text("{end_btn}")').count():return pg.inner_text('#ov')
        pg.locator('#ov.on button').first.click();pg.wait_for_timeout(50)
    raise Exception('walk')
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.grantBase();Object.assign(K.S,{night:3,mg:1,acad:1,outs:1});['kirien','barg','kasimir','eno'].forEach(c=>K.joinComp(c));K.S.party='kasimir';['kirien','barg','kasimir','eno'].forEach(c=>K.S.aff[c]=35);K.S.inv.relic=1}")
    for _ in range(5):
        if pg.locator('#ov.on').count()==0:break
        pg.locator('#ov.on button').last.click();pg.wait_for_timeout(100)
    for end,pa,name in [('k','fox','아린'),('r','wolf','미라'),('w','crow','도윤'),('','sal','하랑')]:
        E(pg,f"()=>{{const K=window.__k2;K.S.legacy={{name:'{name}',race:'b',og:'',end:'{end}',pa:'{pa}'}};K.S.lgG=0;K.S.asked={{}};K.S.nask={{}};K.S.loc='grave';K.render()}}")
        assert pg.locator('.M button[data-c=lgGrave]').count()==1
        pg.click('.M button[data-c=lgGrave]');t=pg.inner_text('#ov');clean(t);assert name in t
        choose(pg,'이름을 소리 내어 읽는다');choose(pg,'묘지를 나선다')
        assert pg.locator('.M button[data-c=lgGrave]').count()==0 and E(pg,"window.__k2.S.lgG")==1
        # 투리 · 첫 명부 · 할데온
        h=E(pg,"(()=>{const o=[];const sv=window.ev;window.ev=(a,x)=>o.push(x);try{window.__k2.SCENE.n7s()}finally{window.ev=sv}return o[0]})()");clean(h);assert name in h and '세레인 곁에' in h
        h=E(pg,"N7P.square.intro");clean(h);assert name in h
        h=E(pg,"(()=>{const o=[];const sv=window.ev;window.ev=(a,x)=>o.push(x);try{window.__k2.S.e2p=null;window.__k2.SCENE.hcv()}finally{window.ev=sv}return o[0]})()");clean(h);assert '백이십 번의 겨울' in h and name in h,h[:300]
        L=E(pg,"R4EP('shepF')");
        if end:assert any(name in x for x in L),L
        # 동료 질문
        E(pg,"()=>{const K=window.__k2;K.S.loc='base';K.render()}")
        who={'fox':'kirien','wolf':'barg'}.get(pa)
        for c,q in [('kasimir','겨울이 끝나던 해'),('eno','물은 얼마나 오래된')]+([(who,{'kirien':'여우 이야기','barg':'씨족 노래에'}[who])] if who else []):
            E(pg,f"window.__k2.CMD.about('{c}')");pg.wait_for_timeout(80)
            assert pg.locator(f'#ov.on button:has-text("{q}")').count()==1,(c,q,pg.inner_text('#ov')[:300])
            pg.click(f'#ov.on button:has-text("{q}")');t=walk(pg,'이야기를 그만둔다');clean(t);assert name in t or c=='barg',t[:300]
            choose(pg,'이야기를 그만둔다')
        # 하그 · 오틸리에
        if pa=='crow':
            n=E(pg,"NPCT.hag.t.filter(x=>!x[1]||x[1](window.__k2.S)).map(x=>x[0])");assert '까마귀 집안의 지도' in n
            L=E(pg,"NPCT.hag.t.find(x=>x[0]==='까마귀 집안의 지도')[2](window.__k2.S)");clean(' '.join(L));assert any('이거네' in x for x in L)
        if pa=='sal':
            L=E(pg,"NPCT.otil.t.find(x=>x[0]==='불도마뱀 장식')[2](window.__k2.S)");clean(' '.join(L));assert any(name in x for x in L) and any('제자리를' in x for x in L)
        print('ok',end,pa)
    # 1편 기록이 없으면 아무것도 없다
    E(pg,"()=>{const K=window.__k2;K.S.legacy=null;K.S.loc='grave';K.render()}");assert pg.locator('.M button[data-c=lgGrave]').count()==0
    assert '세레인 곁에' not in E(pg,"(()=>{const o=[];const sv=window.ev;window.ev=(a,x)=>o.push(x);try{window.__k2.SCENE.n7s()}finally{window.ev=sv}return o[0]})()")
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

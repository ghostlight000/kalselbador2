"""v141: 읽지 않던 값 잇기 — 오델(odelX · n7o · xtOp) · 고해소 노인(cfs) · 마지막 축일(shFq · shHn)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
BAD=['undefined','null','NaN','이(가)','을(를)','은(는)','${']
def clean(t):
    for x in BAD:assert x not in t,(x,t[:500])
def scene(pg,js):
    return E(pg,f"(()=>{{const o=[];const sv=window.ev;window.ev=(a,x,bs)=>{{o.push(x);window.__bs=bs}};try{{{js}}}finally{{window.ev=sv}}return o.join('\\n')}})()")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.grantBase();K.joinComp('eno');K.S.party='eno'}")
    for _ in range(5):
        if pg.locator('#ov.on').count()==0:break
        pg.locator('#ov.on button').last.click();pg.wait_for_timeout(100)
    # 오델
    E(pg,"()=>{const S=window.__k2.S;S.kq=3;S.odelX=1;S.n7o=1;S.loc='pawn';S.vis.pawn=1;window.__k2.render()}")
    pg.click('.M button[data-c=ntalk][data-a=odel]');t=pg.inner_text('#ov');clean(t)
    assert '자물쇠를 새것으로' in t and '창고 일은' in t and '운반 일지는 받았어?' in t,t
    pg.click('#ov.on button:has-text("운반 일지는 받았어?")')
    for _ in range(10):
        if pg.locator('#ov.on button:has-text("이야기를 그만둔다")').count():break
        pg.locator('#ov.on button').first.click();pg.wait_for_timeout(50)
    assert '영수증' in pg.inner_text('#ov');pg.click('#ov.on button:has-text("이야기를 그만둔다")')
    t=scene(pg,"window.__k2.SCENE.xx_odel()");clean(t);assert '이번엔 정문으로' in t
    E(pg,"()=>{const S=window.__k2.S;S.route='ext';S.xt=3;S.xtOp=1}")
    t=scene(pg,"window.__k2.SCENE.xt3()");clean(t);assert '내가 먼저 지키는' in t and '운반 일지 한 장' in t
    E(pg,"()=>{const S=window.__k2.S;S.route=null;S.xt=0}")
    # 고해소 노인
    for k,btn,want in [('stop','묘지까지 같이 걷는다','덜 무겁군'),('let','병이 어디로 갔는지 말해 준다','돌려줄 사람'),('late','「마렌」이라는 이름을 말해 준다','혀가 먼저')]:
        E(pg,f"()=>{{const S=window.__k2.S;S.cfs='{k}';S.cfsE=0;S.n7=5;S.loc='confess';window.__k2.render()}}")
        assert pg.locator('.M button[data-c=cfsE]').count()==1,k
        pg.click('.M button[data-c=cfsE]');t=pg.inner_text('#ov');clean(t)
        pg.click(f'#ov.on button:has-text("{btn}")');t=pg.inner_text('#ov');clean(t);assert want in t,t
        pg.click('#ov.on button:has-text("자리를 뜬다")')
        assert E(pg,"window.__k2.S.cfsE")==1 and pg.locator('.M button[data-c=cfsE]').count()==0
    E(pg,"()=>{window.__k2.S.n7=4;window.__k2.S.cfsE=0;window.__k2.render()}")
    assert pg.locator('.M button[data-c=cfsE]').count()==0
    t=scene(pg,"window.__k2.SCENE.shk_b1()");clean(t);assert '아내가 죽던 밤' in t
    E(pg,"()=>{window.__k2.S.cfs='stop'}");t=scene(pg,"window.__k2.SCENE.shk_b1()");assert '아내가 죽던 밤' not in t
    # 축일 엔딩
    for shc,f,want in [('keep','shHn','한 박자 쉰다'),('keep','shFq','소리로만 바친다'),('follow','shFq','끝내 꾸짖지 않는다')]:
        E(pg,f"()=>{{const S=window.__k2.S;S.shc='{shc}';S.shHn=0;S.shFq=0;S['{f}']=1}}")
        ep=E(pg,"(()=>{const r=R4EP('shepK');return Array.isArray(r)?r.join(' '):String(r)})()");clean(ep);assert want in ep,(shc,f,ep)
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

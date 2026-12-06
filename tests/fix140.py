"""v140: 밸브가 늦거나 반만 열린 밤(S.twinLate)이 찬 밤 · 이름 모으기/도시 회의 · 엔딩에 남는다 · 1편 출신(og)·생김새(tr)"""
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
    E(pg,"()=>{const K=window.__k2;K.grantBase();K.joinComp('eno')}")
    for case,b_,late in [('h','half',1),('n','none',1),('ok','good',0)]:
        E(pg,f"()=>{{const S=window.__k2.S;S.route='ext';S.xt=3;S.xtc='keep';S.twin={{a:'me',b:'{b_}',c:'eno'}};S.twinLate={late or 0};S.xtK1=0;S.xtO2=0}}")
        t=scene(pg,"window.__k2.SCENE.xt3()");clean(t)
        assert ('셋은 제 이름을 말하지 못한다' in t)==(case=='h'),t
        assert ('하루 늦게 꺼진 골목' in t)==(case=='n'),t
        t=scene(pg,"window.__k2.SCENE.xx_k1()");E(pg,"window.__bs[0][1]()")
        if case=='h':assert E(pg,"window.__k2.S.twinLate")==2
        ep=E(pg,"(()=>{const r=R4EP('extK');return Array.isArray(r)?r.join(' '):String(r)})()");clean(ep)
        assert ('명부에서 다시 찾아 불렸다' in ep)==(case=='h'),ep
    # 도시 회의 쪽
    E(pg,"()=>{const S=window.__k2.S;S.xtc='out';S.twin={a:'me',b:'half',c:'eno'};S.twinLate=1}")
    scene(pg,"window.__k2.SCENE.xx_o2()");E(pg,"window.__bs[0][1]()")
    assert E(pg,"window.__k2.S.twinLate")==2
    ep=E(pg,"(()=>{const r=R4EP('extF');return Array.isArray(r)?r.join(' '):String(r)})()");assert '새 이름을 지어 주었다' in ep,ep
    # 1편 출신 · 생김새
    E(pg,"()=>{const S=window.__k2.S;S.legacy={name:'아린',race:'p',og:'칼라쉬',tr:'남색 서리비늘',end:'k',pa:'fox'};S.lgG=0}")
    t=scene(pg,"window.__k2.SCENE.lgGrave()");clean(t);assert '「칼라쉬」' in t,t
    t=E(pg,"N7P.square.intro");clean(t);assert '난 곳 칸에는 「칼라쉬」' in t
    a=' '.join(E(pg,"LGQ.kasimir.a()"));clean(a);assert '남색 서리비늘이 등불에' in a,a
    E(pg,"()=>{window.__k2.S.legacy.og='';window.__k2.S.legacy.tr=''}")
    t=E(pg,"N7P.square.intro");assert '난 곳' not in t
    a=' '.join(E(pg,"LGQ.kasimir.a()"));assert '등불에 먼저' not in a
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

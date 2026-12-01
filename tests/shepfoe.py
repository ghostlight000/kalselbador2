"""v096: 목자의 길을 따르는 동안 길 위 교단 적이 형제단 순례자로 바뀐다"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
COUNT="""()=>{const K=window.__k2;K.ENC_ON=true;const c={};for(let i=0;i<4000;i++){const a={fr:i%2?'street':'church',to:i%2?'church':'docks'};const f=K.roadFoe(a);if(f)c[f]=(c[f]||0)+1;const p=K.packFor(['warden','mp','hunter','preacher'][i%4]);if(p)p.forEach(x=>c['p_'+x]=(c['p_'+x]||0)+1)}return c}"""
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{Object.assign(window.__k2.S,{night:3,hunt:1,mgh:'open',a3:1,h2:6,route:null})}")
    c=E(pg,COUNT);assert c.get('hunter',0)>0 and c.get('p_hunter',0)+c.get('p_warden',0)>0,c
    E(pg,"()=>{Object.assign(window.__k2.S,{route:'shep',sh:3,shc:null})}")
    c=E(pg,COUNT);cult=[k for k in c if k.replace('p_','') in ('warden','hunter','preacher','squad','purL')];assert not cult and c.get('pilgrim',0)>0,c
    E(pg,"()=>{window.__k2.S.shc='turn'}")
    c=E(pg,COUNT);assert c.get('hunter',0)>0,c
    E(pg,"()=>{Object.assign(window.__k2.S,{route:'ext',shc:null})}")
    c=E(pg,COUNT);assert c.get('hunter',0)>0,c
    assert not errs,errs
    b.close();print('OK')

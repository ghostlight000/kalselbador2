"""v103: 돌아오는 이의 길 「불의 기억」(푸른 회상) · 불을 끄는 길 「꺼진 등 아래의 얼굴」(세피아) · 결말 문장"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def slides(pg):
    pg.wait_for_selector('#pv.on .eo',timeout=5000)
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    # 돌아오는 이의 길
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{night:3,a3:1,c3:4,route:'ret',rt:2,rtM:1,rtT:1,rtL:1,rburn:['song'],end:null,loc:'docks'});K.render()}")
    assert pg.locator('.M button[data-c=fmem]').count()==1
    for i in range(2):
        pg.click('.M button[data-c=fmem]');choose(pg,'불을 들여다본다');pg.wait_for_selector('#pv.on .eo')
        assert 'blue' in pg.get_attribute('#pv','class')
        slides(pg)
        pg.locator('#ov.on .btns button').nth(0 if i==0 else 1).click();pg.wait_for_timeout(100)
        t=pg.inner_text('#ov');assert '불 속의 베렌' in t,t;choose(pg,'불에서 눈을 뗀다')
    s=E(pg,"window.__k2.S");assert s['fmd']==2 and s['rfm']=={'1':1,'2':2},s.get('rfm')
    assert pg.locator('.M button[data-c=fmem]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.rtMi=1;K.S.rburn.push('kirien');K.render()}")
    assert pg.locator('.M button[data-c=fmem]').count()==1
    pg.click('button[data-c=tab][data-a=story]');pg.wait_for_timeout(100);pg.click('button[data-c=tab][data-a=place]')
    # 불을 끄는 길
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{route:'ext',xt:2,xdk:['street','square'],xf:{},loc:'street',end:null});K.render()}")
    assert pg.locator('.M button[data-c=xface]').count()==1
    pg.click('.M button[data-c=xface]');choose(pg,'이야기를 듣는다');pg.wait_for_selector('#pv.on .eo')
    cl=pg.get_attribute('#pv','class');assert 'sepia' in cl and 'blue' not in cl,cl
    slides(pg);assert '할머니도 손님' in pg.inner_text('#ov');choose(pg,'기억해 둘게');assert '사다리 칸' in pg.inner_text('#ov');choose(pg,'자리를 뜬다')
    assert E(pg,"window.__k2.S.xf")=={'street':1}
    assert pg.locator('.M button[data-c=xface]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.xdk.push('docks');K.S.loc='docks';K.render()}")
    assert pg.locator('.M button[data-c=xface]').count()==1
    assert not errs,errs
    b.close();print('OK')

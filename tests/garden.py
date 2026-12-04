"""v124: 뒷마당 텃밭"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    while pg.is_visible('#ov.on'):pg.click('#ov.on button:not([disabled]) >> nth=-1');pg.wait_for_timeout(60)
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=8000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.pit=1;grantBase();S.loc='base';render()})()");clear(pg)
    # 처음: 피트가 겨울 시대 풀씨를 건넨다
    assert pg.locator('button[data-c=garden]').count()==1;pg.click('button[data-c=garden]');assert '흙 속에 있었어요' in pg.inner_text('#ov');assert E(pg,"S.inv.sd_win")==1
    choose(pg,'텃밭을 둘러본다');t=pg.inner_text('#ov');assert '해 드는 칸' in t and '그늘 칸' in t
    # 그늘 칸이 아니면 이끼는 못 심는다
    E(pg,"(()=>{S.inv.sd_moss=1;S.inv.sd_herb=1;S.inv.sd_rad=1})()");clear(pg);pg.click('button[data-c=garden]')
    choose(pg,'해 드는 칸에 심는다');t=pg.inner_text('#ov');assert '서리이끼 포기' not in t and '들풀 씨' in t
    choose(pg,'들풀 씨를 심는다');assert E(pg,"S.gd[0].s")=='sd_herb' and not E(pg,"S.inv.sd_herb")
    choose(pg,'그늘 칸에 심는다');assert '서리이끼 포기' in pg.inner_text('#ov');choose(pg,'서리이끼 포기를 심는다')
    choose(pg,'담장 옆 칸에 심는다');choose(pg,'겨울 시대 풀씨를 심는다');clear(pg)
    # 다 자라면 ✦, 거두면 재료와 기억
    E(pg,"(()=>{S.gd.forEach(x=>{if(x)x.t0-=x.d*1000+10});render()})()");assert '✦' in pg.inner_text('button[data-c=garden]')
    h0=E(pg,"S.inv.herb||0");pg.click('button[data-c=garden]');choose(pg,'해 드는 칸에서 들풀을 거둔다');assert E(pg,"S.inv.herb")==h0+3;clear(pg)
    pg.click('button[data-c=garden]');choose(pg,'담장 옆 칸에서 겨울 풀을 거둔다');assert '내 목소리였다' in pg.inner_text('#ov') and E(pg,"S.inv.wgrass")==1 and E(pg,"S.gdW")==1;clear(pg)
    E(pg,"window.__gdwin=1");pg.click('button[data-c=garden]');choose(pg,'그늘 칸에서 서리이끼를 거둔다');assert "겨울 시대 풀씨" in pg.inner_text("#ov") and E(pg,"S.inv.sd_win")>=1;clear(pg)
    # 장에서 씨를 판다 · 새 요리
    assert E(pg,"MKT.docks.it.sd_rad")==3 and E(pg,"DISH.radsoup.m.join()")=='radish,fish' and E(pg,"DISH.wtea.fp")==2
    assert E(pg,"bcat('radish')")=='mat'
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

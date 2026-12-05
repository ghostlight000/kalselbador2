"""v134: 시작 화면 — 불러올 때마다 한 번, 새 판이면 「길을 떠나다」 → 만들기, 기록이 있으면 「이어서 걷는다」 → 게임"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();ctx=b.new_context(viewport={'width':1200,'height':900});pg=ctx.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(300)
    assert pg.locator('.ttl').count()==1 and 'KALSELVADOR' in pg.inner_text('.ttl h1') and '푸른 재' in pg.inner_text('.ttl')
    assert pg.locator('.ttl button[data-c=ttlgo]').inner_text().strip()=='길을 떠나다'
    pg.click('button[data-c=ttlgo]');pg.wait_for_timeout(200)
    assert pg.locator('.ttl').count()==0 and pg.locator('#cname').count()==1
    pg.fill('#cname','세라');pg.click('button[data-c=start]');pg.wait_for_timeout(300)
    assert pg.locator('#pv.on').count()==1
    pg.goto(url);pg.wait_for_timeout(300)
    assert pg.locator('.ttl').count()==1;t=pg.inner_text('.ttl');assert '이어서 걷는다' in t and '세라 · 레벨 1' in t,t
    assert pg.locator('#pv.on').count()==0
    pg.click('button[data-c=ttlgo]');pg.wait_for_timeout(300)
    assert pg.locator('.ttl').count()==0 and pg.locator('#pv.on').count()==1
    # 테스트 모드는 건너뛴다
    pg.goto(url+'?test');pg.wait_for_timeout(300);assert pg.locator('.ttl').count()==0
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

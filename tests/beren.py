"""v120: 엔딩 「베렌」 뒤 — 동료가 떠나고(바르그만 남음) 옛 베렌의 힘"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
def skipcine(pg):
    pg.wait_for_selector('#pv.on .eo',timeout=8000)
    if pg.locator('#pv [data-pv=skip]').count():pg.click('#pv [data-pv=skip]')
    pg.wait_for_timeout(100);pg.click('#pv [data-pv=close]');pg.wait_for_timeout(150)
def run(pg,bqe,rom):
    pg.goto(url);pg.evaluate('localStorage.clear()');pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,f"(()=>{{S.night=3;S.mort=2;S.pit=1;['kirien','oswin','barg','eno'].forEach(c=>joinComp(c));grantBase();S.lv=9;S.bqe='{bqe}';S.rom='{rom}';S.party='kirien';S.mg=1;S.spl=['spirit']}})()");clear(pg)
    st0=E(pg,"S.st.slice()")
    E(pg,"endShow('retG','<p class=\"m\">불이 몸을 감싼다.</p>')");skipcine(pg);return st0
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    # 바르그가 곁에 남는 경우 · 연인은 키리엔
    st0=run(pg,'new','kirien');t=pg.inner_text('#ov')
    assert '공동 저자 — 베렌' in t and '거꾸로 흘렀다' in t and '바르그만 남았다' in t and '지난 생의 이름' in t and '숟가락' in t and '흔들리지 않는다' in t,t[:600]
    assert '여우 귀를 한 점등꾼' not in t  # 연인은 연인 줄로
    s=E(pg,"({left:S.left,recon:S.recon,party:S.party,st:S.st,beren:S.beren,spl:S.spl.length,nspl:Object.keys(SPL).length,own:Object.keys(TKN).filter(tkOwn).length,nt:Object.keys(TKN).length,mhp:S.mhp,c:calcMhp(S.st,S.lv)})")
    assert s['left'].get('kirien') and s['left'].get('oswin') and s['left'].get('eno') and not s['left'].get('barg'),s['left']
    assert s['recon'].get('kirien') and s['party']=='barg' and s['beren']==1
    assert s['st']==[v+4 for v in st0] and s['spl']==s['nspl'] and s['own']==s['nt'] and s['mhp']==s['c']
    clear(pg);E(pg,"(()=>{S.loc='mtent';render()})()");assert pg.locator('button[data-c=recon]').count()==0
    pg.click('button[data-c=tab][data-a=char]');assert pg.locator('.ktrn.own').count()==20;print('stay ok')
    # 바르그를 북쪽으로 보낸 경우 · 연인 바르그 없음
    run(pg,'free','');t=pg.inner_text('#ov');assert '북쪽에서 소식이' in t and '여우 귀를 한 점등꾼' in t,t[:400]
    assert E(pg,"S.party")==None and E(pg,"S.left.barg")==1;print('north ok')
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

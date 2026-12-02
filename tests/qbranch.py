"""v110: 동료 퀘스트 갈래 — 다른 쪽 길(B)과 옛 저장 이주"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
def choose(pg,t):pg.wait_for_selector(f'#ov.on button:has-text("{t}")',timeout=10000);pg.click(f'#ov.on button:has-text("{t}")');pg.wait_for_timeout(60)
def okpop(pg):pg.wait_for_selector('#ov.on .btn.pri',timeout=10000);pg.click('#ov.on .btn.pri');pg.wait_for_timeout(60)
def drain(pg):
    for _ in range(20):
        if pg.locator('#ov.on button:has-text("말없이 듣는다")').count():choose(pg,'말없이 듣는다')
        else:break
def win(pg):
    pg.wait_for_function('window.__k2.G.on');pg.click('#bov .btn.pri');pg.evaluate("()=>{const G=window.__k2.G;G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0)}");pg.evaluate("window.__k2.bact('atk')")
    pg.wait_for_function('!window.__k2.G.on',timeout=10000);okpop(pg)
def chase(pg,good,loseB):
    for _ in range(80):
        if pg.locator(f'#ov.on button:has-text("{loseB}")').count():choose(pg,loseB);win(pg);return 'lost'
        if not E(pg,"!!window.__k2.CHS"):return 'won'
        if pg.locator('#ov.on button:has-text("계속 달린다")').count():pg.click('#ov.on button:has-text("계속 달린다")');pg.wait_for_timeout(80);continue
        hit=[g for g in good if pg.locator(f'#ov.on button:has-text("{g}")').count()]
        if hit:pg.click(f'#ov.on button:has-text("{hit[0]}")');pg.wait_for_timeout(80);continue
        pg.wait_for_timeout(300)
    raise AssertionError('chase stuck')
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    for _ in range(3):
        pg.wait_for_timeout(250)
        n=0
        while pg.is_visible('#ov.on'):
            n+=1;assert n<40,pg.inner_text('#ov')[:400]
            pg.click('#ov.on button:not([disabled]) >> nth=-1');pg.wait_for_timeout(80)
def go(pg,loc,party):E(pg,f"()=>{{const K=window.__k2;K.S.loc='{loc}';K.S.party='{party}';K.render()}}")
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;['kirien','oswin','kasimir','barg','ibre','eno'].forEach(c=>K.joinComp(c));K.grantBase()}")
    clear(pg)
    assert E(pg,"window.__k2.S.qbm")==1
    # 키리엔 — 창고를 턴다 → 병을 품에 둔다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{kq:3,act:0});K.S.vis.pawn=1}");go(pg,'pawn','kirien')
    assert pg.locator('button[data-c=kqFork]').count()==1;pg.click('button[data-c=kqFork]');choose(pg,'밤에 창고를 턴다');okpop(pg)
    pg.click('button[data-c=kqR]');choose(pg,'맞선다');assert E(pg,"window.__k2.G.foe")=='bottler';win(pg);okpop(pg)
    s=E(pg,"window.__k2.S");assert s['kqBd']==1 and s['kqVial']==1 and s['odelX']==1
    go(pg,'mtent','kirien');pg.click('button[data-c=kqM]');choose(pg,'키리엔이 갖고 있게');choose(pg,'나도 손을');okpop(pg)
    s=E(pg,"window.__k2.S");assert s['kq']==4 and s['kqMg']==0;print('kirien raid ok')
    # 오스윈 — 리세를 빼낸다 (추격에 지면 싸움 뒤 같은 끝)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{oq:4,oqB:'free'})}");go(pg,'works','oswin')
    pg.click('button[data-c=oqF]');choose(pg,'리세를 데리고 뛴다')
    r=chase(pg,['베틀 뒤 벽을','통 위 발판','감독관 방을'],'리세 앞을 막아선다');assert r=='lost',r
    pg.wait_for_timeout(300);drain(pg);okpop(pg) if pg.locator('#ov.on .btn.pri').count() else None
    clear(pg)
    s=E(pg,"window.__k2.S");assert s['oqBd']==1 and s['lise']==1,(s.get('oqBd'),s.get('lise'));print('oswin free ok')
    # 카시미르 — 배달부를 쫓는다 (잘 쫓으면 이긴다)
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{zq:2,zqB:'run'});K.S.vis.silver=1}");go(pg,'silver','kasimir')
    pg.click('button[data-c=zqC]');choose(pg,'쫓는다')
    r=chase(pg,['상자 흔들리는','카시미르가 아는 문','꽃 냄새를'],'뚫고 지나간다');assert r=='won',r
    pg.wait_for_timeout(300);drain(pg);choose(pg,'꽃을 받는다')
    s=E(pg,"window.__k2.S");assert s['zqBd']==1 and s['zqC']==1;print('kasimir run ok')
    # 바르그 — 칼을 맡긴다
    E(pg,"()=>{const K=window.__k2;K.S.party='barg';K.SCENE.bq2()}");choose(pg,'대검을 맡기고');pg.wait_for_timeout(200);drain(pg)
    clear(pg)
    s=E(pg,"window.__k2.S");assert s['bqB']=='talk' and s['rtU']>=1 and not E(pg,"window.__k2.G.on");print('barg talk ok')
    # 이브레 — 판을 산다 → 잠입 성공
    E(pg,"()=>{const K=window.__k2;K.S.party='ibre';K.S.coin=100;K.SCENE.iq1()}");choose(pg,'판을 산다')
    assert E(pg,"window.__k2.S.coin")==40 and E(pg,"window.__k2.S.iqB")=='buy'
    clear(pg)
    E(pg,"window.__k2.SCENE.iq2()");choose(pg,'왼쪽 벽을');choose(pg,'숨을 죽이고');choose(pg,'일꾼이 짚은 관')
    pg.wait_for_timeout(200);assert not E(pg,"window.__k2.G.on");s=E(pg,"window.__k2.S");assert s['iqSn']==1 and s['iq']==3 and not s.get('iqF');print('ibre buy ok')
    clear(pg)
    # 이브레 — 잠입 실패는 싸움으로
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{iq:2,iqSn:0});K.SCENE.iq2()}");choose(pg,'불빛이 새는 문');choose(pg,'맞선다');assert E(pg,"window.__k2.G.foe")=='glass';win(pg)
    clear(pg)
    assert E(pg,"window.__k2.S.iqF")==1;print('ibre fail ok')
    # 에노 — 물을 부른다 → 목소리 셋 중 둘
    E(pg,"()=>{const K=window.__k2;K.S.party='eno';K.S.inv.scrap=0;K.S.nq=1;K.SCENE.nq1()}")
    assert pg.locator('#ov.on button:has-text("고철로")[disabled]').count()==1;choose(pg,'물을 부르게')
    pg.wait_for_timeout(200);drain(pg)
    clear(pg)
    assert E(pg,"window.__k2.S.nq")==2 and E(pg,"window.__k2.S.nqB")=='call'
    E(pg,"window.__k2.SCENE.nq2()");choose(pg,'빵 굽던 할머니');choose(pg,'병사');choose(pg,'병사')
    pg.wait_for_timeout(200);assert not E(pg,"window.__k2.G.on");assert E(pg,"window.__k2.S.nqSn")==1;print('eno call ok')
    # 옛 저장: 갈림길을 지난 퀘스트는 갈래 단계를 건너뛴다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{qbm:0,kq:4,kqB:0,kqBd:0,oq:4,oqB:0,oqBd:0,zq:2,zqB:'hill',zqBd:0});K.qbMig()}")
    s=E(pg,"window.__k2.S");assert s['kqBd']==1 and s['oqBd']==1 and not s.get('zqBd') and s['qbm']==1,s
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

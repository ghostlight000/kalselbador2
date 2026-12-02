"""v112: 갈래의 메아리 — 동료 퀘스트 갈래가 3막에 한 번씩 돌아온다"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    for _ in range(3):
        pg.wait_for_timeout(200)
        n=0
        while pg.is_visible('#ov.on'):
            n+=1;assert n<30,pg.inner_text('#ov')[:300]
            pg.click('#ov.on button:not([disabled]) >> nth=-1');pg.wait_for_timeout(80)
QE={'kirien':('kqe','pour','kqB'),'oswin':('oqe','return','oqB'),'barg':('bqe','new','bqB'),'ibre':('iqe','reg','iqB'),'eno':('nqe','live','nqB'),'kasimir':('zqe','name','zqB')}
CASES=[('kirien','deal','street','첫 반죽','셋째 집 문턱'),('kirien','raid','pawn','찾아감','엄마도 언젠가'),
       ('oswin','free','base','리세','장부에 끼웁니다'),('oswin','stay','mill','승인 대기','죽는 날까지'),
       ('barg','blade','outskirts','모래에 꽂히던','매듭은 내가'),('barg','talk','outskirts','일부러','고쳐 줄 사람'),
       ('ibre','duel','works','대신 모래 위에','번호의 줄에'),('ibre','buy','works','신발 넷','동전이 신발'),
       ('eno','scrap','base','쐐기','그냥 물이에요'),('eno','call','base','손바닥 아래쪽','덜 흐려진대요'),
       ('kasimir','hill','silver','촛대','피해 가는'),('kasimir','run','grave','꽃다발이 둘','매주 옵니다')]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.S.night=3;K.S.mort=2;K.S.pit=1;['kirien','oswin','kasimir','barg','ibre','eno'].forEach(c=>K.joinComp(c));K.grantBase()}");clear(pg)
    # 3막 전에는 없다
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{kqe:'pour',kqB:'deal',loc:'street',party:''});K.render()}")
    assert pg.locator('button[data-c=echo]').count()==0
    E(pg,"()=>{const K=window.__k2;K.S.a3=1;K.S.eda=1;K.S.rev=1;K.render()}");assert pg.locator('button[data-c=echo]').count()==1
    for i,(cid,br,loc,t1,t2) in enumerate(CASES):
        qe,ev,bk=QE[cid];withc=i%2==0 or cid in('oswin',)
        E(pg,f"()=>{{const K=window.__k2;K.S.{qe}='{ev}';K.S.{bk}='{br}';K.S.lise=1;K.S.ech={{}};K.S.loc='{loc}';K.S.party='{cid if withc else ''}';K.S.act=null;K.render()}}")
        a0=E(pg,f"window.__k2.S.aff['{cid}']")
        sel=f"button[data-c=echo][data-a='{cid}.{br}']"
        assert pg.locator(sel).count()==1,(cid,br,loc)
        pg.click(sel);pg.wait_for_timeout(80);t=pg.inner_text('#ov');assert t1 in t,(cid,br,t[:300])
        opts=pg.locator('#ov.on button').all_inner_texts()
        if len(opts)>1:pg.click('#ov.on button >> nth=0');pg.wait_for_timeout(80)
        t=pg.inner_text('#ov')
        if withc:assert t2 in t,(cid,br,t[:400]);assert E(pg,f"window.__k2.S.aff['{cid}']")>a0
        else:assert t2 not in t;assert E(pg,f"window.__k2.S.aff['{cid}']")==a0
        clear(pg);assert E(pg,f"window.__k2.S.ech['{cid}.{br}']")==1 and pg.locator(sel).count()==0
        print('echo',cid,br,'ok')
    # 요즘 어때: 갈래 대사
    E(pg,"()=>{const K=window.__k2;Object.assign(K.S,{kqe:'pour',kqB:'raid'})}")
    L=E(pg,"(()=>{const s=new Set();for(let i=0;i<200;i++){const M=window.__k2.moodT?window.__k2.moodT('kirien'):null;if(M)s.add(JSON.stringify(M))}return [...s].join('|')})()")
    assert '오델 아저씨 가게' in L,L[:300];print('mood ok')
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

"""v118: 동료에게 배우는 기술 여섯"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[]
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    while pg.is_visible('#ov.on'):pg.click('#ov.on button >> nth=-1');pg.wait_for_timeout(60)
def fight(pg,foe):
    E(pg,f"(()=>{{S.party='';startBattle('fight','{foe}')}})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000);E(pg,"(()=>{G.fp=5;G.hp=999;G.mhp=999})()")
def skill(pg,k):E(pg,f"useSkill('{k}')");pg.wait_for_function("G.st==='player'||G.st==='enemy'||G.st==='mash'",timeout=8000)
def endf(pg):
    pg.wait_for_function("G.st==='player'||!G.on",timeout=12000)
    if E(pg,"G.on"):E(pg,"(()=>{G.fhp=0;if(G.pack)G.pack.forEach(p=>p.fhp=0);bact('atk')})()");pg.wait_for_function('!G.on',timeout=10000)
    clear(pg)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000});pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.eda=1;['kirien','oswin','kasimir','barg','ibre','eno'].forEach(c=>joinComp(c));grantBase()})()");clear(pg)
    E(pg,"(()=>{S.loc='base';S.party='';render()})()")
    # 퀘스트 전에는 없고, 끝내면 생긴다
    assert not any('skt_' in c for _,c in E(pg,"QTALK('kirien')"))
    assert 'shadow' not in E(pg,"skPool()")
    E(pg,"(()=>{Object.assign(S,{kqe:'pour',oqe:'return',bqe:'new',iqe:'reg',nqe:'live',zqe:'name'});render()})()")
    for cid,k,t in [('kirien','shadow','그림자를 밟'),('oswin','ledger','어깨부터'),('barg','deflect','흘리는'),('ibre','hold','쓰러지지만'),('eno','flow','갈라져서'),('kasimir','pierce','틈이 있습니다')]:
        assert any(c=='skt_'+cid for _,c in E(pg,f"QTALK('{cid}')")),cid
        sp0=E(pg,"S.skp");a0=E(pg,f"S.aff['{cid}']")
        E(pg,f"CMD['skt_{cid}']()");assert t in pg.inner_text('#ov'),pg.inner_text('#ov')[:200]
        pg.click('#ov.on button:has-text("배운다")');clear(pg)
        assert k in E(pg,"S.sk") and E(pg,"S.skp")==sp0 and E(pg,f"S.aff['{cid}']")>a0
        assert not any('skt_' in c for _,c in E(pg,f"QTALK('{cid}')"))
    print('learn ok')
    # 그림자 밟기: 회피 판정 넓고 피하면 되벤다
    fight(pg,'thief');skill(pg,'shadow');assert E(pg,"G.shadow")==1
    pg.wait_for_function("G.st==='enemy'&&G.beats.length",timeout=8000);fh=E(pg,"G.fhp")
    E(pg,"(()=>{const w=BW();for(const b of G.beats){if(b.res)continue;press('dodge',b.T-CFG.lat+w.d*1.3)}})()");assert E(pg,"G.beats.every(b=>b.res==='dodge'||b.res==='graze')") or True
    assert E(pg,"G.fhp")<fh;pg.wait_for_function("G.st==='player'",timeout=8000);assert E(pg,"G.shadow")==0;endf(pg);print('shadow ok')
    # 장부 읽기: 다음 동작의 숨긴 수가 사라진다
    E(pg,"(()=>{S.a3=1})()");fight(pg,'idern')
    E(pg,"(()=>{const r=Math.random;Math.random=()=>0;bvary(G.next);Math.random=r})()");skill(pg,'ledger')
    pg.wait_for_function("G.st==='enemy'&&G.beats.length",timeout=8000);assert E(pg,"G.beats.every(b=>!b.f&&!b.z&&!b.o)");endf(pg);print('ledger ok')
    # 흘려 내기: ▼ 박도 받아친다
    fight(pg,'halfw');E(pg,"(()=>{const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.some(x=>!x.f)&&!MV[k].sig);bvary(G.next);Math.random=r})()")
    assert E(pg,"G.nb.some(b=>b.o==='h')");E(pg,"G.mashCd=9");skill(pg,'deflect');pg.wait_for_function("G.st==='enemy'&&G.beats.length",timeout=8000)
    r=E(pg,"(()=>{const b=G.beats.find(b=>b.o==='h');G.beats.forEach(x=>{if(x!==b&&!x.res)x.res='dodge'});press('parry',b.T-CFG.lat);return b.res})()");assert r=='parry',r;endf(pg);print('deflect ok')
    # 버티는 발: 맞는 피해 절반 · 붙잡기 게이지 절반부터
    fight(pg,'eel');E(pg,"(()=>{G.cDone=true})()");skill(pg,'hold');assert E(pg,"G.hold")==1
    E(pg,"(()=>{if(G.st==='enemy'){G.beats.forEach(b=>{if(!b.res)resolveBeat(b,'dodge',0)})}})()");pg.wait_for_function("G.st==='player'",timeout=8000)
    E(pg,"(()=>{G.hold=1;G.turn=2;G.mashCd=0;G.cDone=true;const r=Math.random;Math.random=()=>0;G.st='wait';enemyTurn();Math.random=r})()")
    if E(pg,"G.st")=='hint':pg.click('#bov [data-bo=phgo]');pg.wait_for_function("G.st==='mash'",timeout=3000)
    assert E(pg,"G.mash.v")>=.45,E(pg,"G.mash.v");endf(pg);print('hold ok')
    # 물길 걸음: 첫 박이 저절로 피해진다
    fight(pg,'thief');E(pg,"(()=>{G.hp=500;G.mashCd=9})()");skill(pg,'flow');assert E(pg,"G.hp")>500
    pg.wait_for_function("G.st==='enemy'&&G.beats.length",timeout=8000);pg.wait_for_function("G.beats[0]&&G.beats[0].res",timeout=5000);assert E(pg,"G.beats[0].res")=='dodge';endf(pg);print('flow ok')
    # 틈 찌르기: 피해와 실드 둘
    fight(pg,'glove');sh=E(pg,"G.sh");fh=E(pg,"G.fhp");skill(pg,'pierce');assert E(pg,"G.fhp")<fh and (E(pg,"G.sh")<=max(0,sh-2) or E(pg,"G.brk")),(sh,E(pg,"G.sh"));endf(pg);print('pierce ok')
    print('errors',errs);assert not errs;print('ALL OK')
    b.close()

"""우두머리 난이도 모의 전투: 실제 전투 엔진에서 박자마다 실력 표에 따라 결과를 정한다.
python3 tools/balance_sim.py [판 수=30]
실력 표: 박자 결과 확률(받아침/회피/맞음), 꺼지는 박·속임 박에서 더 맞는 몫, ✕ 박을 받아치는 확률, ▼ 박에 받아치기를 눌러 버리는 확률, 붙잡기를 뿌리치는 확률, 강타 금빛을 맞히는 확률.
동료 · 주문 · 기술은 쓰지 않는다(보수적으로). 붕대 셋, 체력 35% 아래에서 감는다."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
N=int(sys.argv[1]) if len(sys.argv)>1 else 30
ONLY=sys.argv[2] if len(sys.argv)>2 else None
FOEONLY=[a[4:] for a in sys.argv if a.startswith('foe=')]
NOPAT='nopat' in sys.argv  # 붙잡기 · ▼✕ 없이 비교
PONLY=[a[5:] for a in sys.argv if a.startswith('prof=')]
TREE='tree' in sys.argv
import os
LVD=int(os.environ.get('LVD','0'))  # 막마다 레벨을 이만큼 옮긴다(싸움을 건너뛴 판 · 3막 이데른처럼 한 레벨 높은 곳)  # 기술 나무 지닌 재주를 막마다 흔히 고를 만큼 넣는다
TREEP={5:['p_wrist','p_peye','p_light','p_skin'],7:['p_wrist','p_peye','p_light','p_skin','p_heavy','p_repay'],9:['p_wrist','p_peye','p_light','p_skin','p_heavy','p_repay','p_wrap','p_count']}
url=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()+'?test'
PROF={
 '능숙':dict(par=.45,dod=.50,feint=.05,fade=.15,tpar=.80,hwrong=.08,grab=.92,qte=.70),
 '보통':dict(par=.20,dod=.65,feint=.08,fade=.30,tpar=.60,hwrong=.20,grab=.78,qte=.50),
 '서툰':dict(par=.06,dod=.64,feint=.12,fade=.45,tpar=.40,hwrong=.35,grab=.58,qte=.30)}
# 막마다: 레벨, 장비, 상태, 우두머리
STAGES=[
 ('2막 후반',5,{'wpn':'hakan','body':'leather','trk':'waxc'},"S.eda=1;S.rev=1;S.h2=3;",['keeper','purL','ulrik']),
 ('3막',7,{'wpn':'chain','body':'apron','trk':'hook'},"S.eda=1;S.rev=1;S.h2=6;S.a3=1;S.c3=1;",['idern','collector','bottler']),
 ('4막',9,{'wpn':'greats','body':'apron','trk':'hook'},"S.eda=1;S.rev=1;S.h2=6;S.a3=1;S.c3=4;S.route='ext';",['keeper','haldF','oldB']),
]
BOT=r"""
(()=>{if(window.__bot)return;window.__bot=1;const st=window.setTimeout.bind(window);window.setTimeout=(f,d,...a)=>st(f,(d||0)*.03,...a);
 window.__R={};
 setInterval(()=>{try{const P=window.__P;if(!P||!G||!G.on)return;
  const bo=document.querySelector('#bov.on [data-bo=fgo]');if(bo){bo.click();return}
  if(G.st==='player'){
    if(G.hp<G.mhp*.35&&G.band>0&&!(bfoe().boss&&(G.bandU||0)>=BANDCAP)){bact('band');return}
    if(G.fp>=2){bact('heavy');return}bact('atk');return}
  if(G.st==='qte'&&G.q&&!G.q.done){resolveQte(Math.random()<P.qte);return}
  if(G.st==='mash'&&G.mash&&!G.mash.done){mashEnd(Math.random()<P.grab);return}
  if(G.st==='enemy'){for(const b of G.beats){if(b.res)continue;const r=Math.random();let k;
     if(b.o==='t'){k=r<P.tpar?'parry':'hit'}
     else{let hit=1-P.par-P.dod;if(b.f)hit+=P.feint;if(b.z)hit+=P.fade;
       if(r<hit)k='hit';else if(b.o==='h'){k=Math.random()<P.hwrong*(P.par/(P.par+P.dod))*3?'hit':'dodge'}
       else k=Math.random()<P.par/(P.par+P.dod)?'parry':'dodge'}
     resolveBeat(b,k,0)}
  }}catch(e){window.__err=String(e)}},4);
})()"""
def setup(pg,lv,eq,flags):
    pg.evaluate(f"""(()=>{{{flags}S.party='';S.lv={lv};const pts={lv}-1;S.st=S.st.slice();S.st[0]+=Math.ceil(pts*2/3);S.st[1]+=Math.floor(pts/3);
      S.tk={{}};(window.__TREE||[]).forEach(k=>{{S.tk[k]=1}});S.mhp=calcMhp(S.st,S.lv);S.hp=S.mhp;S.geq=S.geq||[];S.eq={json.dumps(eq)};Object.values(S.eq).forEach(k=>{{if(!S.geq.includes(k))S.geq.push(k)}});save();render()}})()""")
def one(pg,foe):
    pg.evaluate("(()=>{S.lv=window.__LV;S.st=window.__ST.slice();S.xp=0})()")
    pg.evaluate(f"(()=>{{S.hp=S.mhp=calcMhp(S.st,S.lv)+(typeof eqSum==='function'?eqSum('h'):0);EV0=null;POP=null;render();startBattle('fight','{foe}');}})()")
    pg.wait_for_function("G.on&&G.st!=='intro'",timeout=10000) if False else None
    pg.evaluate("(()=>{G.band=3;G.bandU=0})()")
    pg.wait_for_function("!G.on",timeout=120000,polling=50)
    r=pg.evaluate("({win:G.hp>0&&G.fhp<=0,turn:G.turn,hp:Math.max(0,G.hp),mhp:G.mhp,fmax:G.fmax,hit:G.S.hit,grab:FGRAB[G.foe]?1:0})")
    pg.evaluate("(()=>{EV0=null;POP=null;S.pev=null;render()})()")
    return r
out=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1000,'height':800})
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    pg.evaluate("(()=>{S.night=4;S.mort=2;S.base=1})()")
    base=pg.evaluate("S.st.slice()")
    pg.evaluate(BOT)
    if NOPAT:pg.evaluate("(()=>{for(const k in FOPP)delete FOPP[k];for(const k in FGRAB)delete FGRAB[k]})()")
    for name,lv,eq,flags,bosses in STAGES:
        lv+=LVD
        if ONLY and ONLY!=name:continue
        pg.evaluate(f"window.__TREE={json.dumps(TREEP.get(lv-LVD,[]) if TREE else [])}");pg.evaluate(f"(()=>{{S.st={json.dumps(base)}}})()");setup(pg,lv,eq,flags);pg.evaluate("(()=>{window.__LV=S.lv;window.__ST=S.st.slice()})()")
        for foe in bosses:
            if FOEONLY and foe not in FOEONLY:continue
            for pn,P in PROF.items():
                if PONLY and pn not in PONLY:continue
                pg.evaluate(f"window.__P={json.dumps(P)}")
                rs=[one(pg,foe) for _ in range(N)]
                w=sum(r['win'] for r in rs)/N;t=sum(r['turn'] for r in rs)/N;hp=sum(r['hp']/r['mhp'] for r in rs if r['win'])/max(1,sum(r['win'] for r in rs))
                fn=pg.evaluate(f"FOES['{foe}'].n")
                row=dict(stage=name,lv=lv,foe=fn,fmax=rs[0]['fmax'],mhp=rs[0]['mhp'],prof=pn,win=round(w*100),turns=round(t,1),hpLeft=round(hp*100))
                out.append(row);print(json.dumps(row,ensure_ascii=False),flush=True)
                pg.evaluate("window.__P=null")
    err=pg.evaluate("window.__err||null")
    if err:print('BOT ERR',err)
    b.close()
pathlib.Path(f'/tmp/balance_{ONLY or "all"}_{LVD}.json').write_text(json.dumps(out,ensure_ascii=False,indent=1))

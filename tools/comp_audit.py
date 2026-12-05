"""동료 퀘스트 점검(v123): 동료 하나 · 갈래 하나씩 퀘스트 끝까지 간다.
python3 tools/comp_audit.py ID A|B  (ID: kirien oswin barg ibre eno kasimir)
2막 후반이 끝난 상태에서 시작해, 장소마다 그 퀘스트 단추(kq · oq · bq · iq · nq · zq …)를 찾아 누르고, 저택의 「○○와 이야기하기 ✦」와 대화의 ✦도 따라간다.
싸움은 국면을 거쳐 이기게 한다. 결과는 /tmp/comp_<ID><갈래>.json"""
import sys,json,re,time,pathlib
from playwright.sync_api import sync_playwright
CID=sys.argv[1];VAR=sys.argv[2] if len(sys.argv)>2 else 'A';import os;SOLO=bool(os.environ.get('SOLO'))  # SOLO=1: 그 동료 하나만 영입한 판(v129)
URL=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()+'?test'
PFX={'kirien':'kq','oswin':'oq','barg':'bq','ibre':'iq','eno':'nq','kasimir':'zq'}[CID]
QE={'kirien':'kqe','oswin':'oqe','barg':'bqe','ibre':'iqe','eno':'nqe','kasimir':'zqe'}[CID]
BR={'kirien':('오델과 거래','창고를 턴다'),'oswin':('리세를 데리고','서류부터'),'barg':('칼로 묻는다','대검을 맡기고'),'ibre':('대신 싸운다','판을 산다'),'eno':('고철로','물을 부르게'),'kasimir':('언덕 사람들을','배달부를 쫓는다')}[CID]
BAD=re.compile(r'undefined|NaN|\bnull\b|\[object|\{B:|@N|\$\{|</?p>')
AVOID=('나중에','물러난다','돌아선다','그만둔다','이야기를 그만','다른 이야기','오늘은','듣기만','읽지 않고','문을 닫는다')
E=lambda pg,x:pg.evaluate(x)
LOG={'id':CID,'var':VAR,'steps':[],'stuck':[],'anom':[],'errs':[],'fights':[],'picks':[],'hidden':[]}
SEEN={}
def sclick(loc):
    try:loc.click(timeout=2500);return True
    except Exception:return False
def qstate(pg):return E(pg,f"JSON.stringify({{q:S.{PFX},b:S.{PFX}B||S.{PFX[0]}qB||null,e:S.{QE}||null}})")
def anom(pg,where):
    if not pg.locator(where).count():return
    t=pg.inner_text(where);m=BAD.search(t)
    if m:
        f=t[max(0,m.start()-50):m.start()+50].replace('\n',' ')
        if f not in [a['f'] for a in LOG['anom']]:LOG['anom'].append({'f':f,'q':qstate(pg)})
def pick(title,labels):
    en=[i for i,(l,d) in enumerate(labels) if not d]
    if not en:return None
    want=BR[0 if VAR=='A' else 1]
    for i in en:
        if want in labels[i][0]:return i
    for i in en:
        if '✦' in labels[i][0] and not any(a in labels[i][0] for a in AVOID):return i
    c=[i for i in en if not any(a in labels[i][0] for a in AVOID)] or en
    return min(c,key=lambda i:SEEN.get(title+'|'+labels[i][0],0))
def overlay(pg):
    anom(pg,'#ov')
    title=pg.inner_text('#ov.on h2') if pg.locator('#ov.on h2').count() else (pg.inner_text('#ov.on')[:20] if pg.locator('#ov.on').count() else '')
    bs=pg.locator('#ov.on button');labels=[(bs.nth(i).inner_text().split('\n')[0].strip(),bs.nth(i).is_disabled()) for i in range(bs.count())]
    i=pick(title,labels)
    if i is None:LOG['stuck'].append({'why':'창에 누를 단추 없음','t':title,'q':qstate(pg)});return
    k=title+'|'+labels[i][0];SEEN[k]=SEEN.get(k,0)+1
    if len(labels)>1:LOG['picks'].append(k)
    if SEEN[k]==40:LOG['stuck'].append({'why':'같은 선택 40번','k':k,'q':qstate(pg)})
    sclick(bs.nth(i));pg.wait_for_timeout(70)
def fight(pg):
    info=E(pg,"({foe:G.foe,n:(FOES[G.foe]||{}).n,boss:!!(FOES[G.foe]||{}).boss})");info['q']=qstate(pg);LOG['fights'].append(info)
    E(pg,"(()=>{G.hp=Math.max(G.hp,900)})()")
    for _ in range(400):
        if not E(pg,"G.on"):return
        if E(pg,"G.st")=='player':
            E(pg,"(()=>{G.hp=Math.max(G.hp,900);const B=(FOES[G.foe]||{}).boss;if(B&&G.ph===1){G.fhp=Math.floor(G.fmax/2)}else{G.fhp=1;if(G.pack)G.pack.forEach(p=>{if(p.fhp>0)p.fhp=1})}if(G.shmax)G.sh=0})()");E(pg,"bact('atk')")
        if E(pg,"G.st")=='mash':E(pg,"mashEnd(true)")
        if pg.locator('#bov.on .btn.pri').count():sclick(pg.locator('#bov.on .btn.pri').first)
        pg.wait_for_timeout(120)
    LOG['stuck'].append({'why':'싸움이 끝나지 않음','q':qstate(pg)})
def clear_pv(pg):
    for _ in range(60):
        if not pg.locator('#pv.on').count():return
        E(pg,"""(()=>{const q=s=>[...document.querySelectorAll('#pv '+s)].find(b=>b.offsetParent!==null);const b=q('[data-pv=skip]')||q('[data-pv=close]')||q('.eo')||q('[data-pv=next]');if(b)b.click()})()""");pg.wait_for_timeout(100)
def settle(pg):
    for _ in range(300):
        if pg.locator('#pv.on').count():anom(pg,'#pv');clear_pv(pg);continue
        if E(pg,"!!(G&&G.on)"):fight(pg);continue
        if E(pg,"!!CHS")and not pg.locator('#ov.on').count():pg.wait_for_timeout(200);continue
        if pg.locator('#ov.on').count():overlay(pg);continue
        if E(pg,"!!S.act"):pg.wait_for_timeout(80);continue
        if E(pg,"!!S.pend"):pg.wait_for_timeout(250);continue
        return
def start(pg):
    pg.goto(URL);pg.evaluate('localStorage.clear()');pg.goto(URL);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"""(()=>{Object.assign(S,{acad:1,night:5,mort:2,pit:1,eda:1,a2:6,vrev:1,rev:1,revd:1,h2:6,a3:1,mg:1,mgw:'spirit',bk:'stay',lv:8,coin:300});
      """+("['"+CID+"']" if SOLO else "['kirien','oswin','barg','ibre','eno','kasimir']")+""".forEach(c=>joinComp(c));grantBase();S.inv.scrap=10;S.inv.band=5;S.party='"""+CID+"""';
      Object.keys(PL).forEach(k=>{S.vis=S.vis||{};S.vis[k]=1});render()})()""")
    settle(pg)
def locs(pg):return E(pg,"Object.keys(PL).sort((a,b)=>((PL[a].hide&&PL[a].hide(S))?1:0)-((PL[b].hide&&PL[b].hide(S))?1:0))")
def hunt(pg):
    """퀘스트 단추를 찾는다: 장소마다 → 저택 이야기하기 ✦ → 대화 ✦"""
    for L in ['base']+[l for l in locs(pg) if l!='base']:
        E(pg,f"(()=>{{S.loc='{L}';S.party='{CID}';render()}})()")
        sel=f".M button[data-c^={PFX}]:not([disabled]) >> visible=true"
        if pg.locator(sel).count():
            c=pg.locator(sel).first.get_attribute('data-c')
            if E(pg,f"!!(PL['{L}'].hide&&PL['{L}'].hide(S))"):LOG['hidden'].append({'loc':L,'c':c,'q':qstate(pg)})
            sclick(pg.locator(sel).first);return f'{L}:{c}'
    E(pg,f"(()=>{{S.loc='base';S.party='{CID}';render()}})()")
    q=E(pg,f"QTALK('{CID}').map(x=>x[1])")
    if q:E(pg,f"CMD['{q[0]}']()");return 'qtalk:'+q[0]
    E(pg,f"CMD.talk('{CID}')");pg.wait_for_timeout(100)
    if pg.locator('#ov.on button:has-text("✦")').count():sclick(pg.locator('#ov.on button:has-text("✦")').first);return 'talk✦'
    settle(pg);return None
def main():
    t0=time.time()
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000})
        pg.on('pageerror',lambda e:LOG['errs'].append({'e':str(e)[:200]}))
        start(pg);last=None;miss=0
        for it in range(600):
            if time.time()-t0>1500:LOG['stuck'].append({'why':'시간 초과','q':qstate(pg)});break
            settle(pg)
            if E(pg,f"!!S.{QE}"):break
            st=qstate(pg)
            if st!=last:LOG['steps'].append(st);last=st;miss=0
            h=hunt(pg)
            if h:LOG['steps'].append('→ '+h);settle(pg);continue
            miss+=1
            if miss==1:E(pg,"(()=>{S.night++;S.ech=S.ech||{};render()})()");continue
            if miss==2:E(pg,"(()=>{(S.comps||[]).forEach(c=>{S.aff[c]=Math.max(S.aff[c]||0,70)});render()})()");LOG['steps'].append('(호감 70으로 올림)');continue
            LOG['stuck'].append({'why':'퀘스트 단추를 찾지 못함','q':st});break
        LOG['end']=E(pg,f"({{e:S.{QE}||null,b:S.{PFX}B||null,bd:S.{PFX}Bd||null,q:S.{PFX}}})");LOG['time']=round(time.time()-t0)
        b.close()
    pathlib.Path(f'/tmp/comp_{CID}{VAR}{"_solo" if SOLO else ""}.json').write_text(json.dumps(LOG,ensure_ascii=False,indent=1))
    print(CID,VAR,json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in LOG.items() if k not in('id','var')},ensure_ascii=False))
main()

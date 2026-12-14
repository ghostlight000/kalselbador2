"""갈래 점검 드라이버: 새 게임에서 할 일 상자(goalNow)를 따라 엔딩까지 간다.
python3 run.py ROUTE [--trust]  · ROUTE: shep | ret | ext
기록: 막힌 곳, 숨은 장소, 이상한 글자, 페이지 오류, 싸움 수치, 고른 선택지."""
import os,sys, json, re, time, pathlib
from playwright.sync_api import sync_playwright
ROUTE=sys.argv[1] if len(sys.argv)>1 else 'ext'
VARIANT=sys.argv[2] if len(sys.argv)>2 else ''
url=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()+'?test'
E=lambda pg,x:pg.evaluate(x)
SEEN={}
LOG={'route':ROUTE,'variant':VARIANT,'stuck':[],'hidden':[],'anom':[],'errs':[],'fights':[],'picks':[],'goals':[],'forced':[]}
BAD=re.compile(r'undefined|NaN|\bnull\b|\[object|\{B:|@N|\$\{|<p|</|&lt;|＜')
AVOID=('오늘은 물러난다','나중에 온다','나중에 다시','돌아선다','듣기만','읽지 않고','물러난다','그만둔다','이야기를 그만','이야기를 마친다','다른 이야기를','문을 닫는다')
ROUTEPICK={'shep':'할데온','ret':'맨발','ext':'하수구'}
def sclick(loc):
    try:loc.click(timeout=2500);return True
    except Exception:return False
def note(k,v):
    LOG[k].append(v)
def anomalies(pg,where):
    t=pg.inner_text(where) if pg.locator(where).count() else ''
    m=BAD.search(t)
    if m:
        i=m.start();frag=t[max(0,i-60):i+60].replace('\n',' ')
        key=frag[:80]
        if key not in [a['frag'][:80] for a in LOG['anom']]:note('anom',{'where':where,'frag':frag,'goal':cur_goal(pg)})
def cur_goal(pg):
    try:return E(pg,"(()=>{const g=goalNow();return g?g.t+' | '+(g.d||''):'(없음)'})()")
    except Exception:return '?'
def pick(pg,title,text,labels):
    """선택 규칙. 기본: 피할 말이 아닌 첫 단추. 갈래 고르기와 몇몇 고비는 따로."""
    en=[i for i,(l,d) in enumerate(labels) if not d]
    if not en:return None
    L=[labels[i][0] for i in en]
    # 세 통의 부름: 갈래
    if any('목자의 길' in l for l in L) or any('돌아오는 이' in l for l in L) or any('불을 끄는' in l for l in L):
        want={'shep':'목자','ret':'돌아오는','ext':'끄는'}[ROUTE]
        for i in en:
            if want in labels[i][0]:return i
    # 갈래 안의 두 번째 갈림: VARIANT가 'b'면 뒤쪽 결말
    if VARIANT=='b' and ROUTE=='ret':
        for i in en:
            if '덜어 내지 않는다' in labels[i][0] or '긋지 않는다' in labels[i][0] or '충분하다' in labels[i][0]:return i
    if VARIANT=='b':
        for key in ('등을 돌린다','등을 돌리','선다','불지기','이름을 먹지 않는'):
            for i in en:
                if key in labels[i][0]:return i
    if VARIANT=='k':
        for key in ('기억은 내가 되찾아','몸은 안 줘'):
            for i in en:
                if key in labels[i][0]:return i
    # 목자의 길을 열려면 할데온을 믿는 대답이 필요하다
    if ROUTE=='shep' or VARIANT=='k':
        for key in ('차를 낸다','고맙','믿','받는다','둔다','함께 데운다','기다린'):
            for i in en:
                if key in labels[i][0] and not any(a in labels[i][0] for a in AVOID):return i
    if title=='피아노':
        m=re.search(r'지금까지 — ([^\n]*)',text);done=len(m.group(1).split('·')) if m else 0
        for i in en:
            if labels[i][0]==['미','솔','도','라'][min(done,3)]:return i
        for i in en:
            if '처음부터' in labels[i][0]:return i
    if title=='금고':
        for want in ('3시','45분'):
            for i in en:
                if labels[i][0]==want:return i
    cand=[i for i in en if not any(a in labels[i][0] for a in AVOID)] or en
    return min(cand,key=lambda i:SEEN.get(title+'|'+labels[i][0],0))
def clear_pv(pg):
    for _ in range(60):
        if not pg.locator('#pv.on').count():return
        r=E(pg,"""(()=>{const q=s=>[...document.querySelectorAll('#pv '+s)].find(b=>b.offsetParent!==null);const b=q('[data-pv=skip]')||q('[data-pv=close]')||q('.eo')||q('[data-pv=next]');if(b){b.click();return b.getAttribute('data-pv')||b.className}return null})()""")
        pg.wait_for_timeout(80 if r else 200)
    note('stuck',{'goal':cur_goal(pg),'why':'검은 화면이 닫히지 않음','html':pg.inner_html('#pv')[:300]})
def fight(pg):
    info=E(pg,"(()=>({foe:G.foe,n:(FOES[G.foe]||{}).n,fmax:G.fmax,sh:G.shmax||0,boss:!!(FOES[G.foe]||{}).boss,pack:G.pack?G.pack.length:1,kind:G.kind,lv:S.lv,hp:S.hp,mhp:mhpN?mhpN():0}))()") if False else E(pg,"(()=>({foe:G.foe,n:(FOES[G.foe]||{}).n,fmax:G.fmax,sh:G.shmax||0,boss:!!(FOES[G.foe]||{}).boss,pack:G.pack?G.pack.length:1,kind:G.kind,lv:S.lv}))()")
    info['goal']=cur_goal(pg);note('fights',info)
    for _ in range(50):
        if pg.locator('#bov .btn.pri').count() and pg.locator('#bov .btn.pri').first.is_visible():
            pg.click('#bov .btn.pri');pg.wait_for_timeout(60)
        st=E(pg,"G.st")
        if st=='player':break
        if not E(pg,"G.on"):return
        pg.wait_for_timeout(150)
    E(pg,"(()=>{G.hp=Math.max(G.hp,900)})()")
    for _ in range(400):
        if not E(pg,"G.on"):
            pg.wait_for_timeout(150);info['after']=pg.inner_text('#ov.on')[:60].replace('\n',' ') if pg.locator('#ov.on').count() else '-';info['bstory']=E(pg,"S.bstory||''");return
        if E(pg,"G.st")=='player':
            E(pg,"""(()=>{G.hp=Math.max(G.hp,900);const B=(FOES[G.foe]||{}).boss;
              if(B&&G.ph===1){G.fhp=Math.floor(G.fmax/2)}else{G.fhp=1;if(G.pack)G.pack.forEach(p=>{if(p.fhp>0)p.fhp=1})}
              if(G.shmax){G.sh=0}})()""");E(pg,"bact('atk')")
        if pg.locator('#bov .btn.pri').count() and pg.locator('#bov .btn.pri').first.is_visible():sclick(pg.locator('#bov .btn.pri').first)
        pg.wait_for_timeout(120)
    note('stuck',{'goal':cur_goal(pg),'why':'싸움이 끝나지 않음','foe':info})
def overlay(pg):
    anomalies(pg,'#ov')
    if E(pg,"typeof TAON!=='undefined'&&TAON&&S.mz&&!(S.mz.key&&S.mz.up)"):
        E(pg,"(()=>{S.mz.key=1;S.mz.up=1;S.mz.in=1})()");note('forced',{'goal':cur_goal(pg),'what':'오르빌 저택 퍼즐(피아노 · 금고)을 풀린 것으로 둠'})
    title=pg.inner_text('#ov.on h2') if pg.locator('#ov.on h2').count() else ''
    btns=pg.locator('#ov.on button')
    n=btns.count();labels=[]
    for i in range(n):
        b=btns.nth(i)
        labels.append((b.inner_text().split('\n')[0].strip(),b.is_disabled()))
    text=pg.inner_text('#ov.on')
    i=pick(pg,title,text,labels)
    if i is None:note('stuck',{'goal':cur_goal(pg),'why':'창에 누를 단추가 없음','title':title});return False
    if len(labels)>1 and not labels[i][0] in ('계속','고개를 끄덕인다'):note('picks',f'{title} → {labels[i][0]}')
    kk=title+'|'+labels[i][0];SEEN[kk]=SEEN.get(kk,0)+1
    if SEEN[kk]==60:note('stuck',{'goal':cur_goal(pg),'why':'같은 선택을 60번 반복','pick':kk,'dbg':E(pg,"({TAON:typeof TAON!=='undefined'&&TAON,ev:!!EV0,ta:!!(EV0&&EV0.ta),h:EV0&&EV0.h,pend:S.pend||null,pit:S.pit||0,bstory:S.bstory||null,save:JSON.stringify(S)})")})
    sclick(btns.nth(i));pg.wait_for_timeout(70);return True
def waitact(pg):
    for _ in range(200):
        if not E(pg,"!!S.act"):return
        if pg.locator('#ov.on').count() or pg.locator('#pv.on').count():return
        pg.wait_for_timeout(60)
    note('stuck',{'goal':cur_goal(pg),'why':'진행 중인 일이 끝나지 않음','act':E(pg,"JSON.stringify(S.act)")})
def travel(pg,at):
    vis=E(pg,f"(()=>{{const p=PL['{at}'];if(!p)return 'nope';if(p.hide&&p.hide(S))return 'hidden';if(p.u&&!p.u(S))return 'locked';return 'ok'}})()")
    if vis!='ok':
        note('hidden',{'goal':cur_goal(pg),'at':at,'why':vis});E(pg,f"(()=>{{S.loc='{at}';render()}})()");return
    E(pg,f"CMD.go('{at}')");pg.wait_for_timeout(60);waitact(pg)
def start(pg):
    pg.goto(url);pg.wait_for_timeout(250)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]')
    pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
def dump():
    pathlib.Path(f'/tmp/route_audit_{ROUTE}{VARIANT}.json').write_text(json.dumps(LOG,ensure_ascii=False,indent=1))
def main():
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport={'width':1200,'height':1000})
        pg.on('pageerror',lambda e:note('errs',{'e':str(e)[:300],'goal':cur_goal(pg)}))
        start(pg)
        last=None;same=0;t0=time.time();miss=0
        for it in range(40000):
            if it%300==0:dump()
            if it%40==0:print('HB',it,round(time.time()-t0),E(pg,"JSON.stringify({pend:S.pend||null,act:!!S.act,loc:S.loc,ov:!!EV0,pop:!!POP,g:G&&G.on,cs:!!CHS,ta:TAON})"),flush=True)
            if time.time()-t0>3000:note('stuck',{'goal':cur_goal(pg),'why':'시간 초과'});break
            if pg.locator('#pv.on').count():
                anomalies(pg,'#pv');clear_pv(pg);continue
            if E(pg,"!!(G&&G.on)"):fight(pg);continue
            if pg.locator('#ov.on').count():overlay(pg);continue
            if E(pg,"!!S.act"):waitact(pg);continue
            if E(pg,"!!S.pend"):
                pg.wait_for_timeout(250);pend_n=globals().get('pend_n',0)+1;globals()['pend_n']=pend_n
                if pend_n<8:continue
            globals()['pend_n']=0
            if E(pg,"!!(S.ending||S.end)"):break
            g=E(pg,"(()=>{const g=goalNow();return g?{t:g.t,d:g.d||'',at:g.at,k:g.k||[]}:null})()")
            if not g:break
            key=g['t']+'|'+g['d']
            if key!=last:
                note('goals',key);print('GOAL',len(LOG['goals']),key[:50],flush=True);last=key;same=0;miss=0
                gc=E(pg,"typeof goalCheck==='function'?goalCheck():null")
                if gc:note('stuck',{'goalcheck':gc});print('GOALCHECK',gc,flush=True)
                if os.environ.get('SNAPDIR'):pathlib.Path(os.environ['SNAPDIR'],f"{len(LOG['goals']):03d}.json").write_text(E(pg,"JSON.stringify(S)"))
            else:same+=1
            if g['at'] and E(pg,"S.loc")!=g['at']:travel(pg,g['at']);continue
            anomalies(pg,'.M')
            ks=g['k']
            sel=(','.join(f'button[data-c={k}]:not([disabled])' for k in ks)+' >> visible=true') if ks else None
            if sel and pg.locator(sel).count():
                sclick(pg.locator(sel).first);pg.wait_for_timeout(70);continue
            # 막힘: 동료를 바꿔 본다, 쉬어 본다
            miss+=1
            dis=[(pg.locator(f'button[data-c={k}]').first.inner_text().replace('\n',' / ')) for k in ks if pg.locator(f'button[data-c={k}]').count()]
            if miss==1:
                comps=E(pg,"S.comps.filter(c=>!(S.left||{})[c])")
                for c in comps:
                    E(pg,f"(()=>{{S.party='{c}';render()}})()")
                    if sel and pg.locator(sel).count():note('forced',{'goal':key,'what':f'동료를 {c}(으)로 바꿈'});break
                continue
            if miss==2:
                E(pg,"(()=>{if(CMD.rest)CMD.rest()})()");pg.wait_for_timeout(100);continue
            if miss==3:
                E(pg,"(()=>{S.night=(S.night||0)+1;render()})()");continue
            note('stuck',{'goal':key,'why':'할 일 단추가 없거나 잠김','at':g['at'],'k':ks,'shown':dis,'loc':E(pg,"S.loc"),'party':E(pg,"S.party"),'acts':pg.locator('.acts button').all_inner_texts()[:14]})
            break
        LOG['end']=E(pg,"(()=>({ending:S.ending||S.end||null,route:S.route||null,goal:(goalNow()||{}).t||null,lv:S.lv,night:S.night,comps:S.comps,party:S.party,hald:S.hald,aff:S.aff,rburn:S.rburn||[]}))()")
        LOG['time']=round(time.time()-t0)
        b.close()
    out=pathlib.Path(f'/tmp/route_audit_{ROUTE}{VARIANT}.json');out.write_text(json.dumps(LOG,ensure_ascii=False,indent=1))
    print(json.dumps({k:(len(v) if isinstance(v,list) else v) for k,v in LOG.items()},ensure_ascii=False))
main()

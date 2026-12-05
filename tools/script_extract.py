"""대본 문서용: 게임 데이터에서 v127~v133 장면(옛 불 이야기 · 새 일곱 쌍 · 등대불 · 세 통의 부름 앞 · 앞선 생의 흔적 · 하그의 화로 · 같은 밤에 두 곳 · 싸움 말고 다른 길)을 문서 형식 마크다운으로 뽑는다. 결과: /tmp/script_extract.json"""
import pathlib, json, re, html
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
url=(ROOT/'index.html').as_uri()+'?test'
SRC=open(ROOT/'index.html').read()
CN={'kirien':'키리엔','oswin':'오스윈','barg':'바르그','ibre':'이브레','kasimir':'카시미르','eno':'에노'}
OUT={}
def it(t):return f'*{t}*'
def seqmd(lines,who):
    o=[]
    for l in lines:
        if l.startswith('*'):o.append(it(l[1:]))
        elif l.startswith('>'):o.append(f'**(내가 묻는다)** “{l[1:]}”')
        elif l.startswith('^'):a,b=l[1:].split('|',1);o.append(f'{a} — “{b}”')
        else:o.append(f'{who} — “{l}”')
    return o
def duomd(lines):
    o=[]
    for l in lines:
        if l.startswith('*'):o.append(it(l[1:]))
        elif ' — ' in l:a,b=l.split(' — ',1);o.append(f'{a} — “{b}”')
        else:o.append(l)
    return o
def h2md(h):
    o=[]
    for m in re.finditer(r'<p([^>]*)>(.*?)</p>',h,re.S):
        cls,t=m.group(1),m.group(2)
        t=re.sub(r'<b[^>]*>(.*?)</b>',r'**\1**',t);t=re.sub(r'<small>(.*?)</small>',r' (\1)',t);t=re.sub(r'<[^>]+>','',t);t=html.unescape(t).strip()
        if not t:continue
        o.append(it(t) if 'class="m"' in cls and not re.match(r'^\S+ — “',t) else t)
    return o
def variants(pg,code,states,base):
    """code: JS expr returning array of lines. states: [(label,{k:v})]. returns list of (label or None, line)"""
    res=[]
    for lab,st in [(None,base)]+states:
        res.append((lab,pg.evaluate(f"(()=>{{const K=window.__k2;Object.assign(K.S,{json.dumps(st)});return {code}}})()")))
    b=res[0][1];out=[]
    for i,l in enumerate(b):
        alts=[(lab,v[i]) for lab,v in res[1:] if len(v)==len(b) and v[i]!=l]
        if alts:
            seen={}
            for lab,v in alts:seen.setdefault(v,[]).append(lab)
            out.append(('〔그 밖〕',l))
            for v,labs in seen.items():out.append(('〔'+' · '.join(labs)+'〕',v))
        else:out.append((None,l))
    return out
QV={'kirien':('kqe',[('「등불을 든 사람」을 끝냈으면',{'kqe':'x'})],{'kqe':0}),
 'oswin':('oqe',[('장부를 돌려줌',{'oqe':'return'}),('장부를 뿌림',{'oqe':'scatter'}),('장부를 태움',{'oqe':'burn'})],{'oqe':0}),
 'barg':('bqe',[('새 맹세',{'bqe':'new'}),('끈을 그대로 둠',{'bqe':'bound'})],{'bqe':'free'}),
 'ibre':('iqe',[('명부',{'iqe':'reg'}),('결투장 장부',{'iqe':'ledger'})],{'iqe':0}),
 'kasimir':('zqe',[('진짜 이름(안셀)',{'zqe':'name'}),('카시미르로 산다',{'zqe':'keep'}),('붉은 물을 끊고 늙는다',{'zqe':'age'})],{'zqe':0}),
 'eno':('nqe',[('나에게 돌려보냄',{'nqe':'return'}),('함께 삶',{'nqe':'live'}),('제일 작은 하나',{'nqe':'one'})],{'nqe':0})}
def varmd(vs,who,fmt):
    o=[]
    for lab,l in vs:
        md=fmt([l],who)[0]
        o.append((f'{lab} '+md) if lab else md)
    return o
errs=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    pg.evaluate("()=>{const K=window.__k2;K.S.name='베렌';Object.assign(K.S,{night:3,base:1,mg:1,acad:1,outs:1,fac:1,kq:2,a3:1});['kirien','oswin','barg','ibre','kasimir','eno'].forEach(c=>K.joinComp(c));K.S.party=null}")
    # ev 가로채기
    pg.evaluate("()=>{window.__cap=[];const o=window.ev;window.ev=(h,x,b,f)=>{window.__cap.push({h,x:String(x),b:(b||[]).map(y=>y&&y[0])});};window.__evo=o}")
    # ===== 옛 불 이야기
    md=['### 옛 불 이야기 — 동료 여섯','*옛 불 뒤 저택의 「○○와 이야기하기」에 ✦ 「옛 불 이야기」. 〔…〕은 그 동료의 퀘스트 결말에 따라 바뀌는 줄이다.*']
    for c in CN:
        h=pg.evaluate(f"FIR.{c}.h");k,sts,base=QV[c]
        vs=variants(pg,f"FIR.{c}.p()",sts,base)
        md.append(f'**【{CN[c]} — {h}】**');md+=varmd(vs,CN[c],seqmd)
        for lab,n,R in pg.evaluate(f"FIR.{c}.o"):
            md.append(f'**▸ {lab}** (호감 +{n})');md+=seqmd(R,CN[c])
    OUT['fir']=md
    # ===== 새 일곱 쌍
    md=['### 저택의 동료들 — 새 일곱 쌍','*거실에서 말소리가 들린다 ✦. 말다툼은 편든 쪽 +3 · 다른 쪽 −1, 말리면 둘 다 +1.*']
    for d in pg.evaluate("DUO.filter(d=>['kirKas','kirEno','oswBarg','oswIbre','oswEno','bargKas','bargEno'].includes(d.id)).map(d=>({id:d.id,k:d.k,a:d.a,b:d.b,h:d.h,p:d.p,A:d.A,Bs:d.Bs,M:d.M}))"):
        md.append(f"**【{CN[d['a']]} · {CN[d['b']]} — {d['h']}】**"+(' (말다툼)' if d['k']=='argue' else ''))
        md+=duomd(d['p'])
        for key,lab in [('A',f"{CN[d['a']]} 편"),('Bs',f"{CN[d['b']]} 편"),('M','말린다')]:
            if d.get(key):md.append(f"**▸ {d[key][0]}** ({lab})");md+=duomd(d[key][1])
    OUT['duo']=md
    # ===== 호감 9단계
    md=['### 호감 9단계 — 등대불','*3막부터, 호감 등대불(9단계)이면 한 번.*']
    for c in CN:
        h=pg.evaluate(f"AEV9.{c}.h");k,sts,base=QV[c]
        vs=variants(pg,f"AEV9.{c}.p()",sts,base)
        md.append(f'**【{CN[c]} — {h}】**');md+=varmd(vs,CN[c],seqmd)
        for lab,n,R in pg.evaluate(f"AEV9.{c}.c"):
            md.append(f'**▸ {lab}** (호감 +{n})');md+=seqmd(R,CN[c])
    OUT['aev9']=md
    # ===== 세 통의 부름 앞
    md=['### 세 통의 부름 앞 — 동료들의 한마디 · 연인','*거실에 모인 동료들이 편지 셋을 돌려 읽는다. 하나씩 말을 보탠다.*']
    for c,t in pg.evaluate("C3C").items():md.append(f'{CN[c]} — “{t}”')
    md.append('**〔마음을 나눈 사람〕** *○○이 편지를 다 읽고도 내 손을 놓지 않는다. 다른 사람들이 듣지 못하게 목소리를 낮춘다.*')
    for c,t in pg.evaluate("C3R").items():md.append(f'{CN[c]} — “{t}”')
    md.append('*옛 불 뒤 두 번째 「둘만의 시간」을 아직 보지 않았으면 세 통의 부름 맨 위에 「먼저 ○○에게 간다」가 생겨 그 장면으로 바로 간다.*')
    OUT['c3']=md
    # ===== 앞선 생의 흔적
    md=['### 앞선 생의 흔적 — 출신 여덟','*옛 불 뒤 출신마다 한 곳에 ✦. 세피아 회상. 회상 뒤에는 모든 출신에 같은 줄 「편지를 쓰던 밤 나는 이 생에서 이름이 새어 나온 자리 하나를 지웠다. 그 자리가 돌아왔다.」가 붙는다. 고른 쪽은 엔딩 「그 뒤로」에 한 줄로 남는다.*']
    for og in range(8):
        O=pg.evaluate(f"(()=>{{const K=window.__k2;K.S.og={og};const O=OGT[{og}];return {{n:ORIGIN[{og}][0],f:ORIGIN[{og}][4],l:PL[O.l].n,fl:O.f?PL[O.f].n:null,b:O.b,pre:O.pre,t:O.t,S:O.S(),q:O.q(),a:O.a,o:O.o,ep:O.ep}}}})()")
        md.append(f"**【{O['n']} — {O['t']}】**")
        md.append(it(f"장소: {O['l']}"+(f" (안 보이면 {O['fl']})" if O['fl'] else '')+f" · 단추 「{O['b']}」"))
        md.append(it(O['pre']));md.append(it(f"편지를 읽던 날 잊은 것 하나가 혀끝까지 올라온다. {O['f']}"))
        md.append(it('— 회상 —'))
        for L in O['S']:md+=[it(x) for x in L]
        md.append(it(O['q']))
        md.append(f"**▸ 고르기:** {O['a'][0]} · {O['a'][1]}")
        for i in range(2):
            md.append(f"**〔{O['a'][i]}〕**");md.append(it(O['o'][i]));md.append(it('그 뒤로 — '+O['ep'][i]))
    md.append('**〔실험체 · 이름이 베렌이 아닐 때〕** *그 밤 이름은 고른 게 아니었다. 이름을 맡은 것이 이 생에게 ○○라는 이름을 지어 주었다.*')
    md.append('**동료 한 줄 (출신과 상관없이)**')
    i=SRC.find("ogtE:k=>");seg=SRC[i:i+1500];pl=re.search(r"pline\(\{(.*?)\}\)",seg).group(1)
    for k,v in re.findall(r"(\w+):'([^']*)'",pl):md.append(f"{CN[k]} — “{v}”")
    OUT['ogt']=md
    # ===== 하그의 화로 · 할데온의 손
    md=['### 남은 실마리 — 할데온의 손 · 하그의 화로']
    i=SRC.find("(S.gvU?'");seg=SRC[i:SRC.find(":'')",i)]
    md.append('**〔불 꺼진 회랑 · 일곱째 문 앞에서 병을 마셨으면〕**');md+=h2md(seg)
    pg.evaluate("()=>{const K=window.__k2;K.S.party=null;K.S.spl=['nightsong'];window.__cap=[];K.SCENE.hagF()}")
    c=pg.evaluate("window.__cap[0]")
    md.append('**【하그의 화로】**');md.append(it('장소: 변두리 (곁가지 「물에 잠긴 예배당」에서 재를 하그에게 가져갔으면)'))
    hh=c['x'];hh=re.sub(r"<p class=\"m\">.{0,4}둘째 소절은.*?</p>","",hh)
    lines=h2md(c['x'])
    for l in lines:
        md.append(('**〔밤새의 노래를 가졌으면〕** '+l) if '둘째 소절은 네가' in l else l)
    i=SRC.find("hagF:()=>");seg=SRC[i:SRC.find("hagFE:",i)]
    pl=re.search(r"pline\(\{(.*?)\}\)",seg).group(1)
    for k,v in re.findall(r"(\w+):'([^']*)'",pl):md.append(f"*(함께 걷는 동료)* {CN[k]} — “{v}”")
    for lab,inner in re.findall(r"\['([^']+)',\(\)=>SCENE\.hagFE\(\d,(.*?)\)\]",seg):
        md.append(f'**▸ {lab}**')
        # 나머지는 간단 처리
        parts=re.split(r"\(ns\?",inner)
        md+=h2md(parts[0])
        if len(parts)>1:
            a,b2=parts[1].split("':'",1);md.append('**〔밤새의 노래를 가졌으면〕** '+h2md(a.strip("'"))[0]);md.append('**〔아니면〕** '+h2md(b2)[0])
    md.append('**〔하그가 밤새의 노래를 줄 때 · 예배당의 한 줄을 찾았으면〕** 하그 — “예배당에서 찾은 한 줄은 나한테만 소리가 나. 이건 너한테만 나는군. 다들 제 몫이 따로 있나 봐.”')
    OUT['hag']=md
    # ===== 같은 밤에 두 곳
    md=['### 같은 밤에 두 곳','*4막 2부를 셋 연 뒤 저택에 ✦. 내가 한 곳에 가고 다른 곳에 동료 하나를 보낸다. 맞는 동료이고 호감 난롯불 이상이면 잘 풀리고 아니면 반만 풀린다. @는 보낸 동료 이름.*']
    RN={'shep':'목자의 길','ret':'돌아오는 이의 길','ext':'불을 끄는 길'}
    for r,D in pg.evaluate("TWIN").items():
        md.append(f"**【{RN[r]} — {D['h']}】**");md+=h2md(D['i'])
        for x in 'ab':
            X=D[x];md.append(f"**{X['n']}** — {X['d']} *(맞는 동료: {' · '.join(CN[c] for c in X['fit'])})*")
            md.append('〔내가 간다〕 '+it(X['me']));md.append('〔보낸 동료 · 잘 풀림〕 '+it(X['good']));md.append('〔보낸 동료 · 반만〕 '+it(X['half']));md.append('〔아무도 못 감〕 '+it(X['none']))
    OUT['twin']=md
    print('errors',errs)
    b.close()
# ===== 싸움 말고 다른 길 (소스에서)
PLACE={'a2osw':'공급 검사실','a2coin':'공급 검사실','a2big':'장로의 천막','a2song':'장로의 천막','a2shd':'정화자 숙소','a2eno':'정화자 숙소','furnIb':'대연소로 줄 앞','furnSc':'대연소로 줄 앞','furnCoin':'대연소로 줄 앞','n7posw':'깨진 돔 · 이름판','n7pshd':'깨진 돔 · 이름판','n7pib':'첫 불씨 돌','n7pkn':'첫 불씨 돌','n7peno':'물길 아래 감실','n7phas':'물길 아래 감실','n7dmg':'운반 일지','n7dkid':'운반 일지','n7weno':'막힌 물길','n7wscr':'막힌 물길','e23kas':'비어 있는 관','e23hald':'비어 있는 관'}
md=['### 싸움 말고 다른 길','*우두머리가 아닌 메인 싸움 열 곳. 열리지 않은 길은 흐린 단추 아래 까닭이 보인다. 고르면 싸움 없이 다음 장면 앞에 이 문단이 붙는다(경험 15).*']
last=None
for m in re.finditer(r"pathAlt\('(\w+)',",SRC):
    k=m.group(1);seg=SRC[m.end():m.end()+2500]
    lm=re.match(r"[`']((?:[^`'\\]|\\.)*)[`']",seg);lab=re.sub(r"\$\{px\((\d+)\)\}",r"\1",lm.group(1)) if lm else '?'
    pm=re.search(r"pathPre\([`']((?:[^`'\\]|\\.)*)[`']",seg)
    why=re.search(r",[`']((?:[^`'\\]|\\.)*)[`'],n=>",seg)
    if PLACE.get(k)!=last:md.append(f"**【{PLACE.get(k,k)}】**");last=PLACE.get(k)
    lab=re.sub(r"\$\{[^}]*\}","○",lab)
    md.append(f"**▸ {lab}**"+(f" *(조건: {re.sub(r'\$\{px\((\d+)\)\}',r'\1',why.group(1))})*" if why else ''))
    if pm:
        t=re.sub(r"\$\{px\((\d+)\)\}",r"\1",pm.group(1));t=re.sub(r"\$\{[^}]*\}","○",t)
        md+=[it(x) if not re.match(r'^\S+ — “',x) else x for x in [t]]
OUT['path']=md
pathlib.Path('/tmp/script_extract.json').write_text(json.dumps(OUT,ensure_ascii=False,indent=1))
for k,v in OUT.items():print(k,len(v))

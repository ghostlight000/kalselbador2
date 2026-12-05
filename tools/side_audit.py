"""곁가지 막힘 점검(v129): 자동 진행 중에 찍어 둔 상태(SNAPDIR, route_audit.py가 할 일이 바뀔 때마다 남긴다)마다
곁가지 사건(SX) · 뒷이야기(SXPOST) · 갈래의 메아리(ECHO) · 4막 곁가지(R4X)가 가리키는 장소가 지도에 보이는지 본다.
사건이 시작될 수 있거나(hook.when) 진행 중인데 그 장소가 숨어 있으면 적는다. 그 장소가 처음 보이는 상태 번호도 함께.

python3 tools/side_audit.py /tmp/snap_ext [/tmp/snap_ret ...]
결과: /tmp/side_audit.json, 요약은 화면에."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright
URL=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()+'?test'
JS=r"""(snap)=>{S=JSON.parse(snap);try{migrate()}catch(e){}
const reg=k=>{const p=PL[k];if(!p)return false;if(p.hide&&p.hide(S))return false;if(p.u&&!p.u(S))return false;if(p.sub&&!reg(p.sub))return false;return true};
const why=k=>{const p=PL[k];if(!p)return '없는 장소';return [p.hide&&p.hide(S)?'hide '+String(p.hide).slice(3,120):'',p.u&&!p.u(S)?'u '+String(p.u).slice(3,80):'',p.sub&&!reg(p.sub)?'구역 '+p.sub:''].filter(Boolean).join(' · ')};
const out=[],seen={};
Object.entries(SX).forEach(([id,D])=>{const q=sxQ(id),act=q&&!q.e,h=D.hook||{},start=!q&&(!h.when||h.when(S));
  if(!act&&!start)return;
  const hk=h.arr||h.x;if(start&&hk){seen['hook:'+id]=reg(hk);if(!reg(hk))out.push({k:'SX 시작',id,t:D.t,at:hk,why:why(hk)})}
  D.steps.forEach((st,i)=>{if(act&&i<q.i)return;[st.at,st.col&&st.col.at,st.col&&st.col.alt].filter(Boolean).forEach(pl=>{const ok=reg(pl);seen[`step:${id}:${i}:${pl}`]=ok;if(!ok)out.push({k:act?'SX 진행 중':'SX 앞으로',id,t:D.t,i,n:st.n,at:pl,why:why(pl)})})})});
Object.entries(SXPOST).forEach(([id,P])=>{const q=sxQ(id);if(q&&q.e&&P.at&&!reg(P.at))out.push({k:'뒷이야기',id,at:P.at,why:why(P.at)})});
if(typeof echoDue==='function')echoDue().forEach(id=>{const E=ECHO[id];if(E.at&&!reg(E.at))out.push({k:'메아리',id,at:E.at,why:why(E.at)})});
if(typeof R4X!=='undefined')Object.entries(R4X).forEach(([id,X])=>{if(S.route===X.r&&X.go(S)&&!((S.r4||{})[id])&&!reg(X.at))out.push({k:'4막 곁가지',id,t:X.t,at:X.at,why:why(X.at)})});
return {out,seen,stage:{a2:S.a2||0,h2:S.h2||0,a3:!!S.a3,route:S.route||null,comps:S.comps}}}"""
dirs=sys.argv[1:] or ['/tmp/snap_ext']
res=[]
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.goto(URL);pg.wait_for_timeout(300)
    for d in dirs:
        for f in sorted(pathlib.Path(d).glob('*.json')):
            r=pg.evaluate(JS,f.read_text());r['snap']=f'{pathlib.Path(d).name}/{f.stem}';res.append(r)
    b.close()
# 묶기: 같은 (종류, id, 단계, 장소)는 처음 · 마지막으로 숨은 상태와 처음 보인 상태만
agg={}
for r in res:
    for o in r['out']:
        key=(o['k'],o['id'],o.get('i'),o['at']);a=agg.setdefault(key,{**o,'first':r['snap'],'last':r['snap'],'cnt':0});a['last']=r['snap'];a['cnt']+=1
for key,a in agg.items():
    sk=('hook:'+a['id']) if a['k']=='SX 시작' else f"step:{a['id']}:{a.get('i')}:{a['at']}"
    a['shown_at']=next((r['snap'] for r in res if r['seen'].get(sk) and r['snap']>a['first']),None)
pathlib.Path('/tmp/side_audit.json').write_text(json.dumps(list(agg.values()),ensure_ascii=False,indent=1))
print(f'상태 {len(res)}개 · 걸린 것 {len(agg)}개')
for a in sorted(agg.values(),key=lambda x:(x['shown_at'] is not None,x['k'],x['id'])):
    print(f"{'■ 끝까지 숨음' if a['shown_at'] is None else '□ 나중에 보임 '+a['shown_at']:<26} {a['k']:<8} {a['id']:<10} {a.get('t','')} {('#'+str(a['i'])+' '+a.get('n','')) if a.get('i') is not None else ''} → {a['at']} ({a['why']}) · {a['first']}~{a['last']} ×{a['cnt']}")

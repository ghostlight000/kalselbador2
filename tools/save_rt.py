"""저장 왕복 점검: route_audit 스냅샷(SNAPDIR)마다 저장 문자열을 load()와 같은 길(scrub+migrate)로 되읽어 달라진 키를 찾는다.
사용: python3 tools/save_rt.py /tmp/snap_shep /tmp/snap_ret ..."""
import sys,json,pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
IGN={'sv'}
def diff(a,b,p,out):
    if type(a)!=type(b):out.append((p,a,b));return
    if isinstance(a,dict):
        for k in set(a)|set(b):
            if p=='' and k in IGN:continue
            if k not in b:out.append((p+'/'+k,a[k],'<사라짐>'))
            elif k not in a:out.append((p+'/'+k,'<없음>',b[k]))
            else:diff(a[k],b[k],p+'/'+k,out)
    elif isinstance(a,list):
        if len(a)!=len(b):out.append((p,a,b));return
        for i,(x,y) in enumerate(zip(a,b)):diff(x,y,f'{p}[{i}]',out)
    elif a!=b:out.append((p,a,b))
found={}
with sync_playwright() as pw:
    br=pw.chromium.launch();pg=br.new_page();pg.goto(url);pg.wait_for_timeout(300)
    for d in sys.argv[1:]:
        for f in sorted(pathlib.Path(d).glob('*.json')):
            j=f.read_text()
            r=pg.evaluate("j=>{const S0=S;try{S=scrub(JSON.parse(j));migrate();return JSON.stringify(S)}finally{S=S0}}",j)
            out=[];diff(json.loads(j),json.loads(r),'',out)
            for p,a,b in out:
                key=p.split('[')[0]
                if key not in found:found[key]=(str(f),repr(a)[:120],repr(b)[:120])
    br.close()
for k,v in sorted(found.items()):print(k,'|',*v)
print('diffs',len(found))

"""한 저장 키(S.키)를 서로 다른 모양(수 · 객체 · 배열)으로 쓰는 곳 찾기. v144 공방 부탁과 잊은 사람이 S.rq를 같이 쓰던 것 같은 겹침."""
import re,sys,collections
s=open(sys.argv[1] if len(sys.argv)>1 else 'index.html').read()
T=collections.defaultdict(lambda:collections.defaultdict(list))
P={'obj':[r'\bS\.{k}=S\.{k}\|\|\{{',r'\(S\.{k}\|\|\{{\}}\)',r'\bS\.{k}\[',r'\bS\.{k}=\{{',r'\bs\.{k}\['],
   'arr':[r'\bS\.{k}=S\.{k}\|\|\[',r'\(S\.{k}\|\|\[\]\)',r'\bS\.{k}=\[',r'\bS\.{k}\.(push|includes|indexOf|filter|length)\b'],
   'num':[r'\(S\.{k}\|\|0\)',r'\bS\.{k}\s*(>=|<=|>|<)\s*\d',r'\bS\.{k}\+\+',r'\bS\.{k}=\d',r'\bS\.{k}===\d',r'\(s\.{k}\|\|0\)',r'\bs\.{k}\s*(>=|<=)\s*\d'],
   'str':[r"\bS\.{k}===?'[^']+'",r"\bS\.{k}='[^']*'"]}
keys=set(re.findall(r'\b[Ss]\.([A-Za-z_]\w*)',s))
for k in keys:
    for t,ps in P.items():
        for p in ps:
            for m in re.finditer(p.format(k=re.escape(k)),s):T[k][t].append(m.start())
bad=[]
for k,d in T.items():
    ts=set(d)
    if len(ts&{'obj','arr','num'})>=2 or (('str' in ts) and (ts&{'obj','arr'})):bad.append((k,{t:len(v) for t,v in d.items()}))
for k,d in sorted(bad):
    print(k,d)
    for t,v in T[k].items():
        i=v[0];print('   ',t,'::',s[max(0,i-50):i+70].replace('\n',' '))
print('겹침 후보',len(bad))

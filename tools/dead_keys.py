"""써 두기만 하고 읽지 않는 저장 값(S.키) 찾기. 쓰기: S.k= / S.k|| =, s.k=, Object.assign(S,{k:..}). 읽기: 그 밖의 S.k · s.k · 'k' 문자열."""
import re,sys,pathlib,collections
src=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'index.html').read_text()
W=collections.Counter();R=collections.Counter()
for m in re.finditer(r'\b[Ss]\.([A-Za-z_$][\w$]*)(\s*(?:\|\||\?\?|&&)?=(?!=|>))?',src):
    (W if m.group(2) else R)[m.group(1)]+=1
for m in re.finditer(r'Object\.assign\(S,\{([^{}]*)\}',src):
    for k in re.findall(r'([A-Za-z_$][\w$]*)\s*:',m.group(1)):W[k]+=1
# 다른 곳에서 이름으로 읽히는지(문자열 키·구조 분해 등)
out=[]
for k in sorted(W):
    if R[k]:continue
    q=len(re.findall(r"['\"`]"+re.escape(k)+r"['\"`]",src))
    br=len(re.findall(r'\{[^{}]*\b'+re.escape(k)+r'\b[^{}]*\}\s*=\s*S\b',src))
    out.append((k,W[k],q,br))
for k,w,q,br in out:print(f'{k:14} 쓰기 {w:3}  문자열 {q:3}  구조분해 {br}')
print('후보',len(out))

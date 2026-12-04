"""v122: 화면 깨짐 검사 — 주요 화면 열일곱 × 넓은 화면(어둠·밝음) · 휴대폰.
가로 넘침, 창 안 선택지가 비정상적으로 좁은 것, 단추 글자가 밖으로 넘치는 것, 한 글자씩 꺾이는 좁은 칸을 잡는다."""
import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/'tools'))
from screens import SCREENS,VIEWS
from playwright.sync_api import sync_playwright
LINT=r"""(()=>{const out=[],vw=innerWidth,vis=e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&getComputedStyle(e).visibility!=='hidden'};
 if(document.documentElement.scrollWidth>vw+2)out.push('가로 넘침 '+document.documentElement.scrollWidth+'>'+vw);
 const ov=document.querySelector('#ov.on .ev, #ov.on .card, #ov.on > div');
 if(ov&&vis(ov)){const W=ov.getBoundingClientRect().width;
   [...document.querySelectorAll('#ov.on button')].filter(vis).forEach(b=>{const w=b.getBoundingClientRect().width,t=b.innerText.trim();
     if(t.length>6&&w<Math.min(W*.42,180))out.push('좁은 선택지 '+Math.round(w)+'px/'+Math.round(W)+' 「'+t.slice(0,14)+'」')})}
 [...document.querySelectorAll('button, .btn')].filter(vis).forEach(b=>{const t=b.innerText.trim();if(!t)return;
   {const R=document.createRange();R.selectNodeContents(b);const tr=R.getBoundingClientRect(),br=b.getBoundingClientRect();if(tr.width&&(tr.right>br.right+2||tr.left<br.left-2))out.push('단추 글자 넘침 「'+t.slice(0,14)+'」')}
   const r=b.getBoundingClientRect(),lh=parseFloat(getComputedStyle(b).fontSize)||14,lines=r.height/(lh*1.25);
   if(t.length>=4&&!t.includes('\n')&&r.width<lh*2.6&&lines>3)out.push('한 글자씩 꺾임 「'+t.slice(0,10)+'」 '+Math.round(r.width)+'px')});
 return out})()"""
fails=[];errs=[]
with sync_playwright() as p:
    b=p.chromium.launch()
    for vn,w,h,cs in VIEWS:
        ctx=b.new_context(viewport={'width':w,'height':h},color_scheme=cs);pg=ctx.new_page()
        pg.on('pageerror',lambda e,vn=vn:errs.append(vn+' '+str(e)[:160]))
        for name,fn in SCREENS:
            try:fn(pg)
            except Exception as e:fails.append(f'{vn} {name}: 준비 실패 {str(e)[:120]}');continue
            r=pg.evaluate(LINT)
            for x in r:fails.append(f'{vn} {name}: {x}')
        ctx.close()
    b.close()
for f in fails:print('FAIL',f)
print('errors',errs)
assert not fails and not errs
print('ALL OK')

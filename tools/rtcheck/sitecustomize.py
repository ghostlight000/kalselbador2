# 저장 왕복 점검: 모든 테스트의 save()마다 저장 문자열을 load()와 같은 길로 되읽어 잃거나 바뀐 값을 /tmp/rtbad.txt에 남긴다
import os
if os.environ.get('RTCHECK'):
    try:
        from playwright.sync_api._generated import Browser,BrowserContext
        JS=r"""
window.addEventListener('load',()=>{try{const orig=window.save;if(typeof orig!=='function')return;
 const diff=(a,b,p,o)=>{if(a===b)return;if(typeof a!==typeof b||Array.isArray(a)!==Array.isArray(b)||a===null||b===null){o.push(p+' '+JSON.stringify(a).slice(0,40)+'→'+JSON.stringify(b).slice(0,40));return}
  if(typeof a==='object'){for(const k of Object.keys(a)){if(!(k in b))o.push(p+'/'+k+' (사라짐)');else diff(a[k],b[k],p+'/'+k,o)}return}o.push(p+' '+JSON.stringify(a).slice(0,40)+'→'+JSON.stringify(b).slice(0,40))};
 window.save=function(){const r=orig.apply(this,arguments);try{if(!S)return r;const j=JSON.stringify(S);const S0=S;let back;try{S=scrub(JSON.parse(j));migrate();back=JSON.parse(JSON.stringify(S))}finally{S=S0}
   const o=[];const a=JSON.parse(j);delete a.sv;diff(a,back,'',o);if(o.length)console.log('RTBAD '+o.slice(0,6).join(' | '))}catch(e){console.log('RTBAD err '+e)}return r}}catch(e){}});
"""
        def hook(pg):
            pg.add_init_script(JS)
            pg.on('console',lambda m:m.text.startswith('RTBAD') and open('/tmp/rtbad.txt','a').write(os.environ.get('RTNAME','?')+' '+m.text+'\n'))
            return pg
        _bn=Browser.new_page
        def new_page(self,*a,**k):return hook(_bn(self,*a,**k))
        Browser.new_page=new_page
        _cn=BrowserContext.new_page
        def cnew_page(self,*a,**k):return hook(_cn(self,*a,**k))
        BrowserContext.new_page=cnew_page
    except Exception as e:print('rtpatch',e)

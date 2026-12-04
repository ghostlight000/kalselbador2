"""주요 화면을 차례로 띄우는 공용 목록(v122). tests/layout.py(깨짐 검사)와 tools/snap.py(이전 판과 그림 비교)가 함께 쓴다.
각 화면: (이름, 준비 함수). 준비 함수는 새 게임에서 시작한 페이지를 그 화면으로 만든다."""
import pathlib
URL=(pathlib.Path(__file__).resolve().parent.parent/'index.html').as_uri()+'?test'
E=lambda pg,x:pg.evaluate(x)
def clear(pg):
    n=0
    while pg.is_visible('#ov.on') and n<30:
        pg.click('#ov.on button:not([disabled]) >> nth=-1');pg.wait_for_timeout(60);n+=1
def fresh(pg):
    pg.goto(URL);pg.evaluate('localStorage.clear()');pg.goto(URL);pg.wait_for_timeout(200)
    pg.evaluate("Math.random=(()=>{let x=12345;return()=>{x=(x*16807)%2147483647;return x/2147483647}})()")  # 그림 비교가 흔들리지 않게
def newgame(pg):
    fresh(pg)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.pit=1;S.eda=1;['kirien','oswin','barg'].forEach(c=>joinComp(c));grantBase();S.party='kirien';S.lv=6;S.inv.band=3;S.inv.herb=2;S.inv.fish=2;S.sk.push('hamstring');S.tk={p_wrist:1};render()})()");clear(pg)
def to(pg,loc):E(pg,f"(()=>{{S.loc='{loc}';render()}})()")
def tab(pg,a):pg.click(f'button[data-c=tab][data-a={a}]');pg.wait_for_timeout(80)
def s_title(pg):fresh(pg)
def s_place(pg):newgame(pg);to(pg,'docks')
def s_base(pg):newgame(pg);to(pg,'base')
def s_talk(pg):newgame(pg);to(pg,'docks');E(pg,"CMD.talk('kirien')");pg.wait_for_selector('#ov.on')
def s_talkq(pg):s_talk(pg);pg.click('#ov.on button >> nth=0');pg.wait_for_timeout(100)
def s_rooms(pg):newgame(pg);to(pg,'base');pg.click('button[data-c=rooms]');pg.wait_for_selector('#ov.on')
def s_choice(pg):newgame(pg);E(pg,"ev('갈림길','<p class=\"m\">두 길이 있다. 왼쪽은 운하를 따라 내려가고 오른쪽은 언덕으로 오른다.</p><p>키리엔 — “어느 쪽이든 따라갈게.”</p>',[['왼쪽 운하 길로 간다',null],['오른쪽 언덕길로 오른다',null],['잠시 생각한다<small>아무 일도 일어나지 않는다</small>',null,{dis:1}]])")
def s_pop(pg):newgame(pg);E(pg,"pop('물리쳤다',{i:{herb:2},g:5,n:['싸움이 끝났다. 길 위에 떨어진 것을 줍는다.']})")
def s_char(pg):newgame(pg);tab(pg,'char');pg.click('button[data-c=tksel][data-a=p_heavy]')
def s_quest(pg):newgame(pg);tab(pg,'quest')
def s_story(pg):newgame(pg);tab(pg,'story')
def s_fight(pg):
    newgame(pg);E(pg,"(()=>{S.party='';startBattle('fight','glove')})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
def s_fightE(pg):
    s_fight(pg);E(pg,"(()=>{const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.some(x=>!x.f)&&!MV[k].sig);bvary(G.next);Math.random=r;G.cDone=true;G.mashCd=9;G.hp=999;G.st='wait';enemyTurn()})()")
    pg.wait_for_timeout(500)
def s_mash(pg):
    newgame(pg);E(pg,"(()=>{S.party='';startBattle('fight','eel')})()");pg.click('#bov .btn.pri');pg.wait_for_function("G.st==='player'",timeout=15000)
    E(pg,"(()=>{G.turn=2;G.mashCd=0;G.cDone=true;G.hp=999;const r=Math.random;Math.random=()=>0;G.st='wait';G.next=bfoe().pool[0];G.nb=null;enemyTurn();Math.random=r})()");pg.wait_for_timeout(600)
def s_hint(pg):
    s_fight(pg);E(pg,"(()=>{window.__phint=1;S.ph={};const r=Math.random;Math.random=()=>0;G.next=bfoe().pool.find(k=>MV[k].b.some(x=>!x.f)&&!MV[k].sig);bvary(G.next);Math.random=r;G.cDone=true;G.mashCd=9;G.st='wait';enemyTurn()})()");pg.wait_for_timeout(200)
def s_cine(pg):newgame(pg);E(pg,"cine([{h:'엔딩',L:['불이 몸을 감싼다.','오래 비워 둔 집에 돌아온 것처럼 익숙하다.']},{h:'',L:['끝'],c:'fin'}],()=>{},'닫는다')");pg.wait_for_timeout(500)
def s_ta(pg):
    fresh(pg);pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"(()=>{S.night=3;S.mort=2;S.loc='base';render()})()");clear(pg);E(pg,"(()=>{S.act=null;CMD.manorIn()})()");pg.wait_for_timeout(400)
SCREENS=[('title',s_title),('place',s_place),('base',s_base),('talk',s_talk),('talkq',s_talkq),('rooms',s_rooms),('choice',s_choice),('pop',s_pop),('char',s_char),('quest',s_quest),('story',s_story),('fight',s_fight),('fightE',s_fightE),('mash',s_mash),('hint',s_hint),('cine',s_cine),('ta',s_ta)]
VIEWS=[('wide-dark',1200,900,'dark'),('wide-light',1200,900,'light'),('phone-dark',390,800,'dark')]

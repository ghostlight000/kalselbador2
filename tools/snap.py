"""화면 그림 비교(v122): 주요 화면을 찍어 tests/snap/의 기준 그림과 견준다.
python3 tools/snap.py          → 달라진 화면을 알리고 /tmp/snapdiff/에 기준 · 지금 · 차이 그림을 나란히 남긴다
python3 tools/snap.py --update → 지금 그림을 새 기준으로 삼는다
그림은 절반 크기 흑백으로 줄여 저장한다(저장소를 무겁게 하지 않게). 움직이는 화면(전투 고리 · 검은 화면)은 차이가 조금 나도 넘긴다."""
import sys,io,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from screens import SCREENS,VIEWS
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
BASE=pathlib.Path(__file__).resolve().parent.parent/'tests'/'snap';BASE.mkdir(exist_ok=True)
OUT=pathlib.Path('/tmp/snapdiff');OUT.mkdir(exist_ok=True)
UPD='--update' in sys.argv
LOOSE={'fightE','mash','cine','hint','ta'}
def shrink(png):
    im=Image.open(io.BytesIO(png)).convert('L');return im.resize((im.width//2,im.height//2))
changed=[];new=0
with sync_playwright() as p:
    b=p.chromium.launch()
    for vn,w,h,cs in VIEWS:
        ctx=b.new_context(viewport={'width':w,'height':h},color_scheme=cs,reduced_motion='reduce');pg=ctx.new_page()
        for name,fn in SCREENS:
            fn(pg);pg.wait_for_timeout(250);im=shrink(pg.screenshot())
            f=BASE/f'{vn}_{name}.png'
            if UPD or not f.exists():im.save(f,optimize=True);new+=1;continue
            old=Image.open(f).convert('L')
            if old.size!=im.size:changed.append((vn,name,'크기 다름'));continue
            d=ImageChops.difference(old,im);m=ImageStat.Stat(d).mean[0];px=sum(1 for v in (d.get_flattened_data() if hasattr(d,"get_flattened_data") else d.getdata()) if v>40)/(im.width*im.height)
            lim=.06 if name in LOOSE else .012
            if px>lim:
                changed.append((vn,name,f'{px*100:.1f}% 달라짐'))
                W=im.width;c=Image.new('L',(W*3,im.height));c.paste(old,(0,0));c.paste(im,(W,0));c.paste(d.point(lambda v:255 if v>40 else 0),(W*2,0));c.save(OUT/f'{vn}_{name}.png')
        ctx.close()
    b.close()
if UPD or new:print(f'기준 그림 {new}장 저장')
for c in changed:print('달라짐',*c)
print('달라진 화면',len(changed),'· 차이 그림은',OUT if changed else '없음')

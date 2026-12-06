"""v137: 한글 키가 저장을 불러올 때 지워지던 문제(오틸리에 ✦가 계속 뜸) · 모으기 단계에서 이미 가진 재료로 넘어감(서리이끼)"""
import pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent;url=(ROOT/'index.html').as_uri()+'?test'
errs=[];E=lambda pg,x:pg.evaluate(x)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page();pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto(url);pg.wait_for_timeout(200)
    pg.click('button[data-c=start]');pg.click('#pv [data-pv=skip]');pg.click('#pv .eo');pg.click('#pv [data-pv=close]');pg.click('#ov.on button:has-text("막대를 쥔 노인을 따라간다")');pg.click('#ov.on button:has-text("막대 앞에 선다")');pg.wait_for_function('window.__k2.G.on');pg.evaluate("window.__k2.endBattle('tut')");pg.click('#ov.on .btn.pri')
    E(pg,"()=>{const K=window.__k2;K.grantBase();K.S.smA=1;K.S.smM=1;K.S.fix.shop=1;K.S.crN=9;K.S.nask={'otil:하칸골에서는 무슨 일을 했어?':1,'otil:팔뚝의 흉은 어쩌다 생겼어?':1,'otil:스승은 어떤 사람이었어?':1,'<x>':1};K.save()}")
    assert E(pg,"smChNext()")==False
    pg.reload();pg.wait_for_timeout(400)
    ks=E(pg,"Object.keys(window.__k2.S.nask)");assert len(ks)==3 and '<x>' not in ks,ks
    assert E(pg,"smChNext()")==False
    # 서리이끼: 모으기 단계인데 이미 셋을 가지고 있다
    E(pg,"()=>{const K=window.__k2;K.S.sx=K.S.sx||{};K.S.sx.moss={i:0};K.S.inv.moss=3;K.S.loc='church'}")
    pg.wait_for_timeout(1200)
    assert E(pg,"window.__k2.S.sx.moss.i")==1,E(pg,"window.__k2.S.sx.moss")
    print('errors',errs);assert not errs
    b.close()
print('ALL OK')

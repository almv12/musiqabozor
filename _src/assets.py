from playwright.sync_api import sync_playwright
import os
svg=open('favicon.svg').read()
og=lambda h,a,b:f'''<style>@font-face{{font-family:U;src:url(fonts/unbounded-latin.woff2);font-weight:200 900;unicode-range:U+0-24F}}@font-face{{font-family:U;src:url(fonts/unbounded-cyrillic.woff2);font-weight:200 900;unicode-range:U+400-4FF}}body{{margin:0;width:1200px;height:630px;background:#1B3FAB;color:#fff;font-family:U;position:relative}}h1{{font-size:54px;line-height:1.18;margin:0;padding:120px 70px 0;width:1040px}}.l{{position:absolute;left:70px;top:48px;font-size:30px;font-weight:700}}.l b{{background:#FFC629;color:#141A2E;padding:2px 10px;border-radius:6px}}.t{{position:absolute;bottom:60px;width:500px;height:130px;clip-path:polygon(50px 0,100% 0,100% 100%,50px 100%,0 50%);color:#141A2E;font-size:46px;font-weight:700;line-height:130px;padding-left:95px;box-sizing:border-box}}</style><div class=l>Musiqa<b>Bozor</b></div><h1>{h}</h1><div class=t style="left:70px;background:#FFC629">{a}</div><div class=t style="left:620px;background:#fff">{b}</div>'''
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1200,'height':630})
    for l,x in {'ru':('Б/у музыкальные инструменты в Ташкенте','Продаю','Ищу'),'uz':('Toshkentda ishlatilgan musiqa asboblari','Sotaman','Olaman')}.items():
        open('dist/_og.html','w').write('<meta charset=utf-8>'+og(*x)); g.goto('file://'+os.path.abspath('dist/_og.html')); g.wait_for_timeout(400); g.screenshot(path=f'static/og-{l}.png')
    for n,s in(('favicon-48',48),('apple-touch-icon',180),('icon-512',512)):
        q=b.new_page(viewport={'width':s,'height':s}); q.set_content(f'<style>body{{margin:0;background:#1B3FAB}}svg{{display:block;width:{s}px;height:{s}px}}</style>'+svg); q.screenshot(path=f'static/{n}.png')

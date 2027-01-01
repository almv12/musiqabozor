import glob,re,json,os,html
from playwright.sync_api import sync_playwright
T={};D={};bad=[];
for f in glob.glob('dist/**/*.html',recursive=True):
    s=open(f).read(); t=html.unescape(re.search('<title>(.*?)</title>',s)[1]); d=html.unescape(re.search('name="description" content="(.*?)"',s)[1])
    T.setdefault(t,[]).append(f);D.setdefault(d,[]).append(f)
    if len(t)>70 or len(d)>168 or len(d)<50: print('LEN',len(t),len(d),f)
    for j in re.findall(r'ld\+json">(.*?)</script>',s): json.loads(j)
    if s.count('<h1')!=1: print('H1',f)
    for h in re.findall(r'(?:href|src)="(/[^"#]*)',s):
        q='dist'+h+('index.html' if h.endswith('/') else '')
        if not os.path.exists(q): bad.append((f,h))
    for h in re.findall(r'hreflang="\w\w" href="https://musiqabozor.uz([^"]+)"',s):
        if not os.path.exists('dist'+h+'index.html'): bad.append((f,h))
print('dup titles',[v for v in T.values() if len(v)>1],'dup desc',[v for v in D.values() if len(v)>1],'bad',bad)
import http.server,threading,functools
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(*a):pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),functools.partial(H,directory='dist')); threading.Thread(target=srv.serve_forever,daemon=True).start()
U='http://127.0.0.1:8123'
with sync_playwright() as p:
    b=p.chromium.launch()
    for n,w,h in(('d',1280,900),('m',390,844)):
        g=b.new_page(viewport={'width':w,'height':h}); g.on('console',lambda m:print('CONSOLE',m.text)); g.on('pageerror',lambda m:print('ERR',m))
        for i,u in enumerate(['/','/uz/','/kupit-gitaru-bu/','/uz/rubob-dutor-doira-sotish/','/sovety/kak-bezopasno-kupit-instrument-s-ruk/']):
            g.goto(U+u); g.wait_for_timeout(250); g.screenshot(path=f's-{n}{i}.png',full_page=True); o=g.evaluate('document.documentElement.scrollWidth-innerWidth'); 
            if o>0: print('OVERFLOW',n,u,o)
    for ok in(True,False):
        g=b.new_page(); got=[]
        def r(rt): got.append(rt.request.post_data); rt.fulfill(status=200,content_type='application/json',body=json.dumps({'success':'true' if ok else 'false'}))
        g.route('**/formsubmit.co/**',r); g.goto(U+'/'); g.click('.tb'); g.fill('[name=what]','тест'); g.click('.frm button'); print('err shown',g.is_visible('.err')); g.fill('[name=phone]','90 123 45 67'); g.click('.frm button'); g.wait_for_timeout(400); print(ok,g.is_visible('.ok'),g.is_visible('.bad'),got[0][:160],g.get_attribute('.ok a','href')[:60])

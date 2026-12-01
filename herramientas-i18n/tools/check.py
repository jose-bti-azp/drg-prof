import sys,re
from html.parser import HTMLParser
class C(HTMLParser):
    def __init__(s): super().__init__(); s.st=[]; s.out=[]
    def handle_starttag(s,t,a):
        if t in ('br','img','meta','link','input','source','hr','wbr','area','col','embed','track','base'): return
        s.st.append((t,dict(a)))
    def handle_endtag(s,t):
        while s.st:
            x=s.st.pop()
            if x[0]==t: break
    def handle_data(s,d):
        if not d.strip() or not re.search(r'[A-Za-zÀ-ÿ]',d): return
        if any(t in('script','style','title','svg') for t,_ in s.st): return
        if any('data-i18n' in a for _,a in s.st): return
        s.out.append((s.getpos()[0],d.strip()[:80]))
c=C(); c.feed(open(sys.argv[1]).read())
for l,t in c.out: print(l,t)

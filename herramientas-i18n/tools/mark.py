#!/usr/bin/env python3
"""Marca los textos traducibles de una página con data-i18n="clave".

Uso: mark.py entrada.html salida.html strings.json prefijo
- Elige el elemento más externo cuyo contenido es solo texto y etiquetas en línea.
- alt / aria-label / title -> data-i18n-alt / data-i18n-aria / data-i18n-title.
- strings.json: {clave: html_es} y {"@alt:clave": texto_es, ...}
"""
import sys, re, json
from html.parser import HTMLParser

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','source','track','wbr'}
INLINE = {'em','strong','b','i','br','small','span','sup','sub','u','mark','abbr','time','s'}
SKIP = {'script','style','svg','noscript','title','head'}
CANDIDATE = {'h1','h2','h3','h4','h5','h6','p','li','span','a','button','b','strong','em','small',
             'figcaption','blockquote','dt','dd','summary','label','td','th','caption','div','i','cite','legend','option'}
LETTER = re.compile(r'[A-Za-zÀ-ÿ]')

class Node:
    __slots__=('tag','attrs','start','start_end','end','children','text','parent','skip')
    def __init__(s,tag,attrs,start,start_end,parent):
        s.tag=tag; s.attrs=dict(attrs); s.start=start; s.start_end=start_end; s.end=None
        s.children=[]; s.text=''; s.parent=parent; s.skip=False

class P(HTMLParser):
    def __init__(s,src):
        super().__init__(convert_charrefs=False)
        s.src=src; s.lines=[0]
        for m in re.finditer('\n',src): s.lines.append(m.end())
        s.root=Node('#root',[],0,0,None); s.cur=s.root
    def off(s):
        l,c=s.getpos(); return s.lines[l-1]+c
    def handle_starttag(s,tag,attrs):
        st=s.off(); txt=s.get_starttag_text(); n=Node(tag,attrs,st,st+len(txt),s.cur)
        cls=dict(attrs).get('class') or ''
        n.skip = s.cur.skip or tag in SKIP or 'lang-sel' in cls.split() or 'data-i18n-skip' in dict(attrs)
        s.cur.children.append(n)
        if tag in VOID: n.end=n.start_end
        else: s.cur=n
    def handle_startendtag(s,tag,attrs):
        st=s.off(); txt=s.get_starttag_text(); n=Node(tag,attrs,st,st+len(txt),s.cur)
        n.end=n.start_end; n.skip=s.cur.skip; s.cur.children.append(n)
    def handle_endtag(s,tag):
        st=s.off()
        n=s.cur
        while n is not s.root and n.tag!=tag: n=n.parent
        if n is s.root: return
        # cerrar todo hasta n
        m=s.cur
        while m is not n: m.end=st; m=m.parent
        n.end=st; s.cur=n.parent
    def handle_data(s,d):
        s.cur.text+=d
    def handle_entityref(s,name): s.cur.text+='&'+name+';'
    def handle_charref(s,name): s.cur.text+='&#'+name+';'

def inline_only(n):
    for c in n.children:
        if c.tag not in INLINE or c.skip: return False
        if c.tag=='span' and c.attrs.get('class') in ('ic',): return False
        if not inline_only(c): return False
    return True

def has_letters(src,n):
    inner=src[n.start_end:n.end]
    plain=re.sub(r'<[^>]+>','',inner)
    return bool(LETTER.search(plain))

def main():
    inp,out,sj,prefix=sys.argv[1:5]
    src=open(inp,encoding='utf-8').read()
    p=P(src); p.feed(src); p.close()
    inserts=[]  # (offset, text)
    strings={}
    nums=[int(m) for m in re.findall(r'data-i18n(?:-[a-z]+)?="'+re.escape(prefix)+r'\.[^"]*?\.(\d+)"',src)]
    counter={'n':max(nums) if nums else 0}
    new=[]
    section=['top']
    def key():
        counter['n']+=1
        k=f"{prefix}.{section[0]}.{counter['n']}"; new.append(k); return k
    def walk(n):
        if n.skip: return
        if n.tag in ('section','header','footer') and n.attrs.get('id'):
            section[0]=n.attrs['id']
        elif n.tag in ('section','header','footer'):
            section[0]=n.tag
        # atributos
        attr_ins=[]
        for a,kind in (('alt','alt'),('aria-label','aria'),('title','title'),('placeholder','ph')):
            v=n.attrs.get(a)
            if n.attrs.get(f'data-i18n-{kind}'):
                strings['@'+kind+':'+n.attrs[f'data-i18n-{kind}']]=v or ''; continue
            if v and LETTER.search(v) and n.tag not in ('html','meta','link','iframe'):
                if a=='title' and n.tag in ('button',) and n.attrs.get('data-lang'): continue
                k=key(); strings['@'+kind+':'+k]=v; attr_ins.append(f' data-i18n-{kind}="{k}"')
        if 'data-i18n' in n.attrs:
            strings[n.attrs['data-i18n']]=src[n.start_end:n.end]
            if attr_ins:
                pos=n.start_end-1
                inserts.append((pos,''.join(attr_ins)))
            return
        elif n.tag in CANDIDATE and n.end is not None and n.end>n.start_end and inline_only(n) and has_letters(src,n):
            k=key(); strings[k]=src[n.start_end:n.end]; attr_ins.append(f' data-i18n="{k}"')
            if attr_ins:
                pos=n.start_end-1 if not src[n.start_end-2:n.start_end]=='/>' else n.start_end-2
                inserts.append((pos,''.join(attr_ins)))
            return
        if attr_ins:
            pos=n.start_end-2 if src[n.start_end-2:n.start_end]=='/>' else n.start_end-1
            inserts.append((pos,''.join(attr_ins)))
        for c in n.children: walk(c)
    for c in p.root.children: walk(c)
    for pos,txt in sorted(inserts,reverse=True):
        src=src[:pos]+txt+src[pos:]
    open(out,'w',encoding='utf-8').write(src)
    json.dump(strings,open(sj,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
    json.dump(new,open(sj.replace('.json','.new.json'),'w'),ensure_ascii=False)
    print(inp,'->',len(strings),'cadenas,',len(new),'nuevas')

if __name__=='__main__': main()

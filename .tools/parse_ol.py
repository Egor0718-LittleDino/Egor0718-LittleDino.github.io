# -*- coding: utf-8 -*-
"""Parse the existing 整章大綱 nested <ol class="ol"> into structured data
so it can be re-rendered as a weight tree + a card grid without losing anything."""
import re, json, sys
from html.parser import HTMLParser

class OL(HTMLParser):
    def __init__(self):
        super().__init__(); self.stack=[]; self.root=[]; self.cur=None; self.depth=0
        self.buf=[]; self.inli=False
    def handle_starttag(self,t,a):
        if t in ('ol','ul'):
            self._flush()
            self.depth+=1
            if self.cur is not None:
                self.stack.append(self.cur); self.cur=None
        elif t=='li':
            self._flush()
            node={'t':'','kids':[],'d':self.depth}
            parent = self.stack[-1]['kids'] if self.stack else self.root
            if self.cur is not None and self.cur.get('_open'):
                pass
            parent.append(node); self.cur=node; self.buf=[]
        else:
            self.buf.append({'b':'<b>','/b':'</b>','i':'<i>','/i':'</i>'}.get(t,''))
            if t=='span': self.buf.append('<span>')
    def handle_endtag(self,t):
        if t in ('ol','ul'):
            self._flush(); self.depth-=1
            if self.stack: self.cur=self.stack.pop()
        elif t=='li':
            self._flush(); self.cur=None
        elif t in ('b','i','span'):
            self.buf.append(f'</{t}>')
    def handle_data(self,d):
        if self.cur is not None: self.buf.append(d)
    def _flush(self):
        if self.cur is not None and self.buf:
            self.cur['t'] += ''.join(self.buf); self.buf=[]

def grab(ch):
    """Return the chapter's ORIGINAL outline tree. The first call snapshots the
    pristine <ol class="ol"> to ch/outline.src.html; later calls read that, so the
    rendered replacement can be regenerated any number of times."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    local_src = os.path.join(here, f'{ch}-outline.src.html')
    src = local_src if os.path.exists(local_src) else f'/home/claude/{ch}/outline.src.html'
    if os.path.exists(src):
        html=open(src,encoding='utf8').read()
        p=OL(); p.feed(html)
        return p.root, html, None
    s=open(f'/home/claude/{ch}/notes.html',encoding='utf8').read()
    i=s.index('<h2>整章大綱</h2>'); j=s.index('<ol class="ol">',i)
    # find matching close
    k=j; d=0
    while True:
        m=re.compile(r'</?ol[^>]*>').search(s,k)
        if '</ol' in m.group(0): d-=1
        else: d+=1
        k=m.end()
        if d==0: break
    html=s[j:k]
    open(src,'w',encoding='utf8').write(html)
    p=OL(); p.feed(html)
    return p.root, html, None

def clean(t):
    t=re.sub(r'\s+',' ',t).strip()
    return t

def split(t, raw=False):
    """-> (title, body, pages, kaogao); raw=True returns (whole_text, '', pages, kaogao)"""
    kg = '國考' in t
    t = re.sub(r'<span>\s*國考\s*</span>','',t)
    pg = re.findall(r'<i>(.*?)</i>', t)
    t = re.sub(r'<i>.*?</i>','',t)
    t = re.sub(r'</?[a-z]+>','',t)
    t = clean(t)
    if raw: return t, '', ' / '.join(pg), kg
    m=re.match(r'^([^:：]{1,22})[:：](.*)$', t)
    if m: return m.group(1).strip(), m.group(2).strip(), ' / '.join(pg), kg
    return t, '', ' / '.join(pg), kg

if __name__=='__main__':
    for ch in sys.argv[1:]:
        root,_,_=grab(ch)
        print('='*20,ch,len(root),'小節')
        for sec in root:
            st,sb,sp,sk=split(sec['t'])
            print(f'\n## {st} | {len(sec["kids"])} 項')
            for it in sec['kids']:
                a,b,p,k=split(it['t'])
                print(f'   - [{a}] {b[:70]} |{p}|{"國考" if k else ""} kids={len(it["kids"])}')
                for sub in it['kids']:
                    a2,b2,p2,k2=split(sub['t'])
                    print(f'       · {a2}: {b2[:58]} |{p2}|{"國考" if k2 else ""}')

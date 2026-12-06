# -*- coding: utf-8 -*-
"""Insert the systematic-connection layer (trail strip, chapter story, per-section
lead-ins, SVG figures) into ch*/notes.html, then rebuild ch*/index.html.
Idempotent: every block is removed by marker before being re-inserted."""
import sys, re, os
sys.path.insert(0,'/home/claude/dgm')
from common import CSS, trail

BEG='<!--SYS:'; END='<!--/SYS-->'
def wrap(tag,html): return f'{BEG}{tag}-->{html}{END}'
def strip(s):
    return re.sub(re.escape(BEG)+r'[a-z0-9.\-]+-->.*?'+re.escape(END),'',s,flags=re.S)

def swap_outline(s, new):
    """Replace whatever sits between <h2>整章大綱</h2> and the next <h2> with `new`.
    Works on a pristine file (an <ol class="ol"> is there) and on one this already ran on."""
    H='<h2>整章大綱</h2>'
    a=s.index(H)+len(H)
    nxt=s.find('<h2>',a)
    b=nxt if nxt>=0 else len(s)
    return s[:a]+wrap('ol',new)+'\n'+s[b:]

def apply(ch, story, sx, figs, place, outline_html=None):
    d=f'/home/claude/{ch}'
    s=open(d+'/notes.html',encoding='utf8').read()
    s=strip(s)
    # 1. CSS (once, idempotent)
    s=re.sub(r'\n/\* ---- 系統性串連層.*?(?=\n</style>)','',s,flags=re.S)
    s=re.sub(r'\n/\* ---- 大綱:權重樹.*?(?=\n</style>)','',s,flags=re.S)
    s=re.sub(r'\n/\* ---- 卡片小圖與動畫.*?(?=\n</style>)','',s,flags=re.S)
    assert '</style>' in s
    from outline import CSS as OLCSS
    from glyphs import ANIM_CSS
    s=s.replace('</style>', CSS+OLCSS+ANIM_CSS+'</style>',1)
    # 2. trail strip, before the chapter concept map
    i=s.index('<div class="cmap">')
    s=s[:i]+wrap('trail',trail(ch))+'\n'+s[i:]
    # 3. chapter story, after the concept-map block and before 整章大綱
    j=s.index('<h2>整章大綱</h2>')
    s=s[:j]+wrap('story',story)+'\n'+s[j:]
    # 3b. outline -> weight tree + card grid
    if outline_html is not None:
        s=swap_outline(s, outline_html)
    # 4. per-section lead-in + figures
    for sec,lead in sx.items():
        m=re.search(r'(<h2[^>]*>'+re.escape(sec)+r'[^<]*</h2>)',s)
        assert m, (ch,sec)
        blk=lead+''.join(figs[k] for k in place.get(sec,[]))
        s=s[:m.end()]+wrap('sx'+sec,blk)+'\n'+s[m.end():]
    open(d+'/notes.html','w',encoding='utf8').write(s)
    # 5. rebuild index.html (same splice build.py does for the notes section)
    h=open(d+'/index.html',encoding='utf8').read()
    a=h.index('<section id="view-notes"'); b=h.index('</section>',a)+len('</section>')
    h=h[:a]+s.rstrip()+h[b:]
    open(d+'/index.html','w',encoding='utf8').write(h)
    return len(s)

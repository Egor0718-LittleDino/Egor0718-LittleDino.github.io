# -*- coding: utf-8 -*-
"""Replace each chapter's nested 整章大綱 list with
   (1) a weight tree -- where the exam points actually sit, and
   (2) a card grid -- one card per outline item, chips instead of prose.
Page refs and 國考 marks are preserved, demoted to corner type."""
import sys, os, re, html as H
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *
from parse_ol import grab, split

import glyphs, json, cardfig
for _m in ('fig24a','fig24b','fig24c','fig24d','fig24e','fig08a','fig08b','fig08c','fig08d','fig08e','fig08f','fig09a','fig09b','fig09c','fig09d','fig09e','fig09f','fig09g','fig09h','fig09i','fig25a','fig25b','fig25c','fig25d','fig25e','fig25f','fig25g','fig25h','fig25i','fig26a','fig26b','fig26c','fig26d','fig26e'):
    try: __import__(_m)
    except ModuleNotFoundError: pass
CSS = """
/* ---- 大綱:權重樹 + 小節卡片 ---- */
.olw{margin:14px 0 6px;width:min(1180px,calc(100vw - 24px));position:relative;
  left:50%;transform:translateX(-50%)}
.olw .hint-sw{display:none}
@media (max-width:900px){.olw .hint-sw{display:block;font-size:.76rem;color:var(--accent);
  font-family:var(--font-mono);margin:0 0 4px}}
@media (max-width:640px){.olw{width:calc(100vw - 20px)}}
.olw .dgw{overflow-x:auto;-webkit-overflow-scrolling:touch}
.olw svg{display:block;width:100%;height:auto;font-family:inherit}
.olsec{display:flex;align-items:baseline;gap:10px;margin:22px 0 8px;
  padding-bottom:6px;border-bottom:2px solid var(--accent)}
.olsec .n{font-family:var(--font-mono);font-size:.84rem;color:var(--accent);letter-spacing:.06em}
.olsec .t{font-weight:600;font-size:1.02rem}
.olsec .m{margin-left:auto;font-family:var(--font-mono);font-size:.76rem;color:var(--muted)}
.ocg{display:grid;grid-template-columns:repeat(auto-fill,minmax(256px,1fr));gap:10px;
  grid-auto-rows:200px;grid-auto-flow:row dense;align-items:stretch}
.ocg.m{grid-auto-rows:auto;align-items:start}
.oc{background:var(--surface);border:1px solid var(--line);border-radius:10px;
  padding:10px 12px 8px;display:flex;flex-direction:column;min-width:0;min-height:0;
  overflow:hidden;box-sizing:border-box}
.oc.s2{grid-row:span 2}
.ocg.wide{width:min(1180px,calc(100vw - 24px));position:relative;left:50%;transform:translateX(-50%);
  grid-template-columns:repeat(auto-fill,minmax(440px,1fr));grid-auto-rows:220px}
.ocg.wide.m{grid-auto-rows:auto}
.oc.fx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,46%);column-gap:12px}
.oc.fx .tx{display:flex;flex-direction:column;min-width:0;min-height:0}
.oc.fx .fg{display:flex;align-items:center;justify-content:center;min-width:0;min-height:0;overflow:hidden}
.oc.fx .fg svg{width:100%;height:100%;max-height:204px;display:block}
.oc.fx.s2 .fg svg{max-height:300px}
.oc.kg{border-color:var(--accent);background:var(--accent-soft)}
.oc .h{font-weight:600;font-size:.93rem;line-height:1.4;margin-bottom:6px;
  display:flex;align-items:flex-start;gap:6px}
.oc .h .x{flex:0 0 auto}
.oc .ch{display:flex;flex-wrap:wrap;gap:4px;margin-bottom:4px}
.oc .ch span{font-size:.78rem;line-height:1.5;padding:1px 7px;border-radius:999px;
  background:var(--bg);border:1px solid var(--line);color:var(--ink);white-space:nowrap}
.oc.kg .ch span{background:var(--surface)}
.oc .ln{font-size:.82rem;line-height:1.6;color:var(--muted);margin:1px 0}
.oc .sub{margin-top:5px;padding-left:9px;border-left:2px solid var(--line)}
.oc .sub b{font-weight:600;color:var(--ink);font-size:.82rem}
.oc .pg{margin-top:auto;padding-top:4px;flex:0 0 auto;font-family:var(--font-mono);
  font-size:.7rem;color:var(--muted);opacity:.8}
@media (max-width:640px){.ocg{grid-template-columns:1fr;grid-auto-rows:auto}
  .oc.s2{grid-row:auto}.oc{padding:9px 10px 7px}.oc .ill{flex:0 0 64px}
  .ocg.wide{width:calc(100vw - 20px);grid-template-columns:1fr;grid-auto-rows:auto}
  .oc.fx{grid-template-columns:1fr}.oc.fx .fg{height:190px;margin-top:6px}}
"""

ASK = {
 'ch08':{'8.1':'怎麼把資訊寫成一條有方向的鏈','8.2':'怎麼排才能被精確複製',
         '8.3':'它會怎麼壞,又怎麼反過來利用','8.4':'為什麼細胞到處都是核苷酸'},
 'ch09':{'9.0':'動手前,你讀得出序列嗎','9.1':'怎麼拿到夠多又能改的材料',
         '9.2':'怎麼證明它在做什麼','9.3':'放大到整個基因體會看到什麼'},
 'ch24':{'24.1':'一條染色體至少要有哪些零件','24.2':'怎麼折疊而不卡死',
         '24.3':'一萬倍壓縮怎麼分層完成'},
 'ch25':{'25.1':'一字不差地抄完,靠哪幾條鐵律','25.2':'誰來抄,又怎麼抄得這麼準',
         '25.3':'七種蛋白怎麼排成一條流水線','25.4':'真核多了哪一層時間管制',
         '25.5':'抄錯或壞掉了,怎麼分流去修'},
 'ch26':{'26.1':'不靠引子、只抄單股，怎麼起跑又煞車','26.2':'真核三台聚合酶、CTD 與藥物標靶',
         '26.3':'5′ Cap、剪接與 3′ Poly(A) 怎麼同步加工','26.4':'rRNA / tRNA / miRNA 怎麼熟成與降解',
         '26.5':'RNA 怎麼倒抄回 DNA，又指向生命起源'},
}

def tidy(x):
    x=re.sub(r'\\s+',' ',x)
    x=x.replace(' )',')').replace('( ','(').replace(' ,',',').replace(' ;',';')
    return x.strip(' ,、;')

OPEN='([{（「【'; CLOSE=')]}）」】'

def psplit(t, seps):
    """Split on any char in `seps`, but never inside brackets."""
    out=[]; cur=''; d=0
    for c in t:
        if c in OPEN: d+=1
        elif c in CLOSE: d=max(0,d-1)
        if c in seps and d==0:
            out.append(cur); cur=''
        else:
            cur+=c
    out.append(cur)
    return [x.strip(' ,、;') for x in out if x.strip(' ,、;')]

def headbody(t):
    """Split one outline line into a short heading and the rest."""
    t=tidy(t)
    parts=psplit(t,':：')
    if len(parts)>1 and w_em(parts[0])<=26:
        return parts[0], tidy('：'.join(parts[1:]) if False else parts[1] if len(parts)==2 else ':'.join(parts[1:]))
    if w_em(t)>18:
        for seps in (';；','，,'):
            p=psplit(t,seps)
            if len(p)>1 and w_em(p[0])<=26:
                return p[0], tidy(seps[0].join(p[1:]) if len(p)>2 else p[1])
    return t,''

def chips(body):
    """Split an item's prose into pills (short) and lines (long)."""
    if not body: return [],[]
    parts=psplit(body,';；')
    if len(parts)==1 and '→' in body and w_em(body)>18:
        parts=[x for x in psplit(body,'→') if x]      # a step chain -> one pill per step
    ch,ln=[],[]
    for p in parts:
        p=tidy(p)
        if not p: continue
        (ch if w_em(p)<=17 else ln).append(p)
    return ch,ln

def card(it, key='', ch='ch08', span=False, measure=False):
    raw,_,pg,kg = split(it['t'], raw=True)
    t,b = headbody(raw)
    c,l = chips(b)
    fx = key in cardfig.FIGS
    cls='oc'+(' fx' if fx else '')+(' kg' if kg else '')+(' s2' if span and not measure else '')
    o=[f'<div class="{cls}" data-k="{key}">']
    if fx: o.append('<div class="tx">')
    o.append('<div class="h"><span>'+H.escape(t)+'</span>'
             +('<span class="x">國考</span>' if kg else '')+'</div>')
    if c: o.append('<div class="ch">'+''.join('<span>'+H.escape(x)+'</span>' for x in c)+'</div>')
    for x in l: o.append('<p class="ln">'+H.escape(x)+'</p>')
    pgs=[pg] if pg else []
    if it['kids']:
        o.append('<div class="sub">')
        for k in it['kids']:
            kraw,_,kp,kk = split(k['t'], raw=True)
            kt,kb = headbody(kraw)
            kc,kl = chips(kb)
            o.append('<p class="ln"><b>'+H.escape(kt)+'</b>'
                     +('　<span class="x">國考</span>' if kk else '')+'</p>')
            if kc: o.append('<div class="ch">'+''.join('<span>'+H.escape(x)+'</span>' for x in kc)+'</div>')
            for x in kl: o.append('<p class="ln">'+H.escape(x)+'</p>')
            if kp: pgs.append(kp)
        o.append('</div>')
    if fx:
        if pgs: o.append('<div class="pg">'+H.escape(' · '.join(pgs))+'</div>')
        o.append('</div><div class="fg">'+cardfig.render(key)+'</div></div>')
        return ''.join(o)
    if not measure:
        alltext = raw + ' ' + ' '.join(split(k['t'], raw=True)[0] for k in it['kids'])
        g = glyphs.ASSIGN.get(key) or glyphs.pick(ch, alltext)
        o.append('<div class="ill">'+glyphs.render(g)+'</div>')
    if pgs: o.append('<div class="pg">'+H.escape(' · '.join(pgs))+'</div>')
    o.append('</div>')
    return ''.join(o)

def tree(ch, secs):
    """Weight tree: how many points sit in each section, and how many are 國考."""
    S='ol-'+ch
    n=len(secs); rh=76; W=1080; H_=56+n*rh+76
    o=[head(S,'各小節的份量',
        '每個小節的考點數與國考標記數,用來決定複習時間怎麼分配。',W,H_)]
    o.append(eyebrow(28,22,'份量分佈'))
    o.append(label(28+textw('份量分佈',8.5,True)+16,22,'考點多的那一節,複習時間就該多給',MUT,10.5))
    y0=48
    mx=max(s['n'] for s in secs) or 1
    total=sum(s['n'] for s in secs); tk=sum(s['k'] for s in secs)
    rx,rw=28,196; ry=y0+(n*rh-88)/2
    o.append(vline(rx+rw/2,ry+88,y0+(n-1)*rh+rh/2,MUT,None,None,1.3) if n else '')
    o.append(vline(rx+rw/2,ry,y0+rh/2,MUT,None,None,1.3))
    for i,s in enumerate(secs):
        o.append(hline(rx+rw/2,256-4,y0+i*rh+rh/2,MUT,S+'-a'))
    o.append(box(rx,ry,rw,88,ch.replace('ch','Ch').lstrip('0') if False else s_title(ch),
                 [f'{total} 個考點' + (f' · {tk} 個國考' if tk else '')],
                 fill=ACCS,stroke=ACC,sw=1.8,nsize=12.5,ssize=9.5))
    BL,BW=616,300          # bar origin and the length of a full-weight bar
    for i,s in enumerate(secs):
        yy=y0+i*rh; cy=yy+rh/2
        foc = s['n']==mx
        o.append(f'<rect x="256" y="{yy+6}" width="332" height="{rh-14}" rx="6" '
                 f'fill="{ACCS if foc else PAPER2}" stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else 1}"/>')
        o.append(label(272,yy+28,s['num'],ACC if foc else MUT,9.5,mono=True))
        o.append(label(272+textw(s['num'],9.5,True)+10,yy+28,s['name'],ACC if foc else INK,12.5,weight='600'))
        o.append(label(272,yy+48,s['ask'],MUT,10))
        bw=BW*s['n']/mx
        o.append(f'<rect x="{BL}" y="{cy-11}" width="{bw:.1f}" height="22" rx="4" '
                 f'fill="{ACCS if foc else PAPER2}" stroke="{ACC if foc else MUT}" stroke-width="1.2"/>')
        o.append(f'<text x="988" y="{cy+4}" fill="{ACC if foc else MUT}" font-size="10.5" '
                 f'font-family="{MONO}" text-anchor="end">{s["n"]} 個考點</text>')
        if s['k']:
            o.append(f'<rect x="1000" y="{cy-11}" width="52" height="22" rx="11" fill="{BADS}" stroke="{BAD}" stroke-width="1"/>')
            o.append(f'<text x="1026" y="{cy+4}" fill="{BAD}" font-size="10" text-anchor="middle" font-weight="600">國考 {s["k"]}</text>')
    fy=y0+n*rh+30
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+22,'怎麼用',ACC,10.5,weight='600'))
    tip=('藍底那一節考點最多' + ('、紅圈是講義標了「國考」的題數' if tk else '')
         + '。下面每張卡片是一個考點,角落小字是講義頁碼。')
    o.append(label(104,fy+22,tip,MUT,10.5))
    o.append(TAIL)
    return ('<div class="olw"><p class="hint-sw">← 左右滑動看完整圖 →</p>'
            '<div class="dgw">'+''.join(o)+'</div></div>')

def s_title(ch):
    return {'ch08':'Ch8 核苷酸與核酸','ch09':'Ch9 DNA 技術','ch24':'Ch24 基因與染色體',
            'ch25':'Ch25 DNA 複製與修復','ch26':'Ch26 RNA 代謝'}[ch]

SPAN_AT = 150   # natural content height (px) above which a card takes two rows

def build(ch, measure=False):
    root,_,_ = grab(ch)
    spans={}
    _sp = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'spans.json')
    if not measure and os.path.exists(_sp):
        spans=json.load(open(_sp, encoding='utf8'))
    secs=[]; body=[]
    for sec in root:
        st,_,_,_ = split(sec['t'])
        m=re.match(r'^([\d.]+)\s*(.*)$', st)
        num,name = (m.group(1), m.group(2)) if m else ('', st)
        n = len(sec['kids']) + sum(len(k['kids']) for k in sec['kids'])
        k = sum(1 for x in sec['kids'] if split(x['t'])[3]) + \
            sum(1 for x in sec['kids'] for y in x['kids'] if split(y['t'])[3])
        secs.append({'num':num,'name':name,'n':n,'k':k,
                     'ask':ASK[ch].get(num,'')})
        body.append(f'<div class="olsec"><span class="n">{num}</span>'
                    f'<span class="t">{H.escape(name)}</span>'
                    f'<span class="m">{n} 個考點'+(f' · 國考 {k}' if k else '')+'</span></div>')
        cards=[]
        for i,it in enumerate(sec['kids']):
            key=f'{ch}-{num}-{i}'
            lim = 196 if key in cardfig.FIGS else SPAN_AT
            cards.append(card(it, key, ch, spans.get(key,0)>lim, measure))
        wide = any(f'{ch}-{num}-{i}' in cardfig.FIGS for i in range(len(sec['kids'])))
        body.append('<div class="ocg'+(' wide' if wide else '')+(' m' if measure else '')+'">'+''.join(cards)+'</div>')
    return tree(ch,secs)+''.join(body)

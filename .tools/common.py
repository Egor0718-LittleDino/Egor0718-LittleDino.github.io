# -*- coding: utf-8 -*-
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import *

CSS = """
/* ---- 系統性串連層:主線敘述、小節導讀、教學圖 ---- */
.story{background:var(--surface);border:1px solid var(--line);border-left:3px solid var(--accent);
  border-radius:4px 10px 10px 4px;padding:12px 14px;margin:14px 0}
.story p{margin:0 0 8px;font-size:.95rem;line-height:1.72}
.story p:last-child{margin-bottom:0}
.story .q{display:block;font-weight:600;color:var(--accent);font-size:.9rem;margin-bottom:2px}
.story b{font-weight:600}
.story ol{margin:6px 0 0;padding-left:1.3em}
.story ol li{margin:4px 0;font-size:.93rem;line-height:1.68}
p.sx{margin:6px 0 12px;padding:10px 12px;background:var(--accent-soft);border-radius:8px;
  font-size:.92rem;line-height:1.7;color:var(--ink)}
p.sx b{font-weight:600}
p.sx .q{color:var(--accent);font-weight:600}
figure.dg{margin:16px 0;background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:10px 12px 12px}
figure.dg .dgc{font-size:.88rem;color:var(--ink);margin:0 0 8px;line-height:1.5}
figure.dg .dgc b{font-weight:600}
figure.dg .dgc i{display:block;color:var(--muted);font-size:.82rem;font-style:normal;margin-top:2px}
figure.dg .dgw{overflow-x:auto;-webkit-overflow-scrolling:touch}
figure.dg .dgc .sw{display:none}
@media (max-width:900px){figure.dg.wide .dgc .sw{display:block;margin-top:4px;font-size:.76rem;
  color:var(--accent);font-family:var(--font-mono);letter-spacing:.04em}}
figure.dg svg{display:block;width:100%;height:auto;font-family:inherit}
figure.dg.wide{width:min(1180px,calc(100vw - 24px));position:relative;left:50%;transform:translateX(-50%)}
.trail{margin:14px 0 4px;width:min(940px,calc(100vw - 24px));position:relative;left:50%;transform:translateX(-50%)}
.trail .tl{font-size:.82rem;color:var(--muted);margin:0 0 6px;font-family:var(--font-mono);letter-spacing:.06em}
.trail svg{display:block;width:100%;height:auto;font-family:inherit}
.trail .dgw{overflow-x:auto;-webkit-overflow-scrolling:touch}
@media (max-width:640px){
  figure.dg{padding:8px 8px 10px}
  figure.dg.wide{width:calc(100vw - 20px)}
  .trail{width:calc(100vw - 20px)}
  .story{padding:10px 12px}
}
"""

def trail(cur):
    """分生五章的縱向主線:分子 → 怎麼擺 → 怎麼抄與修 → 怎麼轉成 RNA → 怎麼操作。
    cur in {'ch08','ch09','ch24','ch25','ch26'}"""
    S='trail-'+cur
    W,H=900,166
    o=[head(S,'分生五章的主線',
        'Ch8 核酸這個分子、Ch24 它在細胞裡怎麼擺、Ch25 細胞怎麼抄與修它、Ch26 怎麼抄成 RNA 與加工、Ch9 我們怎麼讀寫它，五章串成一條線。',W,H)]
    o.append(eyebrow(28,22,'分生主線'))
    o.append(label(28+textw('分生主線',8.5,True)+16,22,
        '同一條雙螺旋，五章問五個不同的問題',MUT,10.5))
    bw,bh,gap=136,94,41; y=44
    xs=[28+i*(bw+gap) for i in range(5)]
    specs=[('ch08','Ch8','核酸這個分子',['鹼基·糖·磷酸 → 雙螺旋','它長什麼樣、為什麼會壞']),
           ('ch24','Ch24','它在細胞裡怎麼擺',['超螺旋 → 核小體 → TAD','2 m 要塞進 6 μm 的核']),
           ('ch25','Ch25','細胞怎麼抄與修它',['複製叉 → 保真度 → 修復','抄一次錯不到十億分之一']),
           ('ch26','Ch26','怎麼抄成 RNA',['轉錄 → 剪接加工 → 反轉錄','挑基因抄出能用的 RNA']),
           ('ch09','Ch9','我們怎麼讀寫它',['選殖 → 定序 → 功能探測','要操作就得先解開它'])]
    slugs=[s[0] for s in specs]
    arrows=['加拓樸','加時間','轉RNA','換人做']
    for k in range(4):
        x1=xs[k]+bw; x2=xs[k+1]
        o.append(hline(x1+4,x2-4,y+bh/2,MUT,S+'-a'))
        o.append(alabel((x1+x2)/2,y+bh/2,arrows[k],MUT,8.5))
    for slug,lab,name,sub in specs:
        x=xs[slugs.index(slug)]
        on = slug==cur
        o.append(box(x,y,bw,bh,name,sub,tag=lab,
                     fill=ACCS if on else PAPER, stroke=ACC if on else LINE,
                     sw=1.6 if on else 1.1, nsize=12.5, ssize=9.5, tcol=ACC if on else MUT))
    o.append(eyebrow(28,H-10,'你在這裡',ACC))
    cx=xs[slugs.index(cur)]+bw/2
    o.append(vline(cx,y+bh+4,H-26,ACC,None,'3,3',1.2))
    o.append(TAIL)
    return ('<div class="trail"><p class="tl">分生五章怎麼接在一起</p><div class="dgw">'
            + ''.join(o) + '</div></div>')

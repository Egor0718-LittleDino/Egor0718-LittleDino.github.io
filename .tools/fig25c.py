# -*- coding: utf-8 -*-
"""Ch25 25.2 卡片標註圖(後半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.2-4','準確度三層:幾何 → 3′→5′ 校對 → mismatch repair')
def _():
    o=[]
    rows=[('①','鹼基配對幾何','10⁻⁴',A,False),
          ('②',"3′→5′ 校對",'10⁻⁶',A,True),
          ('③','mismatch repair','10⁻⁹',G,False)]
    for i,(n,nm,err,col,foc) in enumerate(rows):
        y=18+i*40; x=8+i*12; w=120-i*12
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="28" rx="5" '
                 f'fill="{AS if foc else P}" stroke="{col}" stroke-width="{1.6 if foc else 1.1}"/>')
        o.append(t(x+8,y+19,n+' '+nm,col if foc else I,9,w='600'))
        o.append(t(150,y+19,'錯誤率 '+err,col,9.5,w='600'))
        if i<2:
            o.append(arrow(x+w/2,y+30,x+w/2+6,y+38,M,1.2))
    o.append(t(150,56,'× 100–1,000',M,8.5))
    o.append(t(150,96,'× 1,000',M,8.5))
    o.append(t(8,142,'「準」靠這三層;「快」靠 clamp,是兩回事',M,9))
    return ''.join(o)

@fig('ch25-25.2-5','Pol I 的三種活性;Klenow 少了 5′→3′ exo')
def _():
    o=[]
    o.append(t(8,16,'完整 DNA pol I',I,9.5,w='600'))
    o.append(f'<rect x="8" y="24" width="38" height="20" rx="4" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(f'<rect x="48" y="24" width="86" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(27,38,"5′→3′",B,8,anchor='middle',w='600'))
    o.append(t(91,38,'聚合 + 3′→5′ 校對',A,8,anchor='middle',w='600'))
    o.append(t(8,62,'Klenow fragment',I,9.5,w='600'))
    o.append(f'<rect x="48" y="70" width="86" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(91,84,'聚合 + 3′→5′ 校對',A,8,anchor='middle',w='600'))
    o.append(cross(27,80,7,B))
    o.append(tag(27,34,140,20,"5′→3′ exo",B,size=9.5,sub='只有完整 Pol I 有'))
    o.append(tag(27,80,140,64,'Klenow 缺這一段',B,size=9.5,sub='所以不能平移缺口'))
    # nick translation
    o.append(ds(8,134,112,M))
    o.append(f'<rect x="54" y="106" width="20" height="8" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(arrow(50,112,78,112,A,1.3))
    o.append(t(8,128,'nick translation',I,9,w='600'))
    o.append(t(8,140,'切掉前方 RNA primer,同時在後方補 DNA',M,8.5))
    o.append(tag(64,106,140,108,'RNA primer',G,size=9,sub="被 5′→3′ exo 換掉"))
    return ''.join(o)

@fig('ch25-25.2-6','Pol III 是複製主力;holoenzyme = core + clamp loader + β clamp')
def _():
    o=[]
    o.append(t(8,14,'processivity(對數)',M,8.5))
    bars=[('Pol I',48,M),('Pol II',66,M),('Pol III',120,A),('Pol IV',10,M),('Pol V',18,M)]
    for i,(nm,w,col) in enumerate(bars):
        y=24+i*16
        o.append(t(8,y+8,nm,col,8.5,w='600' if col==A else None))
        o.append(f'<rect x="44" y="{y}" width="{w}" height="10" rx="2" '
                 f'fill="{AS if col==A else P}" stroke="{col}" stroke-width="1.1"/>')
    o.append(tag(164,56,180,22,'≥500,000',A,size=9,sub='複製主力'))
    o.append(t(8,118,'holoenzyme 的三組件',I,9,w='600'))
    parts=[('core',AS,A,'α ε θ'),('clamp loader',P,M,'3τ δ δ′'),('β clamp',GS,G,'不掉落')]
    x=8
    for nm,fl,col,sub in parts:
        w=int(w_em(nm)*7.5)+16
        o.append(f'<rect x="{x}" y="124" width="{w}" height="14" rx="7" fill="{fl}" stroke="{col}" stroke-width="1.2"/>')
        o.append(t(x+w/2,134,nm,col,7.5,anchor='middle',w='600'))
        o.append(t(x+w/2,148,sub,M,7.5,anchor='middle'))
        x+=w+6
    return ''.join(o)

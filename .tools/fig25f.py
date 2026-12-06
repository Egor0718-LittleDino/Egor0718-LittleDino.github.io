# -*- coding: utf-8 -*-
"""Ch25 25.4 卡片標註圖(前半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *
import math

@fig('ch25-25.4-0','複製只在 S 期;一條染色體有多個 origin,間距約 30 kb')
def _():
    o=[]
    cx,cy,r=44,48,32
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{L}" stroke-width="12"/>')
    o.append(f'<path d="M {cx} {cy-r} A {r} {r} 0 0 1 {cx+r} {cy}" fill="none" stroke="{A}" stroke-width="12"/>')
    for lab,ang in (('G1',135),('S',45),('G2',-45),('M',-135)):
        ax=cx+(r+0)*math.cos(math.radians(ang)); ay=cy-(r+0)*math.sin(math.radians(ang))
        o.append(t(ax,ay+3,lab,A if lab=='S' else M,8.5,anchor='middle',w='600' if lab=='S' else None))
    o.append(tag(cx+24,cy-22,112,22,'只在 S 期複製',A,size=9.5,sub='沒複製完 → M 期斷裂'))
    o.append(f'<line x1="8" y1="104" x2="160" y2="104" stroke="{M}" stroke-width="2.4"/>')
    for i,fire in enumerate((1,0,1,1,0,1)):
        x=18+i*26
        o.append(f'<circle cx="{x}" cy="104" r="5" fill="{AS if fire else P}" stroke="{A if fire else M}" stroke-width="1.4"/>')
    o.append(f'<path d="M 18 114 L 18 120 M 44 114 L 44 120 M 18 117 L 44 117" stroke="{M}" stroke-width="1"/>')
    o.append(t(31,132,'約 30 kb',M,8,anchor='middle'))
    o.append(tag(70,104,168,88,'多個 origin',A,size=9.5,sub='但不是每個都啟動'))
    o.append(t(80,132,'實心 = 這次啟動;空心 = 這次沒用',M,8))
    return ''.join(o)

@fig('ch25-25.4-1','G1 的 licensing:ORC → Cdc6/Cdt1 → 兩個 Mcm2-7 = pre-RC')
def _():
    o=[]
    for r in range(3):
        y=24+r*40
        o.append(f'<line x1="8" y1="{y}" x2="110" y2="{y}" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="40" y="16" width="30" height="12" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(55,25,'ORC',A,7.5,anchor='middle',w='600'))
    o.append(f'<rect x="40" y="56" width="30" height="12" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(55,65,'ORC',A,7.5,anchor='middle',w='600'))
    for i,nm in enumerate(('Cdc6','Cdt1')):
        yy=50+i*14
        o.append(f'<rect x="74" y="{yy}" width="30" height="12" rx="3" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
        o.append(t(89,yy+9,nm,G,7.5,anchor='middle',w='600'))
    o.append(f'<rect x="40" y="96" width="30" height="12" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(55,105,'ORC',A,7.5,anchor='middle',w='600'))
    for i in range(2):
        o.append(f'<circle cx="{80+i*20}" cy="96" r="10" fill="{P}" stroke="{A}" stroke-width="1.6"/>')
        o.append(f'<circle cx="{80+i*20}" cy="96" r="4" fill="{P}" stroke="{A}" stroke-width="1"/>')
    o.append(arrow(20,30,20,48,M,1.2)); o.append(arrow(20,70,20,88,M,1.2))
    o.append(tag(55,16,126,20,'ORC',A,size=9.5,sub='認出 replicator'))
    o.append(tag(104,56,126,62,'Cdc6 與 Cdt1',G,size=9.5,sub='licensing factor'))
    o.append(tag(110,96,126,104,'Mcm2-7 × 2',A,size=9.5,sub='裝好就是 pre-RC'))
    o.append(t(8,142,'只能在 G1、CDK 低的時候裝',M,8.5))
    return ''.join(o)

@fig('ch25-25.4-2','S 期 activation:CDK/DDK → Sld2/Sld3 → GINS/Cdc45 → CMG')
def _():
    o=[]
    steps=[('CDK + DDK','兩個激酶被活化',B),('Sld2 / Sld3','被 CDK 磷酸化',M),
           ('GINS + Cdc45','被招到起點',G),('CMG complex','Cdc45–Mcm2-7–GINS',A)]
    for i,(nm,sub,col) in enumerate(steps):
        y=16+i*34
        o.append(f'<rect x="8" y="{y}" width="112" height="26" rx="6" '
                 f'fill="{AS if col==A else (GS if col==G else (BS if col==B else P))}" '
                 f'stroke="{col}" stroke-width="1.3"/>')
        o.append(t(64,y+12,nm,col,8.5,anchor='middle',w='600'))
        o.append(t(64,y+22,sub,M,7,anchor='middle'))
        if i<3: o.append(arrow(64,y+27,64,y+33,M,1.2))
    o.append(tag(120,29,132,24,'DDK 活化 Mcm2-7',B,size=9,sub='CDK 磷酸化 Sld2/3'))
    o.append(tag(120,131,132,100,'CMG = 真核 helicase',A,size=9,sub='接著 Pol ε 進場'))
    o.append(t(132,134,'再加 Pol α/Primase 與 Pol δ',M,8))
    return ''.join(o)

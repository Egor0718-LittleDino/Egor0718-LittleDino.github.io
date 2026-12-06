# -*- coding: utf-8 -*-
"""Ch25 25.3 卡片標註圖(前半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.3-0','複製體的七種蛋白,依時間順序各做一件事')
def _():
    o=[]
    items=[('gyrase','鬆正超螺旋',B),('helicase','拆雙股',A),('SSB','蓋單股',M),('primase','下 primer',G),
           ('Pol III','主力合成',A),('Pol I','換 primer',M),('ligase','封 nick',G)]
    cw,ch_=54,38
    for i,(nm,job,col) in enumerate(items):
        r,c = divmod(i,4)
        x=8+c*(cw+4); y=18+r*(ch_+26)
        o.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch_}" rx="6" '
                 f'fill="{AS if col==A else (GS if col==G else (BS if col==B else P))}" '
                 f'stroke="{col}" stroke-width="1.3"/>')
        o.append(t(x+cw/2,y+17,f'{i+1} '+nm,col,8.5,anchor='middle',w='600'))
        o.append(t(x+cw/2,y+30,job,M,7.5,anchor='middle'))
    o.append(t(8,130,'起始 → 延長 → 終止',I,9,w='600'))
    o.append(t(8,142,'換掉任何一個,複製都跑不完',M,8.5))
    return ''.join(o)

@fig('ch25-25.3-1','oriC 只有 245 bp:13 bp 的 DUE 被拆開,9 bp 的 R 位點抓 DnaA')
def _():
    o=[]
    o.append(f'<line x1="8" y1="54" x2="128" y2="54" stroke="{M}" stroke-width="2.4"/>')
    for i in range(3):
        x=10+i*13
        o.append(f'<rect x="{x}" y="46" width="11" height="16" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    for i in range(5):
        x=56+i*14
        o.append(f'<rect x="{x}" y="48" width="10" height="12" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(f'<line x1="8" y1="34" x2="128" y2="34" stroke="{M}" stroke-width="1" stroke-dasharray="3 2"/>')
    o.append(t(68,30,'245 bp',M,8.5,anchor='middle'))
    o.append(tag(21,46,146,26,'DUE × 3',B,size=9.5,sub='13 bp,A=T rich,被拆開'))
    o.append(tag(96,60,146,76,'R 位點 × 5',A,size=9.5,sub='9 bp,DnaA 的結合序列'))
    o.append(t(8,108,'DUE:GATCTNTTNTTTT',M,8.5,mono=True))
    o.append(t(8,122,'R:TT(A/T)TNCACC',M,8.5,mono=True))
    o.append(t(8,142,'另有 I 位點與 IHF、FIS 結合位',M,8.5))
    return ''.join(o)

@fig('ch25-25.3-2','8 個 DnaA·ATP 形成 open complex;DnaC 把 DnaB 套上兩股')
def _():
    o=[]
    o.append(f'<path d="M 8 40 Q 40 16 68 40" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<path d="M 8 48 Q 40 72 68 48" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="68" y1="40" x2="124" y2="40" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="68" y1="48" x2="124" y2="48" stroke="{M}" stroke-width="2.2"/>')
    for i in range(8):
        cx=78+(i%4)*14; cy=66+(i//4)*14
        o.append(f'<circle cx="{cx}" cy="{cy}" r="5.6" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(tag(38,28,146,22,'open complex',A,size=9.5,sub='13-mer 被拉開'))
    o.append(tag(106,66,146,62,'DnaA·ATP × 8',A,size=9.5,sub='纏繞造成正超螺旋'))
    o.append(f'<circle cx="34" cy="112" r="13" fill="{GS}" stroke="{G}" stroke-width="1.6"/>')
    o.append(f'<circle cx="34" cy="112" r="5" fill="{P}" stroke="{G}" stroke-width="1.1"/>')
    o.append(f'<circle cx="68" cy="112" r="13" fill="{GS}" stroke="{G}" stroke-width="1.6"/>')
    o.append(f'<circle cx="68" cy="112" r="5" fill="{P}" stroke="{G}" stroke-width="1.1"/>')
    o.append(t(8,138,'DnaC 把環打開,兩股各套一個',M,8.5))
    o.append(tag(51,99,146,110,'DnaB helicase',G,size=9.5,sub='兩個 → 雙向複製叉'))
    return ''.join(o)

@fig('ch25-25.3-3','Primase 對 leading 只做一個 primer;SSB 與 gyrase 各司其職')
def _():
    o=[]
    APEX=108
    o.append(f'<path d="M {APEX+16} 52 Q {APEX} 52 {APEX-10} 30 L 8 30" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<path d="M {APEX+16} 60 Q {APEX} 60 {APEX-10} 84 L 8 84" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="{APEX+16}" y1="52" x2="152" y2="52" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="{APEX+16}" y1="60" x2="152" y2="60" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="8" y="38" width="9" height="8" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(f'<line x1="18" y1="42" x2="88" y2="42" stroke="{A}" stroke-width="2.2"/>')
    for a_ in (12,40,68):
        o.append(f'<line x1="{a_}" y1="72" x2="{a_+18}" y2="72" stroke="{A}" stroke-width="2.2"/>')
        o.append(f'<rect x="{a_+19}" y="68" width="7" height="8" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.1"/>')
    for cx in (92,102):
        o.append(f'<circle cx="{cx}" cy="86" r="5" fill="{P}" stroke="{M}" stroke-width="1.1"/>')
    o.append(f'<circle cx="142" cy="56" r="10" fill="{P}" stroke="{B}" stroke-width="1.4"/>')
    o.append(f'<path d="M 134 56 a 8 4 0 0 1 16 0 a 8 4 0 0 1 -16 0" fill="none" stroke="{B}" stroke-width="1"/>')
    o.append(tag(60,42,164,22,'leading',A,size=9.5,sub='全程只要 1 個 primer'))
    o.append(tag(87,72,164,62,'lagging',A,size=9.5,sub='每段都要一個 primer'))
    o.append(tag(97,86,164,100,'SSB',M,size=9.5,sub='蓋住暴露的單股'))
    o.append(tag(142,46,164,134,'gyrase',B,size=9.5,sub='鬆掉前方正超螺旋'))
    return ''.join(o)

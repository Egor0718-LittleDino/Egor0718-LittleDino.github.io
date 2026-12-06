# -*- coding: utf-8 -*-
"""Ch25 25.4 卡片標註圖(後半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.4-3','低 CDK 才准裝 helicase、高 CDK 才准開:所以一週期只複製一次')
def _():
    o=[]
    o.append(f'<line x1="8" y1="92" x2="178" y2="92" stroke="{L}" stroke-width="1.2"/>')
    o.append(f'<path d="M 8 84 L 62 84 L 78 34 L 150 34 L 166 80" fill="none" stroke="{B}" stroke-width="2.2"/>')
    o.append(t(8,78,'CDK',B,8.5,w='600'))
    o.append(f'<rect x="8" y="98" width="62" height="16" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(39,109,'G1',A,8,anchor='middle',w='600'))
    o.append(f'<rect x="74" y="98" width="88" height="16" rx="4" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(118,109,'S',G,8,anchor='middle',w='600'))
    o.append(tag(40,84,176,104,'低 CDK',A,size=9.5,sub='准裝 helicase'))
    o.append(tag(110,34,176,26,'高 CDK',B,size=9.5,sub='准開但禁止再裝'))
    o.append(t(8,130,'高 CDK 抑制 ORC、Cdc6、Cdt1',I,9,w='600'))
    o.append(t(8,144,'→ S 期不可能再裝新的 helicase',M,8.5))
    return ''.join(o)

@fig('ch25-25.4-4','真核的零件幾乎都能對回 E. coli')
def _():
    o=[]
    pairs=[('Pol ε','leading','Pol III',A),('Pol δ','lagging','Pol III',A),
           ('PCNA','sliding clamp','β subunit',G),('RFC','clamp loader','τ₃δδ′',G),
           ('Pol α/Primase','做 primer','DnaG',M),('RNase H + FEN1','移除 primer','Pol I',M)]
    o.append(t(10,14,'真核',I,8.5,w='600'))
    o.append(t(104,14,'做什麼',M,8.5))
    o.append(t(236,14,'E. coli',I,8.5,anchor='end',w='600'))
    o.append(f'<line x1="8" y1="18" x2="236" y2="18" stroke="{L}" stroke-width="1"/>')
    for i,(eu,job,pro,col) in enumerate(pairs):
        y=34+i*20
        o.append(t(10,y,eu,col,9,w='600'))
        o.append(t(104,y,job,M,8))
        o.append(t(236,y,pro,I,9,anchor='end'))
        o.append(f'<line x1="86" y1="{y-3}" x2="98" y2="{y-3}" stroke="{M}" stroke-width="1" stroke-opacity=".5"/>')
        if i<5: o.append(f'<line x1="8" y1="{y+6}" x2="236" y2="{y+6}" stroke="{L}" stroke-width="0.7"/>')
    return ''.join(o)

@fig('ch25-25.4-5','Telomerase 自備 RNA 模板,把 GGTTAG 接在 3′ 端')
def _():
    o=[]
    o.append(f'<line x1="8" y1="42" x2="110" y2="42" stroke="{M}" stroke-width="2.4"/>')
    o.append(f'<line x1="8" y1="50" x2="78" y2="50" stroke="{M}" stroke-width="2.4"/>')
    o.append(t(8,34,"3′ 突出端",M,8.5))
    o.append(f'<line x1="110" y1="42" x2="140" y2="42" stroke="{A}" stroke-width="2.6"/>')
    o.append(arrow(136,42,152,42,A,1.4))
    o.append(f'<rect x="92" y="54" width="58" height="12" rx="3" fill="{P}" stroke="{G}" stroke-width="1.3"/>')
    o.append(t(121,63,"5′-CUAACCCUAA",G,7,anchor='middle',mono=True))
    o.append(f'<rect x="92" y="72" width="58" height="30" rx="8" fill="{GS}" stroke="{G}" stroke-width="1.6"/>')
    o.append(t(121,86,'telomerase',G,8.5,anchor='middle',w='600'))
    o.append(t(121,97,'RNP 反轉錄酶',M,7,anchor='middle'))
    o.append(tag(126,42,158,24,"新股 5′-GGTTAG",A,size=9,sub="接在 3′ 端"))
    o.append(tag(121,58,158,78,'內建 RNA 模板',G,size=9,sub='不需要外來模板'))
    o.append(t(8,122,'作用:防止染色體越複製越短',I,9,w='600'))
    o.append(t(8,136,'並重建 3′ 突出端(供 T loop 使用)',M,8.5))
    o.append(t(8,148,'體細胞幾乎沒有活性',M,8.5))
    return ''.join(o)

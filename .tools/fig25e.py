# -*- coding: utf-8 -*-
"""Ch25 25.3 卡片標註圖(後半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.3-4','Clamp loader 結合 3 個 ATP 撐開 β clamp,水解後關上')
def _():
    o=[]
    # 開
    o.append(f'<path d="M 38 20 A 22 22 0 1 0 38 64" fill="none" stroke="{A}" stroke-width="4"/>')
    o.append(t(34,14,'開',A,8.5,anchor='middle',w='600'))
    for i in range(3):
        o.append(f'<circle cx="{14+i*13}" cy="78" r="6" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
        o.append(t(14+i*13,81,'A',B,7,anchor='middle',w='600'))
    o.append(t(8,96,'3 ATP',B,8.5,w='600'))
    o.append(arrow(62,42,88,42,M,1.4))
    o.append(t(75,34,'水解',M,8,anchor='middle'))
    # 關
    o.append(f'<circle cx="118" cy="42" r="22" fill="none" stroke="{A}" stroke-width="4"/>')
    o.append(f'<line x1="118" y1="14" x2="118" y2="70" stroke="{M}" stroke-width="2.4"/>')
    o.append(t(118,14,'關',A,8.5,anchor='middle',w='600'))
    o.append(tag(40,42,146,24,'β clamp 被撐開',A,size=9.5,sub='clamp loader 撐開它'))
    o.append(tag(118,64,146,76,'關上環住 DNA',A,size=9.5,sub='在接合處關上'))
    o.append(t(8,124,'速度不是酵素變快,',M,9))
    o.append(t(8,138,'是聚合酶不再掉落(processivity)',I,9,w='600'))
    return ''.join(o)

@fig('ch25-25.3-5','移除 RNA primer:原核靠 Pol I,真核靠 RNase H + FEN1')
def _():
    o=[]
    for r,(lab,col) in enumerate((('原核',A),('真核',G))):
        y=26+r*52
        o.append(t(8,y-10,lab,col,9.5,w='600'))
        o.append(ds(8,124,y,M))
        o.append(f'<rect x="48" y="{y-5}" width="22" height="9" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(arrow(44,26,78,26,A,1.3))
    o.append(f'<path d="M 48 78 l 0 -8" stroke="{G}" stroke-width="1.3"/>')
    o.append(f'<path d="M 70 78 l 0 -8" stroke="{G}" stroke-width="1.3"/>')
    o.append(tag(62,21,142,20,'Pol I nick translation',A,size=9,sub="用 5′→3′ exo 一邊切一邊補"))
    o.append(tag(59,73,142,66,'RNase H + FEN1',G,size=9,sub='先切 RNA,再切掉 5′ 瓣'))
    o.append(t(8,114,'ligase 把 AMP 接到 nick 的 5′-磷酸',M,8.5))
    o.append(f'<rect x="8" y="122" width="100" height="18" rx="9" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(58,135,'原核 NAD⁺ → AMP + NMN',A,7.5,anchor='middle',w='600'))
    o.append(f'<rect x="116" y="122" width="100" height="18" rx="9" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(t(166,135,'真核 ATP → AMP + PPi',G,7.5,anchor='middle',w='600'))
    return ''.join(o)

@fig('ch25-25.3-6','Tus–Ter 單向擋叉、topo IV 解 catenane、SeqA 擋住再起始')
def _():
    o=[]
    o.append(ring(40,40,28,M,2.2,False))
    o.append(f'<rect x="34" y="8" width="13" height="8" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(f'<rect x="34" y="64" width="13" height="8" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(arrow(22,58,30,66,A,1.2)); o.append(arrow(58,58,50,66,A,1.2))
    o.append(tag(47,68,100,26,'Tus–Ter',B,size=9.5,sub='只擋單一方向'))
    o.append(f'<circle cx="38" cy="112" r="16" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<circle cx="62" cy="112" r="16" fill="none" stroke="{A}" stroke-width="2.2"/>')
    o.append(tag(62,96,100,96,'catenane',A,size=9.5,sub='要 topo IV 才分得開'))
    o.append(f'<line x1="8" y1="138" x2="92" y2="138" stroke="{M}" stroke-width="2"/>')
    o.append(f'<line x1="8" y1="144" x2="92" y2="144" stroke="{M}" stroke-width="2" stroke-opacity=".5"/>')
    for x in (24,52,80):
        o.append(f'<circle cx="{x}" cy="138" r="3" fill="{G}"/>')
    o.append(t(100,134,'Dam 甲基化 GATC',G,9,w='600'))
    o.append(t(100,146,'新股沒甲基 → SeqA 鎖住 oriC',M,8.5))
    return ''.join(o)

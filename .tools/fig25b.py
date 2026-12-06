# -*- coding: utf-8 -*-
"""Ch25 25.2 卡片標註圖(前半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.2-0','Endonuclease 切內部,exonuclease 從末端;兩個方向各有分工')
def _():
    o=[]
    o.append(t(8,16,'endonuclease',A,9.5,w='600'))
    o.append(ds(8,112,28,M))
    o.append(f'<line x1="58" y1="20" x2="58" y2="41" stroke="{A}" stroke-width="1.6" stroke-dasharray="3 2"/>')
    o.append(f'<circle cx="58" cy="18" r="3.4" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(tag(58,33,128,28,'切分子內部',A,size=9.5,sub='限制酶屬於這一類'))
    o.append(t(8,66,'exonuclease',G,9.5,w='600'))
    o.append(ds(8,112,78,M))
    o.append(arrow(16,92,34,92,G,1.3)); o.append(arrow(104,92,86,92,B,1.3))
    o.append(t(8,104,"3′ 端",M,8.5)); o.append(t(92,104,"5′ 端",M,8.5))
    o.append(tag(34,92,128,70,"3′→5′ exo",G,size=9.5,sub='校對(proofreading)'))
    o.append(tag(86,92,128,112,"5′→3′ exo",B,size=9.5,sub='移除 primer 與修復'))
    o.append(t(8,134,'方向名稱指的是',M,8.5))
    o.append(t(8,146,'「從哪一端往哪邊啃」',I,9,w='600'))
    return ''.join(o)

@fig('ch25-25.2-1','聚合酶像一隻手:palm 催化、fingers 配對、thumb 固定')
def _():
    o=[]
    # 手掌:U 形
    o.append(f'<path d="M 22 44 L 22 86 Q 22 110 52 110 L 96 110 Q 118 110 118 86 L 118 50" '
             f'fill="{AS}" stroke="{A}" stroke-width="2" stroke-linejoin="round"/>')
    o.append(f'<rect x="12" y="40" width="20" height="40" rx="9" fill="{P}" stroke="{A}" stroke-width="1.8"/>')
    o.append(f'<rect x="108" y="40" width="20" height="40" rx="9" fill="{P}" stroke="{A}" stroke-width="1.8"/>')
    # DNA 穿過掌心
    o.append(f'<line x1="36" y1="92" x2="104" y2="92" stroke="{M}" stroke-width="2.4"/>')
    o.append(f'<line x1="36" y1="97" x2="80" y2="97" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<circle cx="84" cy="97" r="3.6" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
    o.append(f'<circle cx="70" cy="76" r="5" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(tag(70,76,148,22,'palm',A,sub='催化中心'))
    o.append(tag(118,56,148,58,'fingers',A,sub='促進正確配對'))
    o.append(tag(22,56,148,96,'thumb',A,sub='固定 primer:template'))
    o.append(tag(84,97,148,130,"primer 的 3′-OH",G,size=9,sub='被延長的那一端'))
    return ''.join(o)

@fig('ch25-25.2-2','聚合酶只要兩樣:template 與提供自由 3′-OH 的 primer')
def _():
    o=[]
    o.append(t(8,16,'可以:',M,9))
    o.append(f'<line x1="8" y1="38" x2="104" y2="38" stroke="{M}" stroke-width="2.4"/>')
    o.append(f'<line x1="8" y1="46" x2="52" y2="46" stroke="{G}" stroke-width="2.4"/>')
    o.append(f'<circle cx="55" cy="46" r="4.4" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(arrow(62,46,84,46,A,1.4))
    o.append(tag(80,38,132,24,'template',M,size=9.5,sub='依 Watson–Crick 配對'))
    o.append(tag(55,50,132,62,"primer 的 3′-OH",G,size=9.5,sub='DNA 或 RNA 都行'))
    o.append(t(8,92,'不行:',M,9))
    o.append(f'<line x1="8" y1="112" x2="104" y2="112" stroke="{M}" stroke-width="2.4"/>')
    o.append(cross(56,112,6,B))
    o.append(tag(70,112,132,112,'沒有 primer',B,size=9.5,sub='就無法起始'))
    o.append(t(8,142,'複製時的 primer 多數是 RNA',I,9,w='600'))
    return ''.join(o)

@fig('ch25-25.2-3','保守 Asp 抓住兩個 Mg²⁺:一個活化 3′-OH、一個固定 dNTP')
def _():
    o=[]
    o.append(f'<path d="M 10 110 Q 10 26 62 26 Q 114 26 114 110" fill="none" stroke="{L}" stroke-width="10"/>')
    o.append(t(8,34,'活性位',M,8.5))
    for cx,cy in ((44,52),(80,52)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="{P}" stroke="{B}" stroke-width="1.4"/>')
        o.append(t(cx,55.5,'Asp',B,7,anchor='middle',w='600'))
    o.append(f'<circle cx="46" cy="76" r="9" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(46,79.5,'Mg',B,7.5,anchor='middle',w='600'))
    o.append(f'<circle cx="80" cy="76" r="9" fill="{BS}" stroke="{B}" stroke-width="1.5"/>')
    o.append(t(80,79.5,'Mg',B,7.5,anchor='middle',w='600'))
    o.append(f'<circle cx="30" cy="98" r="4.4" fill="{GS}" stroke="{G}" stroke-width="1.4"/>')
    o.append(t(8,112,"3′-OH",G,8.5,w='600'))
    o.append(f'<rect x="88" y="92" width="26" height="14" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(101,102,'dNTP',A,7.5,anchor='middle',w='600'))
    o.append(f'<line x1="36" y1="94" x2="42" y2="84" stroke="{G}" stroke-width="1" stroke-opacity=".7"/>')
    o.append(f'<line x1="88" y1="94" x2="83" y2="84" stroke="{A}" stroke-width="1" stroke-opacity=".7"/>')
    o.append(tag(46,68,130,24,'上面那個 Mg²⁺',B,size=9.5,sub="活化 3′-OH 的親核性"))
    o.append(tag(84,70,130,70,'下面那個 Mg²⁺',B,size=9.5,sub='固定 dNTP、穩定離去基'))
    o.append(tag(44,44,130,118,'保守 Asp 殘基',I,size=9.5,sub='負責抓住兩個 Mg²⁺'))
    return ''.join(o)

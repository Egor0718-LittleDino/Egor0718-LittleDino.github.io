# -*- coding: utf-8 -*-
"""Ch25 25.1 卡片標註圖:圖在右、關鍵詞標在圖上、拉線對應。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.1-0','三個 R 共用同一種化學:磷酸雙酯鍵的斷裂與生成')
def _():
    o=[]
    # Replication
    o.append(ds(8,74,22,M)); o.append(ds(8,56,34,A,5,2.0,.55))
    o.append(arrow(58,36,74,36,A,1.3))
    o.append(tag(74,24,146,24,'Replication',A,sub='複製'))
    # Recombination
    o.append(f'<path d="M 8 64 L 42 64 L 74 78" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<path d="M 8 78 L 42 78 L 74 64" fill="none" stroke="{G}" stroke-width="2.2"/>')
    o.append(f'<circle cx="42" cy="71" r="4" fill="{P}" stroke="{G}" stroke-width="1.4"/>')
    o.append(tag(74,71,146,70,'Recombination',G,sub='重組'))
    # Repair
    o.append(ds(8,74,112,M))
    o.append(f'<rect x="34" y="106" width="12" height="13" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(cross(40,100,3.6,B))
    o.append(tag(74,114,146,114,'Repair',B,sub='修復'))
    o.append(t(8,134,'共同點:都在切斷與接回磷酸雙酯鍵',I,9.5,w='600'))
    o.append(t(8,146,'機制都是親核攻擊',M,9))
    return ''.join(o)

@fig('ch25-25.1-1','複製的四大規則')
def _():
    o=[]
    # 1 semiconservative
    o.append(f'<line x1="12" y1="26" x2="54" y2="26" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="12" y1="31" x2="54" y2="31" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<line x1="70" y1="26" x2="112" y2="26" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<line x1="70" y1="31" x2="112" y2="31" stroke="{M}" stroke-width="2.2"/>')
    o.append(t(62,52,'semiconservative',A,9.5,anchor='middle',w='600'))
    o.append(t(62,66,'舊股 + 新股',M,8.5,anchor='middle'))
    # 2 bidirectional
    o.append(f'<circle cx="190" cy="27" r="19" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<path d="M 178 12 A 19 19 0 0 1 202 12" fill="none" stroke="{A}" stroke-width="2.6"/>')
    o.append(arrow(177,13,170,21,A,1.3)); o.append(arrow(203,13,210,21,A,1.3))
    o.append(f'<circle cx="190" cy="8" r="3" fill="{B}"/>')
    o.append(t(190,52,'origin 雙向',A,9.5,anchor='middle',w='600'))
    o.append(t(190,66,'從同一點往兩邊',M,8.5,anchor='middle'))
    # 3 5'->3'
    o.append(ds(12,112,98,M))
    o.append(arrow(16,112,104,112,A,2.0))
    o.append(t(10,126,"5′",M,9)); o.append(t(104,126,"3′",M,9))
    o.append(t(62,142,'一律 5′→3′',A,9.5,anchor='middle',w='600'))
    # 4 semi-discontinuous
    o.append(f'<line x1="140" y1="96" x2="238" y2="96" stroke="{A}" stroke-width="2.2"/>')
    for a in (140,172,206):
        o.append(f'<line x1="{a}" y1="112" x2="{a+26}" y2="112" stroke="{A}" stroke-width="2.2"/>')
    o.append(t(189,142,'semi-discontinuous',A,9.5,anchor='middle',w='600'))
    o.append(t(189,126,'一股連續、一股分段',M,8.5,anchor='middle'))
    return ''.join(o)

@fig('ch25-25.1-2','Meselson–Stahl:要看第二代才分得出半保留')
def _():
    o=[]
    TUBE=[(16,'親代'),(56,'第一代'),(96,'第二代')]
    for x,lab in TUBE:
        o.append(f'<rect x="{x}" y="18" width="26" height="100" rx="6" fill="{P}" stroke="{L}" stroke-width="1.2"/>')
        o.append(t(x+13,132,lab,M,8.5,anchor='middle'))
    def band(x,y,col,fill):
        return f'<rect x="{x+2}" y="{y}" width="22" height="8" rx="2" fill="{fill}" stroke="{col}" stroke-width="1.2"/>'
    o.append(band(16,96,M,'var(--surface)'))        # heavy
    o.append(band(56,66,A,AS))                      # hybrid
    o.append(band(96,66,A,AS))                      # hybrid
    o.append(band(96,36,G,GS))                      # light
    o.append(t(6,30,'輕',M,8)); o.append(t(6,116,'重',M,8))
    o.append(tag(120,40,146,42,'hybrid + light',G,sub='= 半保留'))
    o.append(tag(80,70,146,96,'只有 hybrid',A,sub='排除 conservative'))
    o.append(t(8,148,'全 hybrid 才是 dispersive(已排除)',M,8.5))
    return ''.join(o)

@fig('ch25-25.1-3','Origin:A=T rich 先解開,兩個複製叉反向前進')
def _():
    o=[]
    cx,cy,r=62,72,46
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{M}" stroke-width="2.4"/>')
    # bubble
    o.append(f'<path d="M {cx-30} {cy-35} A 34 34 0 0 1 {cx+30} {cy-35}" fill="none" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<path d="M {cx-30} {cy-35} A 24 24 0 0 0 {cx+30} {cy-35}" fill="none" stroke="{A}" stroke-width="2.2"/>')
    o.append(f'<rect x="{cx-13}" y="{cy-54}" width="26" height="9" rx="3" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(t(cx,cy-57,'A=T',B,8,anchor='middle',w='600'))
    o.append(arrow(cx-26,cy-30,cx-38,cy-18,A,1.4))
    o.append(arrow(cx+26,cy-30,cx+38,cy-18,A,1.4))
    o.append(tag(cx,cy-45,146,26,'origin',B,sub='A=T rich,最好解開'))
    o.append(tag(cx-38,cy-18,146,74,'replication fork',A,sub='兩個,方向相反'))
    o.append(t(146,118,'電顯下看到的是',M,8.5))
    o.append(t(146,130,'denaturation bubble',I,9.5,w='600'))
    return ''.join(o)

@fig('ch25-25.1-4','3′-OH 攻擊 α 磷酸;PPi 水解成 2 Pi 把反應推向合成')
def _():
    o=[]
    o.append(f'<line x1="8" y1="40" x2="62" y2="40" stroke="{M}" stroke-width="2.2"/>')
    for i in range(3):
        o.append(f'<rect x="{10+i*18}" y="33" width="14" height="14" rx="3" fill="{P}" stroke="{M}" stroke-width="1"/>')
    o.append(f'<circle cx="64" cy="40" r="5" fill="{GS}" stroke="{G}" stroke-width="1.5"/>')
    o.append(t(8,24,'primer',M,9))
    o.append(f'<rect x="92" y="30" width="26" height="20" rx="4" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(105,44,'dNTP',A,8.5,anchor='middle',w='600'))
    for j,(nm,col,fl) in enumerate((('α',A,AS),('β',M,P),('γ',M,P))):
        px=128+j*20
        o.append(f'<circle cx="{px}" cy="40" r="8.5" fill="{fl}" stroke="{col}" stroke-width="1.3"/>')
        o.append(t(px,43.5,nm,col,8.5,anchor='middle',w='600'))
    o.append(f'<path d="M 68 48 Q 96 68 124 48" fill="none" stroke="{G}" stroke-width="1.5"/>')
    o.append(arrow(118,52,126,46,G,1.4))
    o.append(tag(64,36,10,16,"3′-OH",G,sub='親核基'))
    o.append(tag(128,32,150,16,'α 磷酸',A,sub='被攻擊的位置'))
    o.append(t(176,74,'PPi',M,10,w='600'))
    o.append(arrow(196,70,214,70,A,1.4))
    o.append(t(216,74,'2 Pi',A,10,w='600'))
    o.append(t(8,100,'pyrophosphatase 把 PPi 拿掉',I,9.5,w='600'))
    o.append(t(8,114,'→ 平衡被拉向合成,反應不可逆',M,9))
    o.append(t(8,134,'每接一個核苷酸',M,9))
    o.append(t(8,146,'淨耗兩個高能磷酸鍵',A,9.5,w='600'))
    return ''.join(o)

@fig('ch25-25.1-5','Leading 連續、lagging 做成 Okazaki fragment')
def _():
    o=[]
    APEX=100
    o.append(f'<path d="M {APEX+18} 60 Q {APEX} 60 {APEX-10} 34 L 8 34" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<path d="M {APEX+18} 68 Q {APEX} 68 {APEX-10} 94 L 8 94" fill="none" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="{APEX+18}" y1="60" x2="140" y2="60" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<line x1="{APEX+18}" y1="68" x2="140" y2="68" stroke="{M}" stroke-width="2.2"/>')
    o.append(t(8,28,"3′",M,8.5)); o.append(t(8,108,"5′",M,8.5))
    # leading:連續,朝複製叉
    o.append(f'<rect x="8" y="42" width="10" height="8" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(f'<line x1="19" y1="46" x2="76" y2="46" stroke="{A}" stroke-width="2.4"/>')
    o.append(arrow(74,46,88,46,A,1.6))
    # lagging:三段,primer 在每段右端(5′ 端)
    for a_ in (14,42,70):
        o.append(f'<line x1="{a_}" y1="82" x2="{a_+20}" y2="82" stroke="{A}" stroke-width="2.4"/>')
        o.append(f'<rect x="{a_+21}" y="78" width="8" height="8" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.2"/>')
    o.append(arrow(44,70,26,70,M,1.2))
    o.append(t(48,74,'往左合成',M,8))
    o.append(tag(88,46,150,34,'leading',A,sub='連續,朝複製叉'))
    o.append(tag(80,82,146,82,'Okazaki fragment',A,size=9.5,sub='lagging 股,一段段'))
    o.append(tag(95,82,150,122,'RNA primer',G,size=9.5,sub="在每段的 5′ 端"))
    o.append(t(8,142,'聚合酶沒有 3′→5′ 版本,只好倒著做',M,9))
    return ''.join(o)

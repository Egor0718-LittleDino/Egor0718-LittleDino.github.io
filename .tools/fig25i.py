# -*- coding: utf-8 -*-
"""Ch25 25.5 卡片標註圖(後半)。"""
import sys; sys.path.insert(0,'/home/claude/dgm')
from cardfig import *

@fig('ch25-25.5-5','BER 四步:glycosylase → AP endonuclease → Pol I → ligase')
def _():
    o=[]
    steps=[('① glycosylase','切 N-糖苷鍵,拔掉壞鹼基',G),
           ('② AP endonuclease','切 AP site 的 5′ 側',A),
           ('③ DNA pol I','補上缺的核苷酸',M),
           ('④ DNA ligase','封掉 nick',G)]
    for i,(nm,job,col) in enumerate(steps):
        y=22+i*26
        o.append(f'<rect x="8" y="{y-14}" width="104" height="22" rx="5" '
                 f'fill="{GS if col==G else (AS if col==A else P)}" stroke="{col}" stroke-width="1.2"/>')
        o.append(t(14,y-4,nm,col,8.5,w='600'))
        o.append(t(118,y-4,job,M,8))
        if i<3: o.append(arrow(60,y+9,60,y+13,M,1.1))
    o.append(f'<line x1="8" y1="128" x2="112" y2="128" stroke="{M}" stroke-width="2.2"/>')
    o.append(f'<rect x="52" y="120" width="14" height="10" rx="2" fill="{P}" stroke="{B}" stroke-width="1.3" stroke-dasharray="2 2"/>')
    o.append(tag(59,120,118,124,'AP site',B,size=9,sub='糖與磷酸還在,只缺鹼基'))
    return ''.join(o)

@fig('ch25-25.5-6','ABC excinuclease:UvrA/B 掃描,UvrC 兩側各切一刀')
def _():
    o=[]
    o.append(ds(8,150,48,M))
    o.append(f'<path d="M 64 42 l 8 -8 l 8 8 l 8 -8" fill="none" stroke="{B}" stroke-width="2.2"/>')
    o.append(t(72,28,'扭曲',B,8,anchor='middle'))
    for x in (54,98):
        o.append(f'<line x1="{x}" y1="40" x2="{x}" y2="62" stroke="{A}" stroke-width="1.6" stroke-dasharray="3 2"/>')
    o.append(f'<path d="M 54 70 L 98 70" stroke="{A}" stroke-width="1.2"/>')
    o.append(f'<path d="M 54 66 L 54 74 M 98 66 L 98 74" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(76,84,'12–13 bases',A,8,anchor='middle',mono=True))
    o.append(tag(72,40,164,20,'UvrA + UvrB',M,size=9,sub='掃描找扭曲'))
    o.append(tag(98,52,164,62,'UvrC 兩側各切一刀',A,size=8.5,sub='UvrD 把片段拉掉'))
    o.append(f'<rect x="8" y="100" width="100" height="18" rx="9" fill="{AS}" stroke="{A}" stroke-width="1.2"/>')
    o.append(t(58,113,'E. coli 切下 13-mer',A,8,anchor='middle',w='600'))
    o.append(f'<rect x="116" y="100" width="100" height="18" rx="9" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(166,113,'人類切下 29-mer',B,8,anchor='middle',w='600'))
    o.append(t(8,136,'底物:CPD、6-4 photoproduct、',M,8.5))
    o.append(t(8,148,'benzo[a]pyrene 等大型加成物',M,8.5))
    return ''.join(o)

@fig('ch25-25.5-7','GG-NER 與 TC-NER;XPA~XPG 壞掉造成 xeroderma pigmentosum')
def _():
    o=[]
    o.append(t(8,16,'GG-NER',A,9,w='600'))
    o.append(ds(8,110,32,M))
    o.append(f'<rect x="52" y="24" width="12" height="12" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(f'<circle cx="80" cy="22" r="7" fill="{AS}" stroke="{A}" stroke-width="1.3"/>')
    o.append(t(80,25,'XPC',A,6,anchor='middle',w='600'))
    o.append(t(8,56,'TC-NER',G,9,w='600'))
    o.append(ds(8,110,72,M))
    o.append(f'<rect x="52" y="64" width="12" height="12" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(f'<path d="M 74 64 l 16 0 l 6 8 l -6 8 l -16 0 z" fill="{GS}" stroke="{G}" stroke-width="1.3"/>')
    o.append(t(83,75,'RNA pol',G,5.5,anchor='middle',w='600'))
    o.append(tag(80,15,144,18,'XPC 偵測扭曲',A,size=9,sub='全基因體都掃'))
    o.append(tag(96,64,144,60,'卡住的 RNA pol',G,size=9,sub='只在轉錄中的基因'))
    dis=[('XPA~XPG','xeroderma pigmentosum',B),('XPB、XPD','trichothiodystrophy',M),('CSA、CSB',"Cockayne's syndrome",M)]
    for i,(g,d,col) in enumerate(dis):
        y=104+i*16
        o.append(t(8,y,g,col,8.5,w='600'))
        o.append(t(66,y,d,M,8.5))
    o.append(t(8,146,'XP 曬太陽後皮膚癌風險高 >1,000 倍',B,8.5,w='600'))
    return ''.join(o)

@fig('ch25-25.5-8','Direct repair:photolyase、自殺酵素 alkyltransferase、AlkB')
def _():
    o=[]
    rows=[('photolyase','pyrimidine dimer','用可見光直接拆開',G),
          ('O⁶-MeG\nalkyltransferase','O⁶-methylguanine','烷基接到自己的 Cys',B),
          ('AlkB','1-MeA、3-MeC','α-KG–Fe²⁺ 氧化去甲基',A)]
    for i,(nm,sub,how,col) in enumerate(rows):
        y=20+i*42
        o.append(f'<rect x="8" y="{y-12}" width="78" height="32" rx="6" '
                 f'fill="{GS if col==G else (BS if col==B else AS)}" stroke="{col}" stroke-width="1.3"/>')
        for k,ln in enumerate(nm.split('\n')):
            o.append(t(47,y+(0 if len(nm.split('\n'))==1 else -4)+k*10,ln,col,7.5,anchor='middle',w='600'))
        o.append(t(94,y-2,sub,I,8.5,w='600'))
        o.append(t(94,y+9,how,M,8))
    o.append(t(8,140,'共同點:不切除任何核苷酸,原地把鹼基改回來',I,8.5,w='600'))
    return ''.join(o)

@fig('ch25-25.5-9','TLS:Pol IV/V 沒有校對,錯誤率約 1/1,000')
def _():
    o=[]
    o.append(ds(8,150,34,M))
    o.append(f'<rect x="70" y="26" width="16" height="12" rx="2" fill="{BS}" stroke="{B}" stroke-width="1.3"/>')
    o.append(f'<ellipse cx="46" cy="34" rx="14" ry="11" fill="{AS}" stroke="{A}" stroke-width="1.4"/>')
    o.append(t(46,37,'III',A,7.5,anchor='middle',w='600'))
    o.append(cross(46,16,4,B))
    o.append(arrow(100,34,122,34,M,1.3))
    o.append(f'<ellipse cx="146" cy="34" rx="16" ry="12" fill="{BS}" stroke="{B}" stroke-width="1.4"/>')
    o.append(t(146,37,'IV / V',B,7.5,anchor='middle',w='600'))
    o.append(t(111,26,'β clamp 換手',M,7.5,anchor='middle'))
    o.append(tag(60,34,176,62,'Pol III 卡住',A,size=9,sub='過不去損傷'))
    o.append(tag(146,46,176,98,'Pol IV / Pol V',B,size=9,sub='硬做過去'))
    o.append(t(8,80,'為什麼會錯:',I,9,w='600'))
    o.append(t(8,94,'① 沒有 3′→5′ exonuclease(不能校對)',M,8.5))
    o.append(t(8,108,'② 活性位較寬鬆,塞得下受損鹼基',M,8.5))
    o.append(f'<rect x="8" y="116" width="112" height="16" rx="8" fill="{BS}" stroke="{B}" stroke-width="1.2"/>')
    o.append(t(64,128,'錯誤率約 1/1,000',B,8,anchor='middle',w='600'))
    o.append(t(8,146,'E. coli 走 SOS:UmuD′₂C·RecA = Pol V',M,8.5))
    return ''.join(o)

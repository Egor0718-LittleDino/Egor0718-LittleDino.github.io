# -*- coding: utf-8 -*-
from cardfig import *

@fig('ch24-24.1-4','線性染色體三元件:centromere、telomere、origin')
def _():
    o=f'<line x1="56" y1="75" x2="8" y2="75" stroke="{A}" stroke-width="1.2" stroke-dasharray="4 3"/>'
    o+=f'<path d="M 4 66 L 12 75 L 4 84" fill="none" stroke="{A}" stroke-width="1.4"/>'
    o+=t(8,62,'紡錘絲',A,8.5)
    o+=chromatid_x(60,75,50)
    for x,y in ((46,25),(74,25),(46,125),(74,125)):
        o+=f'<circle cx="{x}" cy="{y}" r="5" fill="{G}"/>'
    for x,y in ((51,48),(69,104),(69,48),(51,104)):
        o+=f'<circle cx="{x}" cy="{y}" r="3.6" fill="{P}" stroke="{I}" stroke-width="1.4"/>'
    o+=f'<circle cx="60" cy="75" r="7" fill="{A}"/>'
    o+=tag(79,25,128,22,'telomere',G,sub='TTAGGG · telomerase 補')
    o+=tag(67,75,128,70,'centromere',A,sub='接紡錘絲')
    o+=tag(72,104,128,112,'origin',I,sub='複製起點(多個)')
    o+=f'<rect x="126" y="130" width="108" height="16" rx="4" fill="{BS}"/>'
    o+=cross(136,138,4)+t(146,142,'primer 不是元件',B,9.5,w='600')
    return o

@fig('ch24-24.1-0','基因:編碼最終產物的全部 DNA')
def _():
    o=ds(8,150,34)
    o+=f'<rect x="34" y="29" width="96" height="15" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o+=t(82,22,'1,050 bp',A,9.5,'middle',mono=True)
    o+=arrow(82,50,82,84,M)+t(88,70,'× 1/3',M,8.5)
    for k in range(10):
        o+=f'<circle cx="{40+k*9.5}" cy="98" r="4.4" fill="{GS}" stroke="{G}" stroke-width="1.3"/>'
    o+=t(82,120,'350 aa',G,9.5,'middle',mono=True)
    o+=tag(130,36,160,40,'基因',A,sub='全部編碼 DNA')
    o+=tag(130,98,160,96,'polypeptide',G,sub='或功能性 RNA')
    o+=t(8,142,'包含 exon、intron 與調控序列',M,8.5)
    return o

@fig('ch24-24.1-1','基因體大小:E. coli、plasmid、mtDNA、人類')
def _():
    o=ring(40,40,24)
    o+=ring(78,18,8,A,1.8,False)+f'<path d="M 78 10 A 8 8 0 0 1 86 18" fill="none" stroke="{B}" stroke-width="3.4"/>'
    o+=ring(100,74,11,G,1.8,False)
    o+=chromatid_x(52,116,22,M,6)
    o+=t(68,122,'×46',M,9,mono=True)
    o+=tag(86,15,146,12,'plasmid',A,sub='β-lactamase 抗藥')
    o+=tag(64,42,146,46,'E. coli',I,sub='環狀 4.6 Mb · 1.7 mm')
    o+=tag(111,74,146,80,'mtDNA',G,sub='16,569 bp · 環狀')
    o+=t(146,104,'蛋白 >95% 核編碼',M,8.5)
    o+=tag(66,112,146,124,'人類',I,sub='46 條 · 約 2 m')
    return o

@fig('ch24-24.1-2','Intron 與 exon:exon 只佔 1.5%')
def _():
    o=t(8,14,'真核基因',M,9)
    o+=f'<line x1="8" y1="38" x2="150" y2="38" stroke="{M}" stroke-width="1.6"/>'
    for x,w in ((10,18),(56,14),(104,26)):
        o+=f'<rect x="{x}" y="30" width="{w}" height="16" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.6"/>'
    o+=tag(130,34,160,30,'exon',A,sub='只佔 1.5%')
    o+=tag(42,38,30,64,'intron(剪掉)',M,'start',9.5)
    o+=t(8,82,'細菌基因',M,9)
    o+=f'<rect x="10" y="88" width="140" height="13" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o+=t(160,98,'很少有 intron',I,9.5)
    o+=t(8,124,'histone 基因',M,9)
    o+=f'<rect x="10" y="130" width="100" height="13" rx="2" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    o+=t(160,140,'沒有 intron',B,9.5,w='600')
    return o

@fig('ch24-24.1-3','重複序列:satellite DNA 位於 centromere 與 telomere')
def _():
    o=chromatid_x(48,72,48,M,8)
    for y in range(66,80,3):
        o+=f'<line x1="40" y1="{y}" x2="56" y2="{y}" stroke="{A}" stroke-width="1.6"/>'
    for x,y in ((34,24),(62,24),(34,120),(62,120)):
        o+=f'<rect x="{x-5}" y="{y-5}" width="10" height="10" rx="2" fill="{GS}" stroke="{G}" stroke-width="1.4"/>'
    o+=tag(56,72,118,60,'centromere',A,sub='satellite 集中')
    o+=tag(67,24,118,22,'telomere',G,sub='TTAGGG 重複')
    o+=t(118,104,'satellite DNA',I,10,w='600')
    for k in range(8):
        o+=f'<rect x="{118+k*14}" y="112" width="12" height="11" rx="2" fill="{[AS,GS][k%2]}" stroke="{[A,G][k%2]}" stroke-width="1.1"/>'
    o+=f'<path d="M 118 128 v 4 h 12 v -4" fill="none" stroke="{M}" stroke-width="1"/>'
    o+=t(118,143,'單位 <10 bp · 約 3%',M,9)
    return o

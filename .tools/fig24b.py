# -*- coding: utf-8 -*-
from cardfig import *

def coil(x1, x2, y, n, amp, col, w=2):
    pts=[]
    for i in range(0,201):
        x=x1+(x2-x1)*i/200
        pts.append(f'{x:.1f} {y+amp*math.sin(2*math.pi*n*i/200):.1f}')
    return f'<path d="M {" L ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}"/>'

@fig('ch24-24.2-0','聚合酶前方正超螺旋、後方負超螺旋')
def _():
    o=coil(8,92,70,2.2,10,B)+coil(148,232,70,7,10,A)
    o+=f'<ellipse cx="120" cy="70" rx="22" ry="17" fill="{GS}" stroke="{G}" stroke-width="1.6"/>'
    o+=arrow(130,96,166,96,G)+t(120,74,'聚合酶',G,9,'middle',w='600')
    o+=tag(50,60,8,22,'後方:負超螺旋',B,'start',size=10)
    o+=tag(190,60,232,22,'前方:正超螺旋',A,'end',size=10)
    o+=t(8,128,'細胞 DNA 整體是 underwound',I,10,w='600')
    o+=t(8,144,'(負超螺旋 = 少繞的圈)',M,9)
    return o

@fig('ch24-24.2-1','Lk、ΔLk 與 σ 的計算')
def _():
    o=''
    for i,(s_,c) in enumerate((('Lk₀ = bp ÷ 10.5',I),('ΔLk = Lk − Lk₀',I),('σ = ΔLk ÷ Lk₀',A))):
        y=12+i*24
        o+=f'<rect x="8" y="{y}" width="134" height="18" rx="4" fill="{AS if c==A else "var(--bg)"}" stroke="{c if c==A else L}" stroke-width="1.2"/>'
        o+=t(16,y+13,s_,c,10,mono=True)
        if i<2: o+=arrow(75,y+18,75,y+24,M,1.1)
    L0,R0,yy=16,226,112
    o+=f'<line x1="{L0}" y1="{yy}" x2="{R0}" y2="{yy}" stroke="{M}" stroke-width="1.4"/>'
    def X(v): return L0+(v+0.10)/0.15*(R0-L0)
    o+=f'<rect x="{X(-0.07):.1f}" y="{yy-7}" width="{X(-0.05)-X(-0.07):.1f}" height="14" rx="3" fill="{AS}" stroke="{A}" stroke-width="1.4"/>'
    for v in (-0.10,-0.07,-0.05,0,0.05):
        o+=f'<line x1="{X(v):.1f}" y1="{yy-4}" x2="{X(v):.1f}" y2="{yy+4}" stroke="{M}" stroke-width="1.2"/>'
        o+=t(X(v),yy+18,f'{v:+.2f}'.replace('+0.00','0'),M,8,'middle',mono=True)
    o+=tag(X(-0.06),yy-7,150,40,'細胞 σ',A,sub='−0.05 ~ −0.07')
    o+=tag(X(0),yy,X(0)+6,yy-24,'鬆弛',M,'start',9)
    o+=t(8,146,'σ < 0 ⇔ Lk < Lk₀ ⇔ 負超螺旋',B,9.5,w='600')
    return o

@fig('ch24-24.2-2','只有切斷再接回才改變 Lk')
def _():
    o=''
    # nicked ring
    o+=ring(36,52,22)+f'<rect x="31" y="27" width="10" height="9" fill="{P}"/>'+cross(36,31,4)
    o+=t(36,92,'nick',B,10,'middle',w='600')+t(36,106,'Lk 無定義',B,9,'middle')
    # nucleosome-bound ring
    o+=ring(120,52,22)+bead(120,30,8)
    o+=t(120,92,'結合 nucleosome',I,9.5,'middle',w='600')+t(120,106,'Lk 不變',G,9,'middle')
    # heated ring with bubble
    o+=ring(204,52,22)
    o+=f'<path d="M 190 35 Q 204 18 218 35" fill="none" stroke="{B}" stroke-width="2"/>'
    o+=f'<path d="M 193 39 Q 204 50 215 39" fill="none" stroke="{B}" stroke-width="2"/>'
    o+=t(204,92,'加熱變性',I,9.5,'middle',w='600')+t(204,106,'Lk 不變',G,9,'middle')
    o+=f'<rect x="8" y="122" width="224" height="22" rx="5" fill="{AS}"/>'
    o+=t(120,137,'改變 Lk = 切斷磷酸雙酯鍵 + 再接回',A,10,'middle',w='600')
    return o

@fig('ch24-24.2-3','Underwinding 促成 cruciform 與 Z-DNA')
def _():
    o=ds(8,70,74)+ds(110,140,74)+ds(176,232,74)
    o+=f'<path d="M 70 74 V 50 A 10 10 0 0 1 90 42 A 10 10 0 0 1 110 50 V 74" fill="none" stroke="{A}" stroke-width="2"/>'
    o+=f'<path d="M 70 79 V 102 A 10 10 0 0 0 90 110 A 10 10 0 0 0 110 102 V 79" fill="none" stroke="{M}" stroke-width="2"/>'
    zz='M 140 74 '+' '.join(f'L {140+k*4.5} {74+(-1)**k*5}' for k in range(1,9))
    o+=f'<path d="{zz}" fill="none" stroke="{B}" stroke-width="2"/>'
    o+=f'<path d="{zz.replace(" 74 "," 79 ",1)}" fill="none" stroke="{B}" stroke-width="1.6" stroke-opacity=".55" transform="translate(0,5)"/>'
    o+=tag(90,42,30,16,'cruciform',A,'start',sub='palindrome 擠出')
    o+=tag(158,70,176,30,'短段 Z-DNA',B,'start')
    o+=t(8,138,'負超螺旋的張力 → 局部改成這兩種結構',M,9)
    return o

@fig('ch24-24.2-4','Topoisomerase type I 與 type II')
def _():
    o=t(8,14,'Type I',I,11,w='700')
    o+=f'<line x1="8" y1="34" x2="52" y2="34" stroke="{M}" stroke-width="2.2"/><line x1="62" y1="34" x2="110" y2="34" stroke="{M}" stroke-width="2.2"/>'
    o+=f'<line x1="8" y1="40" x2="110" y2="40" stroke="{M}" stroke-width="2.2" stroke-opacity=".55"/>'
    o+=f'<circle cx="57" cy="27" r="4" fill="{G}"/>'
    o+=tag(57,27,74,16,'Tyr 共價中間物',G,'start',9)
    o+=t(8,60,'切 1 股 · Lk ±1 · 不用 ATP',A,9.5,w='600')
    o+=t(8,84,'Type II',I,11,w='700')
    o+=f'<line x1="8" y1="104" x2="50" y2="104" stroke="{M}" stroke-width="2.2"/><line x1="70" y1="104" x2="110" y2="104" stroke="{M}" stroke-width="2.2"/>'
    o+=f'<line x1="8" y1="110" x2="50" y2="110" stroke="{M}" stroke-width="2.2" stroke-opacity=".55"/><line x1="70" y1="110" x2="110" y2="110" stroke="{M}" stroke-width="2.2" stroke-opacity=".55"/>'
    o+=f'<line x1="57" y1="88" x2="57" y2="126" stroke="{A}" stroke-width="2.2"/><line x1="63" y1="88" x2="63" y2="126" stroke="{A}" stroke-width="2.2" stroke-opacity=".55"/>'
    o+=tag(63,96,74,88,'另一段雙股穿過',A,'start',9)
    o+=t(8,142,'切 2 股 · Lk ±2 · 用 ATP',A,9.5,w='600')
    o+=f'<line x1="128" y1="8" x2="128" y2="146" stroke="{L}" stroke-width="1"/>'
    o+=t(138,20,'細菌',I,10,w='700')
    o+=t(138,40,'topo I',M,9.5)+t(232,40,'Lk ↑',G,9.5,'end',mono=True)
    o+=t(138,58,'gyrase',M,9.5)+t(232,58,'Lk ↓',B,9.5,'end',mono=True)
    o+=t(138,72,'ATP 引入負超螺旋',M,8.5)
    o+=t(138,92,'topo IV',M,9.5)+t(138,106,'decatenation',M,8.5)
    o+=t(138,132,'真核',I,10,w='700')+t(138,146,'只會鬆弛',B,9.5)
    return o

@fig('ch24-24.2-5','Topoisomerase 抑制劑擋在哪一步')
def _():
    o=''
    # enzyme cycle: cut -> (ATP) -> rejoin
    for x,s_,c in ((10,'切斷',M),(90,'ATP',G),(170,'接合',A)):
        o+=f'<rect x="{x}" y="18" width="60" height="22" rx="11" fill="var(--bg)" stroke="{c}" stroke-width="1.5"/>'
        o+=t(x+30,33,s_,c,10,'middle',w='600')
    o+=arrow(70,29,88,29,M)+arrow(150,29,168,29,M)
    def block(x,label,sub,col,y):
        r=f'<line x1="{x}" y1="42" x2="{x}" y2="{y-12}" stroke="{col}" stroke-width="1.4"/>'
        r+=f'<line x1="{x-6}" y1="42" x2="{x+6}" y2="42" stroke="{col}" stroke-width="2.6"/>'
        return r+t(x,y,label,col,9.5,'middle',w='600')+t(x,y+12,sub,M,8.5,'middle')
    o+=block(200,'quinolone','細菌',B,64)
    o+=block(120,'coumarin','細菌',B,64)
    o+=f'<line x1="8" y1="92" x2="232" y2="92" stroke="{L}" stroke-width="1"/>'
    o+=t(8,110,'人類 topo I',I,9.5,w='600')+t(232,110,'irinotecan、topotecan',A,9.5,'end')
    o+=t(8,130,'人類 topo II',I,9.5,w='600')+t(232,130,'doxorubicin、etoposide',A,9.5,'end')
    o+=t(8,146,'→ 抗癌',M,8.5)
    return o

@fig('ch24-24.2-6','Plectonemic 與 solenoidal 超螺旋')
def _():
    o=''
    pts=[]
    for i in range(121):
        th=i/120*2*math.pi*3
        x=20+i*0.75; o_=7*math.sin(th)
        pts.append((x,52+o_,52-o_))
    o+='<path d="M '+' L '.join(f'{x:.1f} {a:.1f}' for x,a,b in pts)+f'" fill="none" stroke="{M}" stroke-width="2"/>'
    o+='<path d="M '+' L '.join(f'{x:.1f} {b:.1f}' for x,a,b in pts)+f'" fill="none" stroke="{M}" stroke-width="2" stroke-opacity=".6"/>'
    o+=t(65,82,'plectonemic',I,10,'middle',w='700')
    o+=t(65,96,'伸展 · 右旋',M,9,'middle')
    sol=[]
    for i in range(241):
        th=i/240*2*math.pi*5
        sol.append(f'{140+i*0.36+7*math.cos(th):.1f} {52+16*math.sin(th):.1f}')
    for k in range(5):
        o+=f'<circle cx="{146+k*17}" cy="52" r="6.5" fill="{AS}" stroke="none"/>'
    o+='<path d="M '+' L '.join(sol)+f'" fill="none" stroke="{A}" stroke-width="2"/>'
    o+=t(182,82,'solenoidal',A,10,'middle',w='700')
    o+=t(182,96,'緊密 · 左旋',M,9,'middle')
    o+=f'<rect x="126" y="106" width="110" height="20" rx="5" fill="{AS}"/>'
    o+=t(181,120,'細胞內壓縮的主力',A,9.5,'middle',w='600')
    o+=t(8,140,'試管中游離的負超螺旋 DNA 多為左邊這種',M,8.5)
    return o

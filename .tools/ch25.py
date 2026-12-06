# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/home/claude/dgm')
from lib import *
import math

def badge(x,y,n,col=ACC,r=10):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{PAPER}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ACCS if col==ACC else PAPER}" stroke="{col}" stroke-width="1.4"/>'
            f'<text x="{x}" y="{y+3.6}" fill="{col}" font-size="10" font-weight="700" '
            f'text-anchor="middle" font-family="{MONO}">{n}</text>')

def wave(x1,x2,y,amp=3.2,per=16,col=MUT,sw=2.0,phase=0.0):
    pts=[]
    n=max(8,int((x2-x1)/6))
    for i in range(n+1):
        x=x1+(x2-x1)*i/n
        pts.append(f'{x:.1f} {y+amp*math.sin(2*math.pi*(x-x1)/per+phase):.1f}')
    return f'<path d="M {" L ".join(pts)}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>'

def tick(x,y,txt,col=MUT,size=8.5):
    return label(x,y,txt,col,size,anchor='middle',mono=True)

# ================================================== D1 複製叉全景
def d_fork():
    S='c25-fork'; W,H=1080,480
    o=[head(S,'一個複製叉上有七種蛋白,各做一件事',
        '從右側未解開的親代雙股到左側已封口的子股,依序是 gyrase、helicase、SSB、primase、Pol III、Pol I、ligase。',W,H)]
    o.append(eyebrow(28,22,'25.3 延長階段'))
    o.append(label(28+textw('25.3 延長階段',8.5,True)+16,22,
        '圖上的編號對應下方七張卡;複製叉往右前進,lagging 股則往左合成',MUT,10.5))
    APEX=742; RIGHT=1040; LEFT=96
    yU,yL=108,252           # 兩條模板股
    yLe,yLa=146,214         # 新合成的 leading / lagging 股
    ROW=184                 # 酵素方塊的中心線(叉內帶)
    # 未解開的親代雙股
    o.append(hline(APEX+30,RIGHT,174,MUT,None,None,2.4))
    o.append(hline(APEX+30,RIGHT,186,MUT,None,None,2.4))
    o.append(slabel(RIGHT,168,'親代雙股',MUT,8.5,'end'))
    # 叉形
    o.append(f'<path d="M {APEX+30} 174 Q {APEX} 174 {APEX-24} {yU} L {LEFT} {yU}" '
             f'fill="none" stroke="{MUT}" stroke-width="2.4"/>')
    o.append(f'<path d="M {APEX+30} 186 Q {APEX} 186 {APEX-24} {yL} L {LEFT} {yL}" '
             f'fill="none" stroke="{MUT}" stroke-width="2.4"/>')
    o.append(slabel(LEFT-6,yU+4,"3′",MUT,9,'end')); o.append(slabel(LEFT-6,yL+4,"5′",MUT,9,'end'))
    o.append(label(LEFT+6,yU-12,'模板股(leading 用):3′ → 5′',MUT,9))
    o.append(label(LEFT+6,yL+24,'模板股(lagging 用):5′ → 3′',MUT,9))
    # ---- leading 新股:連續,往複製叉方向長
    o.append(f'<rect x="{LEFT+4}" y="{yLe-6}" width="22" height="12" rx="3" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.3"/>')
    o.append(slabel(LEFT+32,yLe-10,'唯一的 RNA primer',GOOD,8.5))
    o.append(wave(LEFT+26,640,yLe,2.6,14,ACC,2.2))
    o.append(hline(640,666,yLe,ACC,S+'-ac',None,2.2))
    o.append(alabel(380,yLe,'連續合成 5′→3′,方向與複製叉相同',ACC,8.5,above=False))
    # leading 的 Pol III + β clamp
    o.append(f'<circle cx="690" cy="{yLe}" r="13" fill="none" stroke="{ACC}" stroke-width="2.6" stroke-opacity=".5"/>')
    o.append(f'<rect x="664" y="112" width="52" height="20" rx="4" fill="{ACCS}" stroke="{ACC}" stroke-width="1.5"/>')
    o.append(label(690,126,'Pol III',ACC,9.5,anchor='middle',weight='600'))
    o.append(badge(690,94,'5',ACC))
    # ---- lagging 新股:四段,右邊最新;primer 在每段的右端(5′ 端)
    frags=[(150,280,'已封口'),(300,450,'Pol I 在換 primer'),(500,650,'Pol III 延長中')]
    for a_,b_,st in frags:
        o.append(wave(a_,b_,yLa,2.6,14,ACC,2.2))
        o.append(tick((a_+b_)/2,yLa+26,st,MUT,8.5))
    for px in (452,652):     # 待移除 / 剛用過的 RNA primer
        o.append(f'<rect x="{px}" y="{yLa-6}" width="20" height="12" rx="3" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.3"/>')
    o.append(f'<rect x="688" y="{yLa-6}" width="22" height="12" rx="3" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.6"/>')
    o.append(slabel(684,yLa+26,'剛下 primer',GOOD,8.5,'end'))
    o.append(f'<line x1="290" y1="{yLa-9}" x2="290" y2="{yLa+9}" stroke="{GOOD}" stroke-width="1.8"/>')
    o.append(alabel(180,yLa,'← 往左合成',MUT,8.5))
    # ---- 酵素方塊(叉內帶)
    def ebox(cx,txt,col,fill):
        return (f'<rect x="{cx-26}" y="{ROW-10}" width="52" height="20" rx="4" fill="{fill}" stroke="{col}" stroke-width="1.5"/>'
                + label(cx,ROW+4,txt,col,9.5,anchor='middle',weight='600'))
    o.append(ebox(280,'ligase',GOOD,GOODS)); o.append(badge(238,ROW,'7',GOOD))
    o.append(ebox(448,'Pol I',INK,PAPER2)); o.append(badge(406,ROW,'6',MUT))
    o.append(ebox(520,'Pol III',ACC,ACCS))
    o.append(f'<circle cx="502" cy="{yLa}" r="13" fill="none" stroke="{ACC}" stroke-width="2.6" stroke-opacity=".5"/>')
    o.append(ebox(700,'DnaG',GOOD,GOODS)); o.append(badge(655,ROW,'4',GOOD))
    # ---- DnaB helicase
    o.append(f'<circle cx="{APEX+8}" cy="180" r="24" fill="{ACCS}" stroke="{ACC}" stroke-width="1.8"/>')
    o.append(f'<circle cx="{APEX+8}" cy="180" r="9" fill="{PAPER}" stroke="{ACC}" stroke-width="1.2"/>')
    o.append(badge(APEX+8,130,'2',ACC))
    # ---- gyrase
    o.append(f'<circle cx="930" cy="180" r="19" fill="{PAPER}" stroke="{BAD}" stroke-width="1.6"/>')
    o.append(f'<path d="M 915 180 a 15 7.5 0 0 1 30 0 a 15 7.5 0 0 1 -30 0" fill="none" stroke="{BAD}" stroke-width="1.3"/>')
    o.append(badge(930,142,'1',BAD))
    o.append(slabel(930,224,'前方正超螺旋',BAD,8.5,'middle'))
    # ---- SSB
    for cx,cy in ((668,252),(690,252),(712,251)):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="7.5" fill="{PAPER2}" stroke="{MUT}" stroke-width="1.2"/>')
    o.append(badge(636,252,'3',MUT))
    # ---- 下方七張卡
    cy0=312; cw,gap,chh=140,8,88
    cards=[('1','DNA gyrase','topo II','鬆掉複製叉前方\n被擠出的正超螺旋',BAD),
           ('2','DnaB helicase','六聚體','沿 lagging 模板前進,\n把雙股拆開',ACC),
           ('3','SSB','×4 / 叉','蓋住單股,防止\n黏回與被降解',MUT),
           ('4','Primase (DnaG)','RNA pol','做 RNA primer;leading\n只要一個,lagging 每段都要',GOOD),
           ('5','Pol III holoenzyme','+ β clamp','主力合成;一套做 leading,\n另兩套在 lagging 輪替',ACC),
           ('6','DNA pol I','nick translation','用 5′→3′ exo 換掉 RNA\nprimer,同時補上 DNA',MUT),
           ('7','DNA ligase','NAD⁺','封掉最後的 nick\n(真核用 ATP)',GOOD)]
    for i,(n,nm,tag,desc,col) in enumerate(cards):
        x=28+i*(cw+gap)
        o.append(f'<rect x="{x}" y="{cy0}" width="{cw}" height="{chh}" rx="7" fill="{PAPER}" stroke="{col}" stroke-opacity=".55" stroke-width="1.1"/>')
        o.append(badge(x+16,cy0+18,n,col,9))
        o.append(label(x+30,cy0+22,nm,INK,10.5,weight='600'))
        o.append(label(x+30,cy0+35,tag,MUT,8.5,mono=True))
        for j,ln in enumerate(desc.split('\n')):
            o.append(label(x+10,cy0+55+j*13,ln,MUT,9))
    fy=cy0+chh+26
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+22,'怎麼用',ACC,10.5,weight='600'))
    o.append(label(104,fy+22,'由右往左就是時間順序:先拆開(1–3)、下 primer(4)、抄(5)、換掉 primer(6)、封口(7)。'
        '注意 lagging 股的每個 primer 都在片段的右端(5′ 端),所以合成方向是離開複製叉的。真核把 6 換成 RNase H + FEN1。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ================================================== D2 合成化學
def d_chem():
    S='c25-chem'; W,H=1080,396
    o=[head(S,'為什麼只能 5′→3′:反應是 primer 的 3′-OH 去攻擊',
        'Primer 的 3′-OH 以 SN2 攻擊進來 dNTP 的 α 磷酸,放出 PPi;PPi 再被水解成 2 Pi 使反應不可逆。',W,H)]
    o.append(eyebrow(28,22,'25.1 合成化學'))
    o.append(label(28+textw('25.1 合成化學',8.5,True)+16,22,
        '這一個化學限制,推出了整章四大規則裡的三條',MUT,10.5))
    # --- panel A:親核攻擊
    ax,ay=28,52
    o.append(f'<rect x="{ax}" y="{ay}" width="500" height="206" rx="8" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
    o.append(eyebrow(ax+16,ay+22,'A · 親核攻擊'))
    # primer 鏈
    o.append(hline(ax+40,ax+220,ay+92,MUT,None,None,2.4))
    for i in range(3):
        cx=ax+70+i*48
        o.append(f'<rect x="{cx-18}" y="{ay+80}" width="36" height="24" rx="4" fill="{PAPER2}" stroke="{MUT}" stroke-width="1"/>')
    o.append(label(ax+40,ay+76,'primer(已合成的股)',MUT,9))
    o.append(f'<circle cx="{ax+222}" cy="{ay+92}" r="6" fill="{GOODS}" stroke="{GOOD}" stroke-width="1.6"/>')
    o.append(slabel(ax+232,ay+84,"3′-OH 親核基",GOOD,9))
    # 進來的 dNTP
    o.append(f'<rect x="{ax+300}" y="{ay+72}" width="40" height="40" rx="5" fill="{ACCS}" stroke="{ACC}" stroke-width="1.5"/>')
    o.append(label(ax+320,ay+96,'dNTP',ACC,9.5,anchor='middle',weight='600'))
    for j,(nm,col) in enumerate((('α',ACC),('β',MUT),('γ',MUT))):
        cx=ax+354+j*30
        o.append(f'<circle cx="{cx}" cy="{ay+92}" r="11" fill="{ACCS if nm=="α" else PAPER2}" stroke="{col}" stroke-width="1.4"/>')
        o.append(label(cx,ay+96,nm,col,9.5,anchor='middle',weight='600'))
    o.append(slabel(ax+354,ay+70,'α 磷酸 = 被攻擊的位置',ACC,8.5,'middle'))
    # 攻擊箭頭
    o.append(f'<path d="M {ax+230} {ay+104} Q {ax+292} {ay+136} {ax+350} {ay+104}" fill="none" '
             f'stroke="{GOOD}" stroke-width="1.6" marker-end="url({"#"+S}-g)"/>')
    o.append(alabel(ax+290,ay+140,'SN2',GOOD,8.5,above=False))
    # 離去基
    o.append(f'<path d="M {ax+400} {ay+78} Q {ax+430} {ay+54} {ax+452} {ay+58}" fill="none" '
             f'stroke="{MUT}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url({"#"+S}-a)"/>')
    o.append(slabel(ax+454,ay+54,'PPi 離去',MUT,8.5))
    # 兩個 Mg
    for k,(yy,txt) in enumerate(((ay+140,'上:活化 3′-OH'),(ay+166,'下:固定 dNTP'))):
        o.append(f'<circle cx="{ax+322}" cy="{yy}" r="8" fill="{BADS}" stroke="{BAD}" stroke-width="1.3"/>')
        o.append(label(ax+322,yy+3.4,'Mg',BAD,7.5,anchor='middle',weight='600'))
        o.append(label(ax+338,yy+4,txt,MUT,9))
    o.append(slabel(ax+40,ay+190,'保守 Asp 殘基抓住兩個 Mg²⁺',BAD,8.5))
    # --- panel B:能量帳
    bx=552
    o.append(f'<rect x="{bx}" y="{ay}" width="500" height="206" rx="8" fill="{PAPER}" stroke="{LINE}" stroke-width="1"/>')
    o.append(eyebrow(bx+16,ay+22,'B · 能量怎麼算'))
    o.append(label(bx+16,ay+58,'XTP + (XMP)ₙ  →  (XMP)ₙ₊₁ + PPi',INK,13.5,weight='600'))
    o.append(label(bx+16,ay+84,'PPi  —— pyrophosphatase →  2 Pi',ACC,12.5,weight='600'))
    o.append(callout(bx+24,ay+118,['第二步把 PPi 拿掉,平衡被拉向合成,',
                                   '所以每接一個核苷酸實際消耗',
                                   '兩個高能磷酸鍵。'],w=None,col=ACC,size=10.5))
    o.append(slabel(bx+16,ay+190,'細胞內 PPi 濃度極低 → 逆反應(pyrophosphorolysis)不會發生',MUT,8.5))
    # --- panel C:推論
    cy=272
    o.append(hline(28,W-28,cy-10,INK,None,None,.8))
    o.append(eyebrow(28,cy+8,'C · 一個限制推出三條規則'))
    steps=[('被延長的只有 3′ 端','所以新股一律 5′→3′'),
           ('兩股反平行','所以一股的模板必然是 5′→3′'),
           ('聚合酶沒有反向版本','所以那一股只能切成 Okazaki fragment')]
    sw_=316
    for i,(a,b) in enumerate(steps):
        x=28+i*(sw_+22)
        o.append(f'<rect x="{x}" y="{cy+18}" width="{sw_}" height="56" rx="7" '
                 f'fill="{ACCS if i==2 else PAPER2}" stroke="{ACC if i==2 else LINE}" stroke-width="{1.4 if i==2 else 1}"/>')
        o.append(label(x+14,cy+40,a,INK,11,weight='600'))
        o.append(label(x+14,cy+58,b,ACC if i==2 else MUT,10))
        if i<2:
            o.append(hline(x+sw_+2,x+sw_+18,cy+46,MUT,S+'-a'))
    o.append(TAIL); return ''.join(o)

# ================================================== D3 保真度三層
def d_fid():
    S='c25-fid'; W,H=1080,416
    o=[head(S,'準確度是三層疊出來的,速度是另一回事',
        '鹼基配對幾何、3′→5′ 校對、複製後的 mismatch repair 依序把錯誤率從 10⁻⁴ 壓到 10⁻¹⁰;processivity 另由 clamp 負責。',W,H)]
    o.append(eyebrow(28,22,'25.2 保真度'))
    o.append(label(28+textw('25.2 保真度',8.5,True)+16,22,
        '考題只會問兩件事:哪一層做什麼、校對是哪個方向',MUT,10.5))
    rows=[('①','鹼基配對幾何','只有正確配對的幾何形狀\n才擺得進活性位','聚合酶的 fingers 結構域','1/10⁴ ~ 10⁵','p.18',False),
          ('②','3′→5′ exonuclease 校對','配錯的 3′ 端擺不穩,被移進\nexo 活性位切掉','E. coli 是 Pol III 的 ε 次單元','1/10⁶ ~ 10⁸','p.19',True),
          ('③','Mismatch repair','複製完再掃一遍;靠 Dam/GATC\n半甲基化分辨新舊股','MutS / MutL / MutH(見 25.5)','1/10⁹ ~ 10¹⁰','修 p.11',False)]
    x0,y0,rh=28,54,84; bw=714
    for i,(n,nm,how,who,err,pg,foc) in enumerate(rows):
        yy=y0+i*rh; xx=x0+i*22
        o.append(f'<rect x="{xx}" y="{yy}" width="{bw-i*22}" height="{rh-10}" rx="7" '
                 f'fill="{ACCS if foc else PAPER}" stroke="{ACC if foc else LINE}" stroke-width="{1.6 if foc else 1}"/>')
        o.append(badge(xx+22,yy+24,n,ACC if foc else MUT,11))
        o.append(label(xx+42,yy+28,nm,ACC if foc else INK,12.5,weight='600'))
        o.append(label(xx+42,yy+46,how.split('\n')[0],MUT,9.5))
        o.append(label(xx+42,yy+60,how.split('\n')[1],MUT,9.5))
        o.append(label(xx+bw-i*22-14,yy+28,who,MUT,9.5,anchor='end'))
        o.append(slabel(xx+bw-i*22-14,yy+62,pg,MUT,8.5,'end'))
        # 錯誤率刻度
        ex=792
        o.append(f'<rect x="{ex}" y="{yy+8}" width="196" height="26" rx="5" '
                 f'fill="{ACCS if foc else PAPER2}" stroke="{ACC if foc else MUT}" stroke-width="1.2"/>')
        o.append(label(ex+98,yy+26,err,ACC if foc else INK,12,anchor='middle',weight='600',mono=True))
        if i<2:
            o.append(vline(ex+98,yy+36,yy+rh-2,MUT,S+'-a',None,1.2))
            o.append(alabel(ex+98,yy+rh-4,['× 100','× 1,000'][i],MUT,8.5))
    # 右側:速度是另一條線
    sy=y0+3*rh+6
    o.append(hline(28,W-28,sy-4,INK,None,None,.8))
    o.append(eyebrow(28,sy+16,'別混在一起'))
    o.append(f'<rect x="28" y="{sy+26}" width="500" height="54" rx="7" fill="{PAPER2}" stroke="{LINE}" stroke-width="1"/>')
    o.append(label(44,sy+48,'準(fidelity)= 上面這三層',INK,11.5,weight='600'))
    o.append(label(44,sy+66,'每一層都在「把錯的挑掉」,與酵素跑多快無關',MUT,10))
    o.append(f'<rect x="552" y="{sy+26}" width="500" height="54" rx="7" fill="{ACCS}" stroke="{ACC}" stroke-width="1.4"/>')
    o.append(label(568,sy+48,'快(processivity)= clamp 的功勞',ACC,11.5,weight='600'))
    o.append(label(568,sy+66,'Core 單獨只有 10 nt/s;裝上 β clamp 後約 1,000 nt/s — 因為不再掉落',MUT,10))
    o.append(TAIL); return ''.join(o)

# ================================================== D4 三階段與真核對應
def d_stage():
    S='c25-stage'; W,H=1080,466
    o=[head(S,'三個階段各有專用零件;真核多了一層時間管制',
        '原核的 initiation、elongation、termination 各需要不同的蛋白;真核把起始拆成 G1 licensing 與 S 期 activation。',W,H)]
    o.append(eyebrow(28,22,'25.3 + 25.4'))
    o.append(label(28+textw('25.3 + 25.4',8.5,True)+16,22,
        '上排是 E. coli 的三階段,下排是真核多出來的管制',MUT,10.5))
    # ---- 上排:E. coli 三階段
    y0=52; bh=168; bw=332; gap=22
    stages=[('Initiation','起始 — 只做一次',
             ['oriC(245 bp)','DUE:三段 13 bp,A=T rich','R 位點:五段 9 bp 抓 DnaA',
              '8 個 DnaA·ATP → open complex','IHF 折彎 DNA','DnaC 把 DnaB 套上兩股'],ACC),
            ('Elongation','延長 — 穩定循環',
             ['DnaB 解開雙股','DnaG 做 RNA primer','SSB 蓋住單股',
              'gyrase 鬆掉前方正超螺旋','Pol III + β clamp 合成','Pol I 換 primer、ligase 封口'],MUT),
            ('Termination','終止 — 另一組零件',
             ['Ter 區:TerA–TerJ,各約 20 bp','Tus 結合 Ter,只擋單一方向',
              '一個週期只有一組生效','topo IV 解開 catenane',
              'Dam 甲基化 GATC 的腺嘌呤','SeqA 鎖住半甲基化的 oriC'],BAD)]
    for i,(en,zh,items,col) in enumerate(stages):
        x=28+i*(bw+gap)
        o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="{bh}" rx="8" fill="{PAPER}" '
                 f'stroke="{col}" stroke-width="1.5"/>')
        o.append(f'<rect x="{x}" y="{y0}" width="{bw}" height="30" rx="8" fill="{ACCS if col==ACC else (BADS if col==BAD else PAPER2)}"/>')
        o.append(label(x+14,y0+20,en,col,12,weight='600'))
        o.append(label(x+14+textw(en,12)+12,y0+20,zh,MUT,10))
        for j,it in enumerate(items):
            yy=y0+50+j*20
            o.append(f'<circle cx="{x+20}" cy="{yy-4}" r="2.4" fill="{col}"/>')
            o.append(label(x+30,yy,it,INK if j in (0,3) else MUT,10))
        if i<2:
            o.append(hline(x+bw+2,x+bw+18,y0+bh/2,MUT,S+'-a'))
    # ---- 下排:真核多出來的管制
    y1=y0+bh+40
    o.append(hline(28,W-28,y1-16,INK,None,None,.8))
    o.append(eyebrow(28,y1+2,'真核把「起始」拆成兩個互斥的時間窗'))
    ew,eg=238,16
    euk=[('G1 · licensing','低 CDK 才准裝',['ORC 認出 replicator','→ 招來 Cdc6 與 Cdt1','→ 裝上兩個 Mcm2-7','= pre-RC'],ACC),
         ('S · activation','高 CDK 才准開',['CDK + DDK 活化','DDK 活化 Mcm2-7','CDK 磷酸化 Sld2 / Sld3','→ 招來 GINS 與 Cdc45'],GOOD),
         ('S · 形成 replisome','CMG 上工',['Cdc45 + Mcm2-7 + GINS = CMG','+ Dpb11 → Pol ε 進場','再加 Pol α/Primase、Pol δ'],GOOD),
         ('同時被鎖住','所以只開一次',['高 CDK 抑制 ORC、Cdc6、Cdt1','S 期不可能再裝新 helicase','↔ E. coli 用 SeqA 達到同一目的'],BAD)]
    for i,(t,sub,items,col) in enumerate(euk):
        x=28+i*(ew+eg)
        o.append(f'<rect x="{x}" y="{y1+14}" width="{ew}" height="118" rx="8" fill="{PAPER}" '
                 f'stroke="{col}" stroke-opacity=".6" stroke-width="1.2"/>')
        o.append(label(x+14,y1+36,t,col,11,weight='600'))
        o.append(label(x+14,y1+51,sub,MUT,9,mono=True))
        for j,it in enumerate(items):
            o.append(label(x+14,y1+70+j*16,it,MUT,9.5))
        if i<3:
            o.append(hline(x+ew+1,x+ew+16,y1+73,MUT,S+'-a'))
    o.append(TAIL); return ''.join(o)

# ================================================== D5 修復決策樹
def d_rep():
    S='c25-rep'; W,H=1080,528
    o=[head(S,'修復不是五種做法,是按損傷型態分流',
        '鹼基沒壞只是配錯走 MMR;單一鹼基變質走 BER;一整段扭曲走 NER;能原地改的走 direct repair;來不及修就用 TLS。',W,H)]
    o.append(eyebrow(28,22,'25.5 決策樹'))
    o.append(label(28+textw('25.5 決策樹',8.5,True)+16,22,
        '先看損傷長什麼樣,再決定用哪一套;每條路壞掉都對應一個疾病',MUT,10.5))
    # 根
    rx,rw=28,210; ry=116; rh=88
    o.append(box(rx,ry,rw,rh,'出現一個損傷',['先問:它長什麼樣?'],tag='判斷',
                 fill=ACCS,stroke=ACC,sw=1.8,nsize=12.5,ssize=9.5))
    rows=[('鹼基都是正常的,\n只是配錯了','MMR','Mismatch repair',
           ['MutS 認扭曲 → MutL 連接','MutH 切未甲基化那股','UvrD 解旋 → exo 切 → Pol III 補'],
           'Dam/GATC 半甲基化分新舊股','MMR 壞 → HNPCC / Lynch',ACC),
          ('單一個鹼基變質\n(uracil、烷化鹼基)','BER','Base-excision repair',
           ['glycosylase 切 N-糖苷鍵 → AP site','AP endonuclease 切 5′ 側','Pol I 補 → ligase 封'],
           '只換掉一個核苷酸','UNG、hSMUG1、TDG、MBD4',GOOD),
          ('一整段被扭曲\n(CPD、大型加成物)','NER','Nucleotide-excision repair',
           ['UvrA + UvrB 掃描 → UvrC 兩側各切一刀','UvrD 拉掉片段 → Pol I/II 補 → ligase'],
           'E. coli 13-mer / 人類 29-mer','XPA~XPG 壞 → XP;CS 壞 → Cockayne',BAD),
          ('小修飾,可以原地改掉','Direct','Direct repair',
           ['photolyase 用光拆開 pyrimidine dimer','O⁶-MeG alkyltransferase(自殺酵素)','AlkB:α-KG–Fe²⁺ 氧化去甲基'],
           '不切除任何核苷酸','表現量高 → 對烷化劑有抗性',MUT),
          ('複製叉已經卡住,\n來不及修','TLS','Translesion synthesis',
           ['E. coli:SOS → Pol IV、Pol V','人類:Pol η 在 T–T dimer 對面插兩個 A'],
           '沒有校對,錯誤率約 1/1,000','代價是留下突變',BAD)]
    y0=62; rhh=80
    SPINE=252
    cx1,cw1=272,224      # 損傷描述
    cx2,cw2=512,124      # 系統名
    cx3,cw3=652,400      # 步驟
    for i,(dmg,tag,full,steps,key,dis,col) in enumerate(rows):
        yy=y0+i*rhh
        o.append(hline(SPINE,cx1-4,yy+rhh/2-6,MUT,S+'-a'))
        o.append(f'<rect x="{cx1}" y="{yy+6}" width="{cw1}" height="{rhh-18}" rx="6" '
                 f'fill="{PAPER2}" stroke="{LINE}" stroke-width="1"/>')
        for j,ln in enumerate(dmg.split('\n')):
            o.append(label(cx1+12,yy+30+j*15,ln,INK,10.5))
        o.append(hline(cx1+cw1+2,cx2-4,yy+rhh/2-6,MUT,S+'-a'))
        o.append(f'<rect x="{cx2}" y="{yy+6}" width="{cw2}" height="{rhh-18}" rx="6" '
                 f'fill="{ACCS if col==ACC else (BADS if col==BAD else (GOODS if col==GOOD else PAPER))}" '
                 f'stroke="{col}" stroke-width="1.5"/>')
        o.append(label(cx2+cw2/2,yy+32,tag,col,13,anchor='middle',weight='600'))
        o.append(label(cx2+cw2/2,yy+48,full.split()[0],MUT,8.5,anchor='middle',mono=True))
        for j,st in enumerate(steps):
            o.append(label(cx3,yy+24+j*15,st,MUT,9.5))
        o.append(slabel(W-28,yy+24,key,col,8.5,'end'))
        o.append(slabel(W-28,yy+40,dis,MUT,8.5,'end'))
        if i:
            o.append(hline(cx1,W-28,yy+2,INK,None,None,.6))
    o.append(hline(rx+rw,SPINE,ry+rh/2,MUT,None,None,1.3))
    o.append(vline(SPINE,y0+rhh/2-6,y0+4*rhh+rhh/2-6,MUT,None,None,1.3))
    fy=y0+5*rhh+22
    o.append(hline(28,W-28,fy,INK,None,None,.8))
    o.append(label(28,fy+22,'怎麼用',ACC,10.5,weight='600'))
    o.append(label(104,fy+22,'考題幾乎都從左欄給你一個損傷,問你用哪一套、哪個酵素先動作。'
        '記住三個「第一步」:MMR 是 MutS 認扭曲、BER 是 glycosylase 拔鹼基、NER 是 UvrA/B 掃描。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

FIGS=[('fork','一個複製叉上的七種蛋白','全章最該先看懂的一張。由右往左就是時間順序,下方七張卡對應圖上的編號。',d_fork,True),
      ('chem','為什麼只能 5′→3′','一個化學限制(3′-OH 去攻擊)推出了四大規則裡的三條。',d_chem,True),
      ('fid','準確度三層與速度的來源','「準」和「快」是兩件分開解決的事 —— 這是最常被混在一起的考點。',d_fid,True),
      ('stage','三階段的專用零件與真核的時間管制','上排背階段、下排背時間窗。真核的零件幾乎都能對回 E. coli。',d_stage,True),
      ('rep','五大修復系統的分流','從損傷型態出發,而不是從系統名稱出發 —— 這樣才答得出考題。',d_rep,True)]

def figures():
    from lib import figure
    return {k: figure('c25-'+k, cap, note, fn(), wide) for k,cap,note,fn,wide in FIGS}

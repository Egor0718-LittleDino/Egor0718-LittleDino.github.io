# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/home/claude/dgm')
from lib import *
from helix import helix, hand_arrow
from common import trail

P="′"

# ============================================================ D1 核苷酸解剖
def d_anatomy():
    S='c8-nt'; W,H=720,292
    o=[head(S,'核苷酸的三個部件與兩個鍵',
        '磷酸接在五碳糖的 5 號碳、鹼基以 N-糖苷鍵接在 1 號碳;2 號碳有沒有 OH 決定這是 RNA 還是 DNA。',W,H)]
    o.append(eyebrow(32,22,'8.1 組成'))
    o.append(label(32+textw('8.1 組成',8.5,True)+16,22,'三個部件、兩個鍵,考題只問接在哪個碳',MUT,10.5))
    y,bh=44,88
    xs=[(36,160),(280,160),(524,160)]
    # bonds (drawn before boxes)
    for k,(lab,acc) in enumerate([('磷酸酯鍵',False),('N-糖苷鍵',True)]):
        x1=xs[k][0]+xs[k][1]; x2=xs[k+1][0]
        col=ACC if acc else MUT
        o.append(hline(x1+2,x2-2,y+bh/2,col,None,None,2.2 if acc else 1.6))
        o.append(alabel((x1+x2)/2,y+bh/2,lab,col,8.5))
    specs=[('PO4','磷酸',['接在 5'+P+' 碳上','帶負電 → 骨架酸性'],False),
           ('SUGAR','五碳糖',['β-furanose 環,碳號加 '+P,'2'+P+'-OH → RNA;2'+P+'-H → DNA'],True),
           ('BASE','鹼基',['purine A·G / pyrimidine C·T·U','平面、260 nm 吸收'],False)]
    for (x,w),(tag,name,sub,foc) in zip(xs,specs):
        o.append(box(x,y,w,bh,name,sub,tag=tag,
                     fill=ACCS if foc else PAPER, stroke=ACC if foc else LINE,
                     sw=1.6 if foc else 1.1, nsize=13, ssize=9.5, tcol=ACC if foc else MUT))
    # naming ladder
    y2,ch=168,52
    o.append(hline(332+4,388-4,y2+ch/2,MUT,S+'-a'))
    o.append(alabel(360,y2+ch/2,'+ 5'+P+'-P',MUT,8.5))
    o.append(box(44,y2,288,ch,'鹼基 + 糖 = nucleoside',['沒有磷酸:adenosine、cytidine'],
                 fill=PAPER2,stroke=LINE,nsize=11.5,ssize=9.5))
    o.append(box(388,y2,288,ch,'+ 磷酸 = nucleotide',['縮寫預設 5'+P+' 磷酸:AMP、dTTP'],
                 fill=GOODS,stroke=GOOD,nsize=11.5,ssize=9.5))
    o.append(callout(52,246,'purine 接 N-9、pyrimidine 接 N-1,兩者都接到糖的 C-1'+P+'。',ACC,10.5))
    o.append(callout(52,272,'含 2'+P+'-deoxyribose 就是 DNA,即使鹼基是 U;看糖不看鹼基。',ACC,10.5))
    o.append(TAIL); return ''.join(o)

# ============================================================ D2 方向與互補股
def d_strand():
    S='c8-dir'; W,H=720,300
    o=[head(S,'5'+P+'→3'+P+' 的方向與互補股的寫法',
        '互補股必須先逐一配對、再整條倒序,最後把 5 端寫在左邊;少了倒序這一步是最常見的失分。',W,H)]
    o.append(eyebrow(32,22,'8.1 慣例'))
    o.append(label(32+textw('8.1 慣例',8.5,True)+16,22,'兩股反平行,所以互補股要「倒著寫」',MUT,10.5))
    given='ATGGCA'; comp={'A':'T','T':'A','G':'C','C':'G'}
    pair=''.join(comp[c] for c in given); ans=pair[::-1]
    bx,bw,bg=172,30,4
    def strand(yy,l5,seq,l3,col=INK,fill=PAPER,stroke=LINE,bold=False):
        r=[slabel(bx-10,yy+21,l5,MUT,9.5,'end')]
        for i,c in enumerate(seq):
            x=bx+i*(bw+bg)
            r.append(f'<rect x="{x}" y="{yy}" width="{bw}" height="28" rx="4" fill="{fill}" stroke="{stroke}" stroke-width="1"/>')
            r.append(f'<text x="{x+bw/2:.0f}" y="{yy+19}" fill="{col}" font-size="13" font-family="{MONO}"'
                     + (' font-weight="600"' if bold else '')+f' text-anchor="middle">{c}</text>')
        r.append(slabel(bx+len(seq)*(bw+bg)+6,yy+21,l3,MUT,9.5,'start'))
        return ''.join(r)
    rw=len(given)*(bw+bg)-bg
    o.append(label(32,64,'① 給定股',INK,11,weight='600'))
    o.append(strand(48,'5'+P,given,'3'+P))
    o.append(label(32,124,'② 逐一互補',INK,11,weight='600'))
    o.append(strand(108,'3'+P,pair,'5'+P,MUT,PAPER2))
    o.append(slabel(bx+rw+34,129,'仍是 3'+P+'→5'+P+',不能當答案',BAD,9))
    o.append(label(32,192,'③ 倒序重寫',ACC,11,weight='600'))
    o.append(strand(176,'5'+P,ans,'3'+P,ACC,ACCS,ACC,True))
    o.append(slabel(bx+rw+34,197,'這才是答案',ACC,9))
    for yy in (84,152):
        o.append(vline(bx+rw/2,yy,yy+16,MUT,S+'-a',None,1.2))
    o.append(hline(32,W-32,222,INK,None,None,.8))
    o.append(label(32,244,'最常見錯誤',BAD,11,weight='600'))
    o.append(label(116,244,'把 ② 直接抄成答案(5'+P+'-TACCGT-3'+P+'),配對對了但方向反了。',MUT,10.5))
    o.append(label(32,268,'同一招的應用',GOOD,11,weight='600'))
    o.append(label(116,268,'PCR 的右側(反向)引子 = 給定股這一段的反向互補,寫法完全一樣。',MUT,10.5))
    o.append(label(32,290,'檢查法',INK,11,weight='600'))
    o.append(label(116,290,'把兩股上下對齊,左端一個 5'+P+' 一個 3'+P+' 才對;兩端同號就是寫錯。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ============================================================ D3 A/B/Z 手性
def d_abz():
    S='c8-abz'; W,H=720,350
    o=[head(S,'A、B、Z 三種雙螺旋的幾何',
        '三種構型的手性與鬆緊:A 與 B 右旋、Z 左旋;前股畫實線、後股畫淡線,交叉的傾斜方向就是手性。',W,H)]
    o.append(eyebrow(32,22,'8.2 構型'))
    o.append(label(32+textw('8.2 構型',8.5,True)+16,22,'只有 Z 是左旋 —— 從交叉的傾斜就看得出來',MUT,10.5))
    panels=[('A-DNA',True, 11,'2.6 Å','26 Å','脫水、RNA–DNA 雜交','全 anti',False),
            ('B-DNA',True, 10.5,'3.4 Å','20 Å','生理條件(主要構型)','全 anti',False),
            ('Z-DNA',False,12,'3.7 Å','18 Å','CG 交替、高鹽或甲基化','purine 轉 syn',True)]
    pw=208; xs=[32,32+pw+12,32+2*(pw+12)]
    for x,(nm,right,bpt,rise,dia,cond,conf,foc) in zip(xs,panels):
        col=ACC if foc else MUT
        o.append(f'<rect x="{x}" y="42" width="{pw}" height="{H-96}" rx="8" fill="{ACCS if foc else PAPER2}" '
                 f'stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else 1}"/>')
        cx=x+64
        o.append(label(x+14,64,nm,ACC if foc else INK,12.5,weight='600'))
        o.append(slabel(x+pw-14,64,'左旋' if not right else '右旋',col,9.5,'end'))
        # pitch in px scaled by bp/turn * rise  (A:11*2.3=25.3, B:10.5*3.4=35.7, Z:12*3.8=45.6 Å)
        pitch=(bpt*float(rise.split()[0]))*1.55
        amp=18 if nm=='A-DNA' else (15 if nm=='B-DNA' else 13)
        o.append(helix(cx,80,152,amp,pitch,right,True,col,foc,zig=(nm=='Z-DNA')))
        o.append(hand_arrow(cx,252,20,right,col))
        rx=x+94
        for k,(lab,val) in enumerate([('每圈 bp',str(bpt)),('升程/bp',rise),('直徑',dia)]):
            yy=100+k*22
            o.append(f'<text x="{rx}" y="{yy}" fill="{MUT}" font-size="9" font-family="{MONO}">{lab}</text>')
            o.append(f'<text x="{x+pw-14}" y="{yy}" fill="{INK}" font-size="10.5" font-weight="600" text-anchor="end">{val}</text>')
        o.append(f'<line x1="{rx}" y1="178" x2="{x+pw-14}" y2="178" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
        o.append(f'<text x="{rx}" y="196" fill="{MUT}" font-size="9" font-family="{MONO}">糖苷鍵</text>')
        o.append(f'<text x="{rx}" y="212" fill="{INK}" font-size="10">{conf}</text>')
        o.append(f'<text x="{rx}" y="234" fill="{MUT}" font-size="9" font-family="{MONO}">出現條件</text>')
        cw=textw(cond,10)
        if cw> (x+pw-14)-rx:
            cut=len(cond)//2
            o.append(f'<text x="{rx}" y="250" fill="{INK}" font-size="10">{cond[:cut]}</text>')
            o.append(f'<text x="{rx}" y="264" fill="{INK}" font-size="10">{cond[cut:]}</text>')
        else:
            o.append(f'<text x="{rx}" y="250" fill="{INK}" font-size="10">{cond}</text>')
    ly=H-22
    o.append(f'<line x1="32" y1="{ly-10}" x2="{W-32}" y2="{ly-10}" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
    o.append(eyebrow(32,ly+6,'怎麼看'))
    o.append(f'<path d="M 86 {ly+2} l 26 0" stroke="{MUT}" stroke-width="2.2" stroke-linecap="round"/>')
    o.append(f'<text x="118" y="{ly+6}" fill="{MUT}" font-size="9" font-family="{MONO}">靠近你的那一股</text>')
    o.append(f'<path d="M 280 {ly+2} l 26 0" stroke="{MUT}" stroke-opacity=".38" stroke-width="1.9" stroke-linecap="round"/>')
    o.append(f'<text x="312" y="{ly+6}" fill="{MUT}" font-size="9" font-family="{MONO}">轉到背面的那一股</text>')
    o.append(f'<text x="474" y="{ly+6}" fill="{ACC}" font-size="9" font-family="{MONO}">交叉往哪邊傾斜 = 手性;Z 的鋸齒骨架就是它名字的由來</text>')
    o.append(TAIL); return ''.join(o)

# ============================================================ D4 熔解曲線
def d_tm():
    S='c8-tm'; W,H=720,320
    o=[head(S,'DNA 熔解曲線與 tm 的影響因素',
        'A260 隨溫度上升的 S 形曲線;GC 含量或鹽濃度提高會把整條曲線往右推,tm 跟著升高。',W,H)]
    o.append(eyebrow(32,22,'8.3 變性'))
    o.append(label(32+textw('8.3 變性',8.5,True)+16,22,'曲線是 S 形,不是直線;tm 定義在 50% 變性處',MUT,10.5))
    L,R,T,B=96,520,56,232           # plot area
    import math
    o.append(f'<rect x="{L}" y="{T}" width="{R-L}" height="{B-T}" fill="{PAPER2}" rx="4"/>')
    for k in range(5):
        yy=B-k*(B-T)/4
        o.append(f'<line x1="{L}" y1="{yy:.0f}" x2="{R}" y2="{yy:.0f}" stroke="{INK}" stroke-opacity=".08" stroke-width=".8"/>')
    o.append(f'<line x1="{L}" y1="{B}" x2="{R}" y2="{B}" stroke="{MUT}" stroke-width="1.2"/>')
    o.append(f'<line x1="{L}" y1="{T}" x2="{L}" y2="{B}" stroke="{MUT}" stroke-width="1.2"/>')
    o.append(f'<text x="{L-10}" y="{T+6}" fill="{MUT}" font-size="9" font-family="{MONO}" text-anchor="end">1.40</text>')
    o.append(f'<text x="{L-10}" y="{B+4}" fill="{MUT}" font-size="9" font-family="{MONO}" text-anchor="end">1.00</text>')
    o.append(f'<text x="{L-10}" y="{(T+B)/2+4:.0f}" fill="{MUT}" font-size="9" font-family="{MONO}" text-anchor="end">1.20</text>')
    o.append(f'<text x="{L-62}" y="{(T+B)/2-14:.0f}" fill="{INK}" font-size="10">相對 A260</text>')
    o.append(f'<text x="{L-62}" y="{(T+B)/2:.0f}" fill="{MUT}" font-size="9" font-family="{MONO}">(260 nm 吸收)</text>')
    for tc,xx in [(60,0),(70,.25),(80,.5),(90,.75),(100,1)]:
        x=L+xx*(R-L)
        o.append(f'<text x="{x:.0f}" y="{B+16}" fill="{MUT}" font-size="9" font-family="{MONO}" text-anchor="middle">{tc}</text>')
    o.append(f'<text x="{(L+R)/2:.0f}" y="{B+34}" fill="{INK}" font-size="10.5" text-anchor="middle">溫度(°C)</text>')
    def curve(tm,col,sw=2.2,dash=None):
        pts=[]
        for i in range(81):
            tc=60+40*i/80
            v=1/(1+math.exp(-(tc-tm)/2.6))
            pts.append((L+(tc-60)/40*(R-L), B-v*(B-T)))
        d='M '+' L '.join(f'{x:.1f} {y:.1f}' for x,y in pts)
        da=f' stroke-dasharray="{dash}"' if dash else ''
        return f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{sw}"{da}/>', L+(tm-60)/40*(R-L)
    p1,x1=curve(74,MUT,2.0,'6,4'); p2,x2=curve(86,ACC,2.4)
    o.append(p1); o.append(p2)
    for xx,lab,col in [(x1,'tm 低',MUT),(x2,'tm 高',ACC)]:
        o.append(f'<line x1="{xx:.1f}" y1="{(T+B)/2:.0f}" x2="{xx:.1f}" y2="{B}" stroke="{col}" stroke-dasharray="3,3" stroke-width="1.1"/>')
        o.append(f'<circle cx="{xx:.1f}" cy="{(T+B)/2:.0f}" r="3.4" fill="{col}"/>')
        o.append(slabel(xx,(T+B)/2-8,lab,col,9,'middle'))
    o.append(f'<line x1="{L}" y1="{(T+B)/2:.0f}" x2="{R}" y2="{(T+B)/2:.0f}" stroke="{INK}" stroke-opacity=".25" stroke-dasharray="2,4" stroke-width="1"/>')
    o.append(slabel(L+6,(T+B)/2-6,'50% 變性 = tm',MUT,9,'start'))
    o.append(slabel(R-6,T+22,'GC↑、鹽↑ → 右移',ACC,9,'end'))
    o.append(f'<line x1="{R-150}" y1="{T+30}" x2="{R-14}" y2="{T+30}" stroke="{ACC}" stroke-width="1.4" marker-end="url(#{S}-ac)"/>')
    # side facts
    bx=552
    o.append(f'<rect x="{bx}" y="{T}" width="136" height="{B-T+26}" rx="8" fill="{PAPER2}" stroke="{LINE}" stroke-width="1"/>')
    o.append(eyebrow(bx+12,T+20,'為什麼是 S 形'))
    for k,t in enumerate(['共價鍵全程不斷,','斷的只有氫鍵與','stacking;一旦開始',
                          '就互相帶動 → 陡升','(hyperchromic)']):
        o.append(f'<text x="{bx+12}" y="{T+40+k*15}" fill="{MUT}" font-size="9.5">{t}</text>')
    o.append(f'<line x1="{bx+12}" y1="{T+124}" x2="{bx+124}" y2="{T+124}" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
    o.append(eyebrow(bx+12,T+142,'開的順序'))
    for k,t in enumerate(['A=T 多的區段先開,','G≡C 區最後;復性','先慢(找到對手)後快']):
        o.append(f'<text x="{bx+12}" y="{T+160+k*15}" fill="{MUT}" font-size="9.5">{t}</text>')
    o.append(hline(32,W-32,266,INK,None,None,.8))
    o.append(label(32,286,'考點',ACC,11,weight='600'))
    o.append(label(76,286,'變性「不斷共價鍵」;RNA 雙股比 DNA 難變性約 20 °C;雙股 RNA 與 RNA–DNA 雜交都是 A 型。',MUT,10.5))
    o.append(label(32,308,'易錯',BAD,11,weight='600'))
    o.append(label(76,308,'tm 不是「開始變性的溫度」,是 50% 變性的溫度;A260 是上升不是下降。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ============================================================ D5 為什麼 DNA 用 T
def d_whyT():
    S='c8-t'; W,H=720,328
    o=[head(S,'為什麼 DNA 用 T 而 RNA 用 U',
        'C 自發脫胺會變成 U;若 DNA 本來就含 U,修復系統無法分辨哪個 U 是錯的,所以 DNA 改用 T 當標記。',W,H)]
    o.append(eyebrow(32,22,'8.3 損傷'))
    o.append(label(32+textw('8.3 損傷',8.5,True)+16,22,'一條因果鏈,不是四個零散事實',MUT,10.5))
    # chain
    o.append(vline(176,96,124,MUT,S+'-a',None,1.3))
    o.append(vline(176,196,224,MUT,S+'-a',None,1.3))
    o.append(box(44,52,264,44,'C 自發脫胺 → U',None,fill=BADS,stroke=BAD,nsize=12))
    o.append(box(44,124,264,72,'假設 DNA 本來就含 U',
                 ['那麼基因體裡會同時有','「原生的 U」與「脫胺來的 U」'],fill=PAPER2,stroke=LINE,nsize=12,ssize=9.5))
    o.append(box(44,224,264,72,'修復系統無從判斷',
                 ['切掉會破壞正常序列,','不切就留下 C→T 突變'],fill=BADS,stroke=BAD,nsize=12,ssize=9.5))
    o.append(hline(312,348,160,ACC,S+'-ac',None,2.0))
    o.append(alabel(330,160,'所以',ACC,8.5))
    o.append(box(356,124,320,72,'DNA 改用 T(= 5-甲基 U)',
                 ['多一個甲基當身分證:DNA 裡','出現任何 U 一律視為錯誤'],fill=ACCS,stroke=ACC,sw=1.6,nsize=12.5,ssize=9.5))
    o.append(vline(516,196,224,GOOD,S+'-g',None,1.3))
    o.append(box(356,224,320,72,'uracil-DNA glycosylase 直接切除',
                 ['偵測與修復都變成單純的規則;','RNA 壽命短、不需這層保險 → 用 U'],fill=GOODS,stroke=GOOD,nsize=12,ssize=9.5))
    o.append(hline(32,W-32,310,INK,None,None,.8))
    o.append(label(32,326,'同章另三種損傷',INK,10.5,weight='600'))
    o.append(label(152,326,'depurination → AP site;UV → 嘧啶二聚體;氧化損傷(量最大、最重要);O⁶-methylG 會錯配 T。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ============================================================ D6 核苷酸的兼差
def d_jobs():
    S='c8-job'; W,H=720,300
    o=[head(S,'核苷酸的四種身分',
        '同一個 adenosine 骨架分別當核酸前驅物、能量貨幣、輔酶的結合把手與訊號分子。',W,H)]
    o.append(eyebrow(32,22,'8.4 其他功能'))
    o.append(label(32+textw('8.4 其他功能',8.5,True)+16,22,'8.4 不是雜項,是同一個分子的四份兼差',MUT,10.5))
    hx,hw,hy,hh=236,248,44,56
    jobs=[(24,'① 核酸的前驅物',['NTP / dNTP','聚合時釋出 PPi','把反應往前推']),
          (196,'② 能量貨幣',['酯鍵 ~14 kJ/mol','酸酐鍵 ~30 kJ/mol','ATP 是中間值']),
          (368,'③ 輔酶的把手',['CoA、NAD、FAD、B₁₂','adenosine 不參與','化學,只負責結合']),
          (540,'④ 訊號分子',['cAMP、cGMP、ppGpp','胞外 ATP→P2X','ADP→P2Y(clopidogrel)'])]
    jw,jy,jh=156,152,104
    bus=[116,132,132,116]          # mirrored buses: no two routes share a segment
    for k,(x,nm,sub) in enumerate(jobs):
        fx=hx+hw*(k+1)/5
        o.append(zdown(fx,hy+hh,x+jw/2,bus[k],jy-2,MUT,S+'-a'))
    o.append(box(hx,hy,hw,hh,'adenosine 骨架',['鹼基 + 糖 (+ 磷酸)'],
                 fill=ACCS,stroke=ACC,sw=1.8,nsize=13,ssize=9.5))
    for x,nm,sub in jobs:
        o.append(box(x,jy,jw,jh,nm,sub,fill=PAPER2,stroke=LINE,nsize=11.5,ssize=9.5))
    o.append(hline(32,W-32,282,INK,None,None,.8))
    o.append(label(32,298,'怎麼考',ACC,10.5,weight='600'))
    o.append(label(96,298,'多半問「何者不是」或「由哪個酵素產生」:cAMP 由 adenylyl cyclase、ppGpp 在胺基酸飢餓時出現。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

FIGS=[('nt',   '核苷酸的三個部件與兩個鍵','考題只問「接在哪個碳」。焦點(藍框)是五碳糖:它同時決定 DNA/RNA 與 2'+P+' 位的化學。',d_anatomy,False),
      ('dir',  '5'+P+'→3'+P+' 的方向與互補股怎麼寫','三步驟照著做就不會錯;第 ② 步不是答案。',d_strand,False),
      ('abz',  'A、B、Z 三種雙螺旋的幾何','前股實線、後股淡線 —— 交叉的傾斜方向就是手性,不用背「Z 是左旋」。',d_abz,False),
      ('tm',   '熔解曲線與 tm 的影響因素','S 形的陡升就是 hyperchromic shift;GC↑ 或鹽↑ 把整條曲線往右推。',d_tm,False),
      ('t',    '為什麼 DNA 用 T 而 RNA 用 U','把 8.3 的「C 脫胺」「為何用 T」「glycosylase」串成一條因果鏈。',d_whyT,False),
      ('job',  '核苷酸的四種身分','8.4 的四個小節其實是同一個分子的四份兼差。',d_jobs,False)]

def figures():
    from lib import figure
    pre={'ch08':'c8','ch09':'c9','ch24':'c24'}['ch08']
    return {k: figure(pre+'-'+k, cap, note, fn(), wide) for k,cap,note,fn,wide in FIGS}


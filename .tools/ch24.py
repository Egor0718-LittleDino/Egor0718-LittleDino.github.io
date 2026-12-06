# -*- coding: utf-8 -*-
import sys; sys.path.insert(0,'/home/claude/dgm')
from lib import *
import math

# ======================================================= D1 壓縮階梯
def d_pack():
    S='c24-pack'; W,H=1080,452
    o=[head(S,'從 2 公尺到 6 微米:壓縮的六個層級',
        'DNA 由裸雙螺旋經核小體、30 nm 纖維、環域與區室,最後成為有絲分裂染色體,累積壓縮約一萬倍。',W,H)]
    o.append(eyebrow(28,22,'24.1–24.3 全章骨幹'))
    o.append(label(28+textw('24.1–24.3 全章骨幹',8.5,True)+16,22,
        '整章三節就是這道階梯的三段:元件 → 拓樸 → 分層包裝(倍率為概數)',MUT,10.5))
    layers=[('L1','裸雙螺旋','寬 2 nm;人類單套全長約 2 m','×1',False),
            ('L2','核小體「串珠」','146 bp 纏核心八聚體 1.67 圈;重複約 200 bp;H1 在 linker 不在 core','× 約 6–7',True),
            ('L3','30 nm 纖維','串珠進一步盤繞,H1 參與;solenoidal(左旋、緊密)','× 約 40',False),
            ('L4','scaffold 環域 → TAD','環的基部由 topo II 與 cohesin 定錨;TAD 約 800 kb,邊界靠 CTCF','× 數百',False),
            ('L5','compartment → territory','間期每條染色體各佔一塊領地;Xist 把一條 X 關成 Barr body','× 約 1,000(間期)',False),
            ('L6','有絲分裂染色體','condensin 進一步凝縮','× 約 10,000(中期)',False)]
    x,lw=200,852; y0=56; lh=52
    o.append(eyebrow(36,y0+14,'壓縮 ↓'))
    o.append(vline(60,y0+24,y0+6*lh-8,MUT,S+'-a',None,1.2))
    for i,(idx,nm,sub,ratio,foc) in enumerate(layers):
        yy=y0+i*lh
        o.append(f'<rect x="{x}" y="{yy}" width="{lw}" height="{lh}" '
                 f'fill="{ACCS if foc else (PAPER2 if i%2 else PAPER)}" '
                 f'stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else .9}"/>')
        o.append(f'<text x="{x-16}" y="{yy+32}" fill="{MUT}" font-size="9.5" font-family="{MONO}" text-anchor="end" letter-spacing=".1em">{idx}</text>')
        o.append(label(x+16,yy+24,nm,ACC if foc else INK,12.5,weight='600'))
        o.append(label(x+16,yy+41,sub,MUT,10))
        o.append(f'<text x="{x+lw-16}" y="{yy+32}" fill="{ACC if foc else MUT}" font-size="11" '
                 f'font-family="{MONO}" font-weight="600" text-anchor="end">{ratio}</text>')
    o.append(hline(28,W-28,y0+6*lh+30,INK,None,None,.8))
    yy=y0+6*lh+52
    for t,d,c in [('為什麼需要階梯','一次壓一萬倍做不到,也沒辦法局部解開。分層的代價是每一層都要有對應的解開機制 —— 這就是 24.2 的 topoisomerase 與 24.3 的染色質重塑存在的理由。',ACC),
                  ('藍底那一層','核小體是考最多的一層:組成(H2A·H2B·H3·H4 各兩個)、146 bp、1.67 圈、H1 的位置,四個數字缺一不可。',INK)]:
        o.append(label(28,yy,t,c,10.5,weight='600'))
        o.append(label(152,yy,d,MUT,10.5)); yy+=24
    o.append(TAIL); return ''.join(o)

# ======================================================= D2 Lk 幾何與計算
def d_lk():
    S='c24-lk'; W,H=1080,360
    o=[head(S,'Lk、Tw、Wr 與 σ 怎麼算',
        '連環數只能靠切斷再接回改變;少掉的圈數可以表現成扭轉不足,也可以被扭曲(超螺旋)吸收。',W,H)]
    o.append(eyebrow(28,22,'24.2 拓樸'))
    o.append(label(28+textw('24.2 拓樸',8.5,True)+16,22,'Lk = Tw + Wr;算 σ 時別忘了除以 Lk₀',MUT,10.5))
    # three states
    def ring(cx,cy,rx,ry,rungs,col,bubble=None):
        """Closed circular duplex. bubble=(a0,a1) in degrees opens a melted region
        where the two strands bow apart -- what underwinding actually buys you."""
        def arc(r_out,r_in,a0,a1,bow=0.0,opa=1.0,width=2.0,stroke=None):
            pts=[]
            n=60
            for i in range(n+1):
                a=math.radians(a0+(a1-a0)*i/n)
                f=math.sin(math.pi*i/n)*bow
                pts.append((cx+(r_out+f)*math.cos(a), cy+(r_out*ry/rx+f)*math.sin(a)))
            d='M '+' L '.join(f'{x:.1f} {y:.1f}' for x,y in pts)
            return f'<path d="{d}" fill="none" stroke="{stroke or col}" stroke-opacity="{opa}" stroke-width="{width}"/>'
        p=[]
        if bubble is None:
            p.append(arc(rx,0,0,360))
            p.append(arc(rx-7,0,0,360,0,.45,1.6))
        else:
            b0,b1=bubble
            p.append(arc(rx,0,b1,b0+360))
            p.append(arc(rx-7,0,b1,b0+360,0,.45,1.6))
            p.append(arc(rx,0,b0,b1,7,1,2,BAD))             # outer strand bows out
            p.append(arc(rx-7,0,b0,b1,-7,1,2,BAD))          # inner strand bows in
        for k in range(rungs):
            a=360*k/rungs
            if bubble and bubble[0]-4<=a<=bubble[1]+4: continue
            ar=math.radians(a)
            x1,y1=cx+rx*math.cos(ar), cy+ry*math.sin(ar)
            x2,y2=cx+(rx-7)*math.cos(ar), cy+(ry-7)*math.sin(ar)
            p.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{INK}" stroke-opacity=".22" stroke-width="1.1"/>')
        return ''.join(p)
    def lemniscate(cx,cy,a,b,col):
        pts=[]
        for i in range(161):
            t=2*math.pi*i/160
            pts.append((cx+a*math.sin(2*t), cy+b*math.sin(t)))
        d='M '+' L '.join(f'{x:.1f} {y:.1f}' for x,y in pts)
        return (f'<path d="{d}" fill="none" stroke="{col}" stroke-width="2.2"/>')
    panels=[(150,'鬆弛(relaxed)','Lk = Lk₀','Tw 正常、Wr = 0',MUT,False),
            (400,'扭轉不足','Lk < Lk₀','全部由 Tw 承擔 → 局部容易解開',MUT,False),
            (650,'以扭曲吸收','Lk 不變','Tw 回復正常,Wr 變負 → 出現超螺旋',ACC,True)]
    for cx,nm,eq,sub,col,foc in panels:
        o.append(label(cx,70,nm,ACC if foc else INK,12,'middle',weight='600'))
        if nm=='以扭曲吸收':
            o.append(lemniscate(cx,150,66,42,col))
            o.append(slabel(cx+78,196,'plectoneme',ACC,9,'middle'))
        elif nm=='鬆弛(relaxed)':
            o.append(ring(cx,150,56,40,14,col))
        else:
            o.append(ring(cx,150,56,40,14,col,bubble=(-150,-30)))
            o.append(slabel(cx,96,'雙股在此撐開',BAD,9,'middle'))
        o.append(f'<text x="{cx}" y="214" fill="{col}" font-size="11" font-family="{MONO}" font-weight="600" text-anchor="middle">{eq}</text>')
        o.append(f'<text x="{cx}" y="231" fill="{MUT}" font-size="9.5" text-anchor="middle">{sub}</text>')
    for cx in (275,525):
        o.append(hline(cx-26,cx+26,150,MUT,S+'-a'))
    o.append(slabel(275,138,'少 2 圈',MUT,8.5,'middle'))
    o.append(slabel(525,138,'同一個 Lk',ACC,8.5,'middle'))
    # calculation panel
    px,pw=780,272
    o.append(f'<rect x="{px}" y="56" width="{pw}" height="186" rx="8" fill="{PAPER2}" stroke="{LINE}"/>')
    o.append(eyebrow(px+16,78,'四步算 σ'))
    steps=['① Lk₀ = bp ÷ 10.5','② ΔLk = Lk − Lk₀','③ σ = ΔLk ÷ Lk₀','④ 細胞內 σ ≈ −0.05 ~ −0.07']
    for k,t in enumerate(steps):
        o.append(f'<text x="{px+16}" y="{104+k*26}" fill="{INK}" font-size="11.5" font-family="{MONO}">{t}</text>')
    o.append(f'<line x1="{px+16}" y1="{216}" x2="{px+pw-16}" y2="216" stroke="{INK}" stroke-opacity=".12" stroke-width=".8"/>')
    o.append(f'<text x="{px+16}" y="234" fill="{BAD}" font-size="9.5">最常錯:σ 忘了除以 Lk₀</text>')
    o.append(hline(28,W-28,264,INK,None,None,.8))
    yy=286
    for t,d,c in [('負超螺旋 =','Lk 比 Lk₀ 小 = 圈數「少」。口訣:負 = 少圈 = Lk 小。細胞 DNA 一律是 underwound。',ACC),
                  ('為什麼要負的','少繞的圈等於預存的解旋能量,複製與轉錄要打開雙股時不必額外出力。',INK),
                  ('兩種形態','plectonemic 伸展、右旋(試管常見);solenoidal 緊密、左旋,是細胞內壓縮的主力。',INK)]:
        o.append(label(28,yy,t,c,10.5,weight='600'))
        o.append(label(140,yy,d,MUT,10.5)); yy+=24
    o.append(TAIL); return ''.join(o)

# ======================================================= D3 超螺旋的產生與收拾
def d_cycle():
    S='c24-cyc'; W,H=1080,320
    o=[head(S,'超螺旋從哪裡來、由誰收拾',
        '聚合酶前進時在前方擠出正超螺旋、後方留下負超螺旋;gyrase 與 topo I 一推一收,把 σ 維持在約 −0.06。',W,H)]
    o.append(eyebrow(28,22,'24.2 動態平衡'))
    o.append(label(28+textw('24.2 動態平衡',8.5,True)+16,22,'這是一個持續的循環,不是四個獨立名詞',MUT,10.5))
    nodes=[(28,  76,236,76,'聚合酶往前推進',['解開雙股前進'],PAPER2,LINE),
           (316, 48,236,68,'前方:正超螺旋',['扭得太緊,擋住前進'],BADS,BAD),
           (316,152,236,68,'後方:負超螺旋',['多到會亂配對'],BADS,BAD),
           (604, 48,236,68,'gyrase / topo IV',['細菌;用 ATP 引入負超螺旋'],GOODS,GOOD),
           (604,152,236,68,'topo I',['不用 ATP;移除負超螺旋'],GOODS,GOOD),
           (892, 96,160,76,'σ ≈ −0.06',['維持在這個區間'],ACCS,ACC)]
    o.append(hline(268,290,114,MUT))                 # out of the polymerase
    o.append(vline(290,82,186,MUT,None,None,1.3))     # split bus
    o.append(hline(290,312,82,MUT,S+'-a'))
    o.append(hline(290,312,186,MUT,S+'-a'))
    o.append(hline(556,600,82,MUT,S+'-a'))
    o.append(hline(556,600,186,MUT,S+'-a'))
    o.append(hline(844,866,82,MUT))                   # merge bus
    o.append(hline(844,866,186,MUT))
    o.append(vline(866,82,186,MUT,None,None,1.3))
    o.append(hline(866,888,134,MUT,S+'-a'))
    o.append(zdown(972,172,146,252,152,ACC,S+'-ac'))
    o.append(alabel(560,252,'維持下去,聚合酶才推得動',ACC,9,above=False,gap=6))
    for x,y,w,h,nm,sub,f,st in nodes:
        o.append(box(x,y,w,h,nm,sub,fill=f,stroke=st,sw=1.6 if st==ACC else 1.2,nsize=12,ssize=9.5))
    o.append(hline(28,W-28,276,INK,None,None,.8))
    o.append(label(28,298,'真核的差別',ACC,10.5,weight='600'))
    o.append(label(132,298,'真核 topoisomerase 只會「鬆弛」超螺旋,不會主動引入負超螺旋;真核的負超螺旋來自纏繞核小體。',MUT,10.5))
    o.append(label(28,318,'方向別記反',BAD,10.5,weight='600'))
    o.append(label(132,318,'正超螺旋在聚合酶「前方」、負超螺旋在「後方」;gyrase 讓 Lk 變小,topo I 讓 Lk 變大。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D4 topo I vs II
def d_topo():
    S='c24-topo'; W,H=1080,336
    o=[head(S,'Topoisomerase I 與 II 的機制差別與藥物',
        'Type I 切一股讓另一股轉過去、Lk 變動 ±1、不用 ATP;type II 切兩股開門讓另一段雙螺旋通過、±2、需要 ATP。',W,H)]
    o.append(eyebrow(28,22,'24.2 酵素與藥物'))
    o.append(label(28+textw('24.2 酵素與藥物',8.5,True)+16,22,'共同點先記:兩者都是「切斷磷酸雙酯鍵再接合」',MUT,10.5))
    for k,(nm,tag,facts,foc) in enumerate([
            ('Type I','切 1 股 · Lk ±1 · 不需 ATP',
             ['切開一股,讓另一股從缺口轉過去','Tyr 與斷端形成共價中間物','每次只改變 1'],False),
            ('Type II','切 2 股 · Lk ±2 · 需要 ATP',
             ['把雙股切開成「門」,讓另一段整條穿過','穿過後再把門關上','每次改變 2'],True)]):
        x=28+k*524; w=500
        col=ACC if foc else MUT
        o.append(f'<rect x="{x}" y="46" width="{w}" height="178" rx="8" fill="{ACCS if foc else PAPER2}" stroke="{ACC if foc else LINE}" stroke-width="{1.5 if foc else 1}"/>')
        o.append(label(x+16,72,nm,ACC if foc else INK,13,weight='600'))
        o.append(f'<text x="{x+w-16}" y="72" fill="{col}" font-size="9.5" font-family="{MONO}" text-anchor="end">{tag}</text>')
        dy=132; dx=x+24
        if k==0:
            o.append(f'<line x1="{dx}" y1="{dy-9}" x2="{dx+76}" y2="{dy-9}" stroke="{MUT}" stroke-width="2.4"/>')
            o.append(f'<line x1="{dx+96}" y1="{dy-9}" x2="{dx+168}" y2="{dy-9}" stroke="{MUT}" stroke-width="2.4"/>')
            o.append(f'<line x1="{dx}" y1="{dy+9}" x2="{dx+168}" y2="{dy+9}" stroke="{MUT}" stroke-opacity=".5" stroke-width="2.4"/>')
            o.append(f'<path d="M {dx+78} {dy-20} a 10 10 0 1 1 16 0" fill="none" stroke="{BAD}" stroke-width="1.6" marker-end="url(#{S}-b)"/>')
            o.append(slabel(dx+86,dy+34,'缺口 → 轉一圈 → 接回',BAD,9,'middle'))
        else:
            o.append(f'<line x1="{dx}" y1="{dy-14}" x2="{dx+64}" y2="{dy-14}" stroke="{MUT}" stroke-width="2.4"/>')
            o.append(f'<line x1="{dx+104}" y1="{dy-14}" x2="{dx+168}" y2="{dy-14}" stroke="{MUT}" stroke-width="2.4"/>')
            o.append(f'<line x1="{dx+76}" y1="{dy-44}" x2="{dx+76}" y2="{dy+30}" stroke="{ACC}" stroke-width="2.4"/>')
            o.append(f'<line x1="{dx+92}" y1="{dy-44}" x2="{dx+92}" y2="{dy+30}" stroke="{ACC}" stroke-opacity=".5" stroke-width="2.4"/>')
            o.append(f'<path d="M {dx+84} {dy-52} V {dy-32}" stroke="{ACC}" stroke-width="1.6" marker-end="url(#{S}-ac)"/>')
            o.append(slabel(dx+112,dy-40,'另一段雙螺旋',ACC,8.5,'start'))
            o.append(f'<line x1="{dx}" y1="{dy+22}" x2="{dx+168}" y2="{dy+22}" stroke="{MUT}" stroke-opacity=".5" stroke-width="2.4"/>')
            o.append(slabel(dx+84,dy+50,'開門 → 整段穿過 → 關門',ACC,9,'middle'))
        fx=x+232
        for j,t in enumerate(facts):
            o.append(f'<text x="{fx}" y="{104+j*22}" fill="{INK}" font-size="10.5">{t}</text>')
    o.append(hline(28,W-28,248,INK,None,None,.8))
    o.append(eyebrow(28,268,'藥物分三層記'))
    drugs=[(28,'細菌專屬',['quinolone → 擋住「接合」那一步','coumarin → 擋住 ATP 結合'],BAD),
           (380,'針對 topo I',['irinotecan、topotecan'],ACC),
           (700,'針對 topo II',['doxorubicin、etoposide'],ACC)]
    for x,t,ds,c in drugs:
        o.append(label(x,292,t,c,11,weight='600'))
        for j,d in enumerate(ds):
            o.append(label(x,312+j*18,d,MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D5 Lk 怎麼變
def d_lkchange():
    S='c24-chg'; W,H=1080,352
    o=[head(S,'做了某個操作之後,Lk 會怎麼變?',
        '只有把磷酸雙酯鍵切斷再接回才會改變 Lk;蛋白結合與加熱變性都不改變它。',W,H)]
    o.append(eyebrow(28,22,'24.2 判斷題'))
    o.append(label(28+textw('24.2 判斷題',8.5,True)+16,22,'習題 5、8 的固定題型 —— 照這個順序問兩個問題就好',MUT,10.5))
    # diamond
    dcx,dcy,dw,dh=170,130,132,56
    o.append(f'<path d="M {dcx} {dcy-dh/2} L {dcx+dw/2} {dcy} L {dcx} {dcy+dh/2} L {dcx-dw/2} {dcy} Z" '
             f'fill="{ACCS}" stroke="{ACC}" stroke-width="1.6"/>')
    o.append(label(dcx,dcy-2,'有切斷',ACC,11.5,'middle',weight='600'))
    o.append(label(dcx,dcy+14,'磷酸雙酯鍵嗎?',ACC,10,'middle'))
    rows=[(52,'否','Lk 完全不變',
           'nucleosome 結合、其他蛋白結合、加熱變性 —— 兩股仍以拓樸鍵相連',GOODS,GOOD),
          (136,'切了但沒接回','Lk 無定義',
           'nick:其中一股斷了,連環數這個量就不存在,不能說「不變」',BADS,BAD),
          (220,'切了又接回','看是誰做的',
           'gyrase + ATP → Lk 每次 −2;topo I → 每次 +1;真核 topo II → ±2(只鬆弛)',PAPER2,LINE)]
    bx,bw,bh=380,672,68
    for yy,ans,res,detail,f,st in rows:
        o.append(hline(dcx+dw/2+4 if abs(yy+bh/2-dcy)<6 else 0,0,0,MUT) if False else '')
    o.append(elbow(dcx,dcy-dh/2,bx-4,rows[0][0]+bh/2,MUT,S+'-a',None,8,1.4,True))
    o.append(hline(dcx+dw/2+4,bx-4,rows[1][0]+bh/2,MUT,S+'-a'))
    o.append(elbow(dcx,dcy+dh/2,bx-4,rows[2][0]+bh/2,MUT,S+'-a',None,8,1.4,True))
    for yy,ans,res,detail,f,st in rows:
        o.append(slabel(bx-14,yy+bh/2-6,ans,MUT,9,'end'))
        o.append(f'<rect x="{bx}" y="{yy}" width="{bw}" height="{bh}" rx="6" fill="{f}" stroke="{st}" stroke-width="1.3"/>')
        o.append(label(bx+16,yy+28,res,INK,12.5,weight='600'))
        o.append(label(bx+16,yy+48,detail,MUT,10))
    o.append(hline(28,W-28,312,INK,None,None,.8))
    o.append(label(28,336,'一句話記法',ACC,10.5,weight='600'))
    o.append(label(132,336,'Lk 是拓樸量:只要兩股還互相穿過、而且沒有被剪開再接,不管你怎麼折、怎麼加熱,它都不會變。',MUT,10.5))
    o.append(TAIL); return ''.join(o)

# ======================================================= D6 細胞週期與 SMC
def d_smc():
    S='c24-smc'; W,H=1080,320
    o=[head(S,'染色體的三個元件與 SMC 在細胞週期的分工',
        'centromere、telomere、origin 讓染色體完整複製並分配;cohesin 綁住姊妹染色分體,condensin 凝縮,separase 在後期切斷。',W,H)]
    o.append(eyebrow(28,22,'24.1 + 24.3'))
    o.append(label(28+textw('24.1 + 24.3',8.5,True)+16,22,'三個元件各對應一個「分裂時會出什麼事」',MUT,10.5))
    L,R,y=112,820,66
    phases=[('G1',0,.22),('S',.22,.50),('G2',.50,.66),('M',.66,1.0)]
    for nm,a,b in phases:
        x1,x2=L+(R-L)*a, L+(R-L)*b
        o.append(f'<rect x="{x1:.1f}" y="{y}" width="{x2-x1:.1f}" height="26" rx="4" fill="{PAPER2}" stroke="{LINE}"/>')
        o.append(f'<text x="{(x1+x2)/2:.0f}" y="{y+18}" fill="{INK}" font-size="11" font-weight="600" text-anchor="middle">{nm}</text>')
    o.append(f'<text x="{L-14}" y="{y+18}" fill="{MUT}" font-size="9.5" font-family="{MONO}" text-anchor="end">細胞週期</text>')
    tracks=[('cohesin','SMC1 + SMC3',.22,.80,'S 期裝上,綁住兩條姊妹染色分體',ACC),
            ('condensin','SMC2 + SMC4',.66,1.0,'M 期把染色體凝縮成可搬運的形狀',MUT),
            ('separase','蛋白酶',.80,.86,'後期切斷 cohesin → 姊妹分開',BAD)]
    ty=112
    for nm,sub,a,b,desc,col in tracks:
        x1,x2=L+(R-L)*a, L+(R-L)*b
        o.append(f'<text x="{L-14}" y="{ty+14}" fill="{col}" font-size="11" font-weight="600" text-anchor="end">{nm}</text>')
        o.append(f'<text x="{L-14}" y="{ty+28}" fill="{MUT}" font-size="8.8" text-anchor="end">{sub}</text>')
        o.append(f'<rect x="{x1:.1f}" y="{ty}" width="{max(x2-x1,14):.1f}" height="22" rx="4" fill="{PAPER2 if col==MUT else (ACCS if col==ACC else BADS)}" stroke="{col}" stroke-width="1.3"/>')
        o.append(f'<text x="844" y="{ty+15}" fill="{MUT}" font-size="10">{desc}</text>')
        ty+=42
    o.append(hline(28,W-28,246,INK,None,None,.8))
    o.append(eyebrow(28,266,'三個元件,三個「不然會怎樣」'))
    els=[(28,'centromere','少了它 → 紡錘絲無處可接,染色體分配錯誤',ACC),
         (396,'telomere','少了它 → 末端被當成斷裂;TTAGGG 由 telomerase 補',INK),
         (760,'origin','少了它 → 根本複製不起來。primer 不是元件之一',INK)]
    for x,t,d,c in els:
        o.append(label(x,290,t,c,11,weight='600'))
        o.append(label(x,308,d,MUT,10)); 
    o.append(TAIL); return ''.join(o)

FIGS=[('pack','從 2 公尺到 6 微米:五層壓縮','整章的骨幹。每一層都要有對應的解開機制 —— 那就是 24.2 與 24.3 存在的理由。',d_pack,True),
      ('lk','Lk、Tw、Wr 與 σ 怎麼算','右邊四步照抄就能算;左邊三張圖解釋「為什麼同一個 Lk 可以長得不一樣」。',d_lk,True),
      ('cyc','超螺旋從哪裡來、由誰收拾','一個持續的循環:聚合酶製造、拓樸酶收拾,σ 停在 −0.06 附近。',d_cycle,True),
      ('topo','Topoisomerase I 與 II 的機制與藥物','先記共同點(切斷再接合),再記差別(幾股、±幾、要不要 ATP)。',d_topo,True),
      ('chg','操作之後 Lk 會怎麼變','習題 5、8 的固定題型。注意 nick 是「無定義」,不是「不變」。',d_lkchange,True),
      ('smc','三個元件與 SMC 的細胞週期分工','把 24.1 的元件和 24.3 的 SMC 放在同一條時間軸上看。',d_smc,True)]

def figures():
    from lib import figure
    pre={'ch08':'c8','ch09':'c9','ch24':'c24'}['ch24']
    return {k: figure(pre+'-'+k, cap, note, fn(), wide) for k,cap,note,fn,wide in FIGS}


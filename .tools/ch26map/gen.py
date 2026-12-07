# -*- coding: utf-8 -*-
import html, os

W=284; GAP=34; X=[16,334,652,970,1288]; VW=1600
cols=[
 ("26.1 原核怎麼轉錄與煞車",[
  ("n",["轉錄 vs 複製三大差異","免 primer、局部區段、單股模板","5′→3′ 雙 Mg²⁺ 親核攻擊"],"p.5–10"),
  ("k",["細菌全酶 = 核心酶 + σ","α₂ββ′ω（無 σ）+ σ 認啟動子","β 催化、β′ 結合 DNA"],"p.13–14"),
  ("n",["轉錄泡 ~17 bp、無校對","前正後負超螺旋靠 topo 解除","錯誤率 1/10⁴–10⁵，速率 50–90 nt/s"],"p.15–16"),
  ("n",["E. coli 啟動子與六步循環","-35 TTGACA、-10 Pribnow TATAAT","閉合→開放→釋放 σ 換 NusA"],"p.17–23"),
  ("k",["換 σ 調控 & 兩種終止","σ³² 熱休克；原核最常用調控","ρ-indep(髮夾+U) vs ρ-dep(rut+ATP)"],"p.24–28")]),
 ("26.2 真核轉錄與藥物標靶",[
  ("k",["三種核內 RNA 聚合酶","Pol I: 18S/5.8S/28S rRNA","Pol II: hnRNA/mRNA；Pol III: tRNA/5S"],"p.30, 46"),
  ("n",["Pol II 的 RBP1 CTD 尾巴","—YSPTSPS—（酵母 26、人 52）","Ser 磷酸化協調轉錄與加工"],"p.31–32, 41"),
  ("k",["真核 Pol II 啟動子","TATA (-30)、Inr (+1)、CAAT、GC","~80% 缺 TATA；不含 Pribnow box"],"p.35, 37"),
  ("k",["PIC 組裝與 TFIIH 雙重角色","TFIID/TBP→IIB/A→Pol II/F→IIE/H","TFIIH 解旋 + 磷酸化 CTD + NER"],"p.33–43"),
  ("k",["三大轉錄抑制藥物","Actinomycin D 夾 G≡C（通殺）","Rifampin 抑細菌 β；α-amanitin 抑 Pol II"],"p.44–46")]),
 ("26.3 真核 mRNA 三大加工",[
  ("k",["磷酸化 CTD 協調三加工","5′ Cap、Splicing、3′ Poly(A)","共轉錄同步進行，不必等加尾"],"下 p.2–4, 25"),
  ("k",["5′ Cap：7-mG 5′,5′-三磷酸","反接使兩端皆有自由 3′-OH","防 5′-exo、促轉譯與出核"],"下 p.5–7"),
  ("k",["四類 Intron 與剪接體","Group I 外來 G；Group II/剪接體套繩","GU–AG + U1/U2/U4/U5/U6 + NTC"],"下 p.9–21"),
  ("k",["3′ Poly(A) Tail 不需模板","認 AAUAAA 切開→PAP 加 80–250 A","真核穩定；細菌 poly(A) 促降解"],"下 p.23–25"),
  ("s",["選擇性剪接與 SMA 藥物","Calcitonin (甲狀腺) vs CGRP (腦)","Zolgensma、Spinraza、Evrysdi"],"下 p.26–30")]),
 ("26.4 其他 RNA 熟成與降解",[
  ("k",["RNA 修飾與 mRNA 疫苗","tRNA 最多修飾（81 種）> rRNA（30）","假尿苷 Ψ 取代 U 降發炎增產量"],"下 p.31, 35"),
  ("n",["rRNA 加工與 snoRNP","E. coli 30S 靠 RNase III / P / E","真核 Box H/ACA→Ψ；Box C/D→2′-O-Me"],"下 p.32–33"),
  ("k",["tRNA 加工與 3′-CCA","RNase P 切 5′、RNase D 切 3′","nucleotidyltransferase 補 3′-CCA"],"下 p.34"),
  ("n",["miRNA 生成與 RISC 靜默","Drosha→Exportin-5→Dicer→RISC","近全互補切 mRNA；部分互補抑轉譯"],"下 p.36"),
  ("n",["mRNA 壽命與降解機器","真核 ~3 hr（Exosome 桶狀複合體）","原核 ~1.5 min（RNase E/Y/J、PNPase）"],"下 p.37–39")]),
 ("26.5 反轉錄、端粒與 RNA 世界",[
  ("k",["反轉錄酶（RT）三活性","RNA→DNA、降 RNA、DNA→DNA","宿主 tRNA 引子；無校對錯 1/20,000"],"下 p.41–42, 47"),
  ("k",["反轉錄病毒與 LTR","gag 核心、pol 三酶、env 套膜","兩端 LTR 促嵌入與啟動；9 bp 重複"],"下 p.43–45"),
  ("k",["致癌 src 與抗 HIV 藥物","AZT 缺 3′-OH 鏈終止（國考 ×5）","PI 模擬四面體過渡態；合併療法"],"下 p.46–50"),
  ("k",["端粒酶與 T loop 保護","特化 RT 自帶 ~150 nt RNA 模板","癌細胞不老化；TRF1/2 穩 T loop"],"下 p.51–54"),
  ("s",["RNA 世界、核酶與 SELEX","早地 HCN→A；Joyce 交叉複製 E/E′","SELEX 篩高親和力 aptamer"],"下 p.55–59")])]

LH=20; PAD=12
def h(lines): return PAD*2+len(lines)*LH+14

def build_svg():
  out=[]; boxpos={}
  ROOT_W=480; ROOT_X=(VW-ROOT_W)/2; RCX=VW/2
  ROOT_Y=16; ROOT_H=58; HY=ROOT_Y+ROOT_H+40; HH=40
  ymax=0
  for ci,(title,boxes) in enumerate(cols):
    x=X[ci]
    out.append(f'<rect class="hd" x="{x}" y="{HY}" width="{W}" height="{HH}" rx="10"/><text class="ht" x="{x+W/2}" y="{HY+26}" text-anchor="middle">{title}</text>')
    out.append(f'<path class="ar" d="M{RCX} {ROOT_Y+ROOT_H} C{RCX} {HY-14},{x+W/2} {ROOT_Y+ROOT_H+6},{x+W/2} {HY-2}" marker-end="url(#a)"/>')
    y=HY+HH+GAP; prev=HY+HH
    for bi,(kind,lines,pg) in enumerate(boxes):
      bh=h(lines)
      out.append(f'<line class="ar" x1="{x+W/2}" y1="{prev}" x2="{x+W/2}" y2="{y-3}" marker-end="url(#a)"/>')
      out.append(f'<rect class="b {kind}" x="{x}" y="{y}" width="{W}" height="{bh}" rx="9"/>')
      for li,t in enumerate(lines):
        cls="t1" if li==0 else "t2"
        out.append(f'<text class="{cls}" x="{x+PAD}" y="{y+PAD+15+li*LH}">{html.escape(t)}</text>')
      out.append(f'<text class="pg" x="{x+W-PAD}" y="{y+bh-8}" text-anchor="end">{pg}</text>')
      boxpos[(ci,bi)]=(x,y,bh); prev=y+bh; y+=bh+GAP
    ymax=max(ymax,prev)
  def mid_r(c,b): x,y,bh=boxpos[(c,b)]; return x+W, y+bh/2
  def mid_l(c,b): x,y,bh=boxpos[(c,b)]; return x, y+bh/2
  def badge(cx,cy,t): out.append(f'<circle class="bg" cx="{cx}" cy="{cy}" r="11"/><text class="bt" x="{cx}" y="{cy+4.5}" text-anchor="middle">{t}</text>')
  # A: 26.2 Pol II CTD -> 26.3 CTD coordinates 3 processing steps
  x1,y1=mid_r(1,1); x2,y2=mid_l(2,0)
  out.append(f'<path class="cx" d="M{x1} {y1} C{x1+20} {y1-40},{x2-20} {y2+40},{x2-2} {y2}" marker-end="url(#b)"/>')
  badge((x1+x2)/2,(y1+y2)/2,"A")
  # B: 26.3 Group I/II ribozyme splicing -> 26.4 tRNA RNase P ribozyme
  x1,y1=mid_r(2,2); x2,y2=mid_l(3,2)
  out.append(f'<path class="cx" d="M{x1} {y1} C{x1+18} {y1},{x2-18} {y2},{x2-2} {y2}" marker-end="url(#b)"/>')
  badge((x1+x2)/2,(y1+y2)/2,"B")
  # C: 26.4 tRNA -> 26.5 RT uses host tRNA primer
  x1,y1=mid_r(3,2); x2,y2=mid_l(4,0)
  out.append(f'<path class="cx" d="M{x1} {y1} C{x1+20} {y1-60},{x2-20} {y2+60},{x2-2} {y2}" marker-end="url(#b)"/>')
  badge((x1+x2)/2,(y1+y2)/2,"C")
  H=ymax+20
  root=(f'<rect class="rt" x="{ROOT_X}" y="{ROOT_Y}" width="{ROOT_W}" height="{ROOT_H}" rx="12"/>'
        f'<text class="rtt" x="{RCX}" y="{ROOT_Y+25}" text-anchor="middle">問題：怎麼挑對基因抄成能用的 RNA？</text>'
        f'<text class="t2" x="{RCX}" y="{ROOT_Y+46}" text-anchor="middle" fill="#fff">還要加帽剪接加尾、管壽命，甚至把 RNA 倒抄回 DNA</text>')
  legend=(f'<g transform="translate(20,{H})"><rect class="b k" width="16" height="12" rx="3"/><text class="pg" x="22" y="11">必考核心</text>'
          f'<rect class="b s" x="100" width="16" height="12" rx="3"/><text class="pg" x="122" y="11">臨床/演化補充</text>'
          f'<path class="cx" d="M224 6 h34" marker-end="url(#b)"/><text class="pg" x="266" y="11">跨節關聯</text></g>')
  return f'''<svg viewBox="0 0 {VW} {H+26}" role="img" aria-label="Ch26 RNA 代謝總流程圖" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="ah"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="ah2"/></marker></defs>
{root}{''.join(out)}{legend}</svg>'''

if __name__ == '__main__':
  out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'svg.txt')
  svg = build_svg()
  open(out_path,'w',encoding='utf8').write(svg)
  print('Generated ch26map svg.txt, len=', len(svg))

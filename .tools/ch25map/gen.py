import html
W=284; GAP=34; X=[16,334,652,970,1288]; VW=1600
cols=[
 ("25.1 規則怎麼定",[
  ("k",["四大規則","semiconservative;從 origin 雙向","一律 5′→3′;semi-discontinuous"],"p.4"),
  ("n",["Meselson–Stahl:要看第二代","hybrid + light 才是半保留","全 hybrid 則是 dispersive"],"p.5"),
  ("n",["Origin:A=T rich 先解開","兩個複製叉反向前進"],"p.6–7"),
  ("k",["化學:3′-OH 攻擊 α 磷酸","PPi 水解成 2 Pi 把反應推向合成"],"p.8–9"),
  ("n",["聚合酶沒有 3′→5′ 版本","所以 lagging 股切成 Okazaki fragment"],"p.10")]),
 ("25.2 誰來做、準不準",[
  ("n",["聚合酶像一隻手","palm 催化、fingers 配對","thumb 固定 primer:template"],"p.13–15"),
  ("k",["只要兩樣:template + primer","primer 必須有自由 3′-OH","可以是 DNA,也可以是 RNA"],"p.16"),
  ("n",["保守 Asp 抓兩個 Mg²⁺","上活化 3′-OH、下固定 dNTP"],"p.16"),
  ("k",["保真度三層","幾何 → 3′→5′ 校對 → MMR","10⁻⁴ → 10⁻⁶ → 10⁻⁹"],"p.17–19"),
  ("n",["Klenow = 去掉 5′→3′ exo","完整 Pol I 才能 nick translation"],"p.20–21"),
  ("k",["Pol III 是複製主力","β clamp 撐起 processivity"],"p.22–24")]),
 ("25.3 E. coli 怎麼跑完一圈",[
  ("n",["oriC 只有 245 bp","13-mer DUE 被拆開","9-mer R 位點抓 DnaA"],"p.27"),
  ("k",["8 個 DnaA·ATP 開複合體","DnaC 把 DnaB 套上兩股"],"p.28–29"),
  ("n",["Primase 對 leading 只做一個","SSB 穩單股、gyrase 鬆正超螺旋"],"p.30–36"),
  ("n",["移除 primer:原核 nick translation","真核 RNase H + FEN1"],"p.38–39"),
  ("k",["Tus–Ter 只擋單一方向","topo IV 解開 catenane"],"p.40–41"),
  ("k",["SeqA 鎖住半甲基化 oriC","防止剛複製完又再複製"],"p.42")]),
 ("25.4 真核多了什麼",[
  ("n",["只在 S 期;一條染色體多起點","間距約 30 kb,不是每個都啟動"],"p.43–44"),
  ("k",["G1 裝機(licensing)","ORC → Cdc6/Cdt1 → Mcm2-7","= pre-RC"],"p.45"),
  ("k",["S 期開機(activation)","CDK/DDK → Sld2/3 → GINS/Cdc45","= CMG complex"],"p.46"),
  ("n",["低 CDK 准裝、高 CDK 禁裝","所以一週期只複製一次"],"p.47–48"),
  ("s",["Pol ε leading、Pol δ lagging","PCNA = β;RFC = clamp loader"],"p.49–50"),
  ("n",["Telomerase 自備 RNA 模板","補回 3′ 端,防止越複製越短"],"p.51")]),
 ("25.5 壞了怎麼修",[
  ("n",["配錯 → MMR","Dam 甲基化 GATC 分出新舊股"],"修 p.10–14"),
  ("n",["單一鹼基壞 → BER","glycosylase 切 N-糖苷鍵留 AP site"],"修 p.17–18"),
  ("k",["一整段扭曲 → NER","ABC excinuclease 兩側各切一刀","E. coli 13-mer、人類 29-mer"],"修 p.20–22"),
  ("n",["原地改回來 → direct repair","alkyltransferase 自殺酵素、AlkB"],"修 p.27–30"),
  ("k",["修不完 → TLS","Pol IV/V 沒校對,錯誤率 1/1,000"],"修 p.32–35"),
  ("s",["修復基因壞掉 → 癌","XP、HNPCC/Lynch、BRCA1/2"],"修 p.8–9, 25")])]
LH=20; PAD=12
def h(lines): return PAD*2+len(lines)*LH+14
out=[]; boxpos={}
ROOT_W=440; ROOT_X=(VW-ROOT_W)/2; RCX=VW/2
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
# A: 25.2 fidelity -> 25.5 MMR  (third checkpoint IS mismatch repair)
x1,y1=mid_r(1,3); x2,y2=mid_l(4,0)
out.append(f'<path class="cx" d="M{x1} {y1} C{x1+120} {y1-60},{x2-120} {y2-60},{x2-2} {y2}" marker-end="url(#b)"/>')
badge((x1+x2)/2,(y1+y2)/2-52,"A")
# B: 25.1 Okazaki -> 25.3 primer removal
x1,y1=mid_r(0,4); x2,y2=mid_l(2,3)
out.append(f'<path class="cx" d="M{x1} {y1} C{x1+90} {y1},{x2-90} {y2},{x2-2} {y2}" marker-end="url(#b)"/>')
badge((x1+x2)/2,(y1+y2)/2,"B")
# C: 25.2 Pol III / beta clamp -> 25.4 enzyme table
x1,y1=mid_r(1,5); x2,y2=mid_l(3,4)
out.append(f'<path class="cx" d="M{x1} {y1} C{x1+90} {y1},{x2-90} {y2},{x2-2} {y2}" marker-end="url(#b)"/>')
badge((x1+x2)/2,(y1+y2)/2,"C")
H=ymax+20
root=(f'<rect class="rt" x="{ROOT_X}" y="{ROOT_Y}" width="{ROOT_W}" height="{ROOT_H}" rx="12"/>'
      f'<text class="rtt" x="{RCX}" y="{ROOT_Y+25}" text-anchor="middle">問題:兩公尺的資訊要一字不差地抄完</text>'
      f'<text class="t2" x="{RCX}" y="{ROOT_Y+46}" text-anchor="middle" fill="#fff">而且每天還有上萬個損傷要修掉</text>')
legend=(f'<g transform="translate(20,{H})"><rect class="b k" width="16" height="12" rx="3"/><text class="pg" x="22" y="11">必考核心</text>'
        f'<rect class="b s" x="100" width="16" height="12" rx="3"/><text class="pg" x="122" y="11">對照/補充</text>'
        f'<path class="cx" d="M210 6 h34" marker-end="url(#b)"/><text class="pg" x="252" y="11">跨節關聯</text></g>')
svg=f'''<svg viewBox="0 0 {VW} {H+26}" role="img" aria-label="Ch25 DNA 複製與修復總流程圖" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="ah"/></marker>
<marker id="b" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" class="ah2"/></marker></defs>
{root}{''.join(out)}{legend}</svg>'''
open('/home/claude/ch25map/svg.txt','w',encoding='utf8').write(svg)
print('H',H,'vw',VW)

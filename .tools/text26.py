# -*- coding: utf-8 -*-
STORY = """<h2>這一章的主線</h2>
<div class="story">
<p><span class="q">DNA 鎖在細胞核裡，不能直接當蛋白質藍圖；細胞得挑對區段抄成 RNA、修剪加帽加尾、調控壽命，甚至在病毒與染色體末端還得把 RNA 倒抄回 DNA。</span>
Ch26 的五個小節，就是把「RNA 的一生」拆成五道必須依序解開的工程問題。</p>
<ol>
<li><b>問題一：只抄單一基因、不靠引子，怎麼精準起跑又準時煞車？</b>
<b>26.1</b> 看細菌的最小完整系統：化學反應與複製一樣是 <b>5′→3′、3′-OH 親核攻擊 α 磷酸、雙 Mg²⁺</b>，但 RNA 聚合酶不需要 primer、只抄局部雙股裡的單一股。
核心酶（α₂ββ′ω）靠可抽換的 <b>σ 因子</b>認出 <b>-35 / -10 (Pribnow box)</b> 啟動子起跑，進入延長就換 <b>NusA</b>，最後用 <b>ρ-independent (hairpin + U)</b> 或 <b>ρ-dependent (rut + ATP 解旋)</b> 煞車。</li>
<li><b>問題二：真核細胞核裡分工更細，怎麼協調啟動、延長與修復？</b>
<b>26.2</b> 把細菌一台機器拆成 <b>Pol I / II / III</b> 三台專機（rRNA / mRNA / tRNA &amp; 5S rRNA），其中 <b>Pol II</b> 仰賴 TFIID/TBP 等通盤轉錄因子組裝 <b>PIC</b>。
真正的總開關是 RBP1 尾巴上的 <b>CTD（—YSPTSPS— 重複）</b>：<b>TFIIH</b> 一手解旋、一手磷酸化 CTD 推向延長，遇損傷還能招來 NER。原核與真核的差異正是 <b>Rifampin</b> 與 <b>α-amanitin</b> 的選擇性藥理基礎。</li>
<li><b>問題三：真核初級轉錄本滿是內含子又怕被啃，怎麼加工成成熟 mRNA？</b>
<b>26.3</b> 的三大加工全掛在<b>磷酸化 Pol II CTD</b> 上共轉錄同步進行：<b>5′ Cap</b>（7-mG 5′,5′-三磷酸反接，讓兩端都有自由 3′-OH）、<b>剪接</b>（四類 intron，其中最大宗的 spliceosome 與 Group II 同用 2′-OH 套繩機制）、<b>3′ Poly(A) tail</b>（辨識 AAUAAA 切開後由 PAP <b>不需模板</b>接上）。
同一段基因還能靠 alternative splicing 與 poly(A) 選位生出不同蛋白（Calcitonin/CGRP），而調控剪接正是 <b>SMA</b> 藥物（Spinraza、Evrysdi）的原理。</li>
<li><b>問題四：編碼以外的 rRNA、tRNA、miRNA 怎麼熟成？用完的 mRNA 怎麼回收？</b>
<b>26.4</b> 補齊非編碼 RNA 的熟成與降解：<b>tRNA 具最多修飾（81 種）</b>並由 nucleotidyltransferase 補上 <b>3′-CCA</b>；真核 rRNA 靠 <b>snoRNP</b>（Box H/ACA 做 Ψ、Box C/D 做 2′-O-甲基化）導引；<b>miRNA</b> 走 Drosha → Exportin-5 → Dicer → RISC 靜默目標 mRNA。
壽命方面，真核 mRNA 平均 3 小時（Exosome 降解）、原核僅 1.5 分鐘（RNase E/Y/J 與可逆磷酸解的 PNPase）。</li>
<li><b>問題五：資訊真的只能單向流嗎？RNA 能不能倒回 DNA、甚至自己催化自己？</b>
<b>26.5</b> 擴充中心法則：<b>反轉錄酶（RT）</b>以宿主 tRNA 為引子把病毒 RNA 抄成 dsDNA 並由 integrase 嵌進宿主（兩端 <b>LTR</b>），但無 3′→5′ 校對造成高突變率，也給了 <b>AZT</b>（缺 3′-OH 鏈終止劑）與蛋白酶抑制劑切入點。
細胞自己也有特化 RT —— <b>Telomerase</b>（RNP）自帶 RNA 模板延長 3′ 端並以 <b>T loop + TRF1/2</b> 護尾；最後從四膜蟲自剪接核酶與 <b>SELEX</b> 回到 <b>RNA 世界假說</b>。</li>
</ol>
<p>五節是一條線：<b>原核轉錄最小模型（26.1）→ 真核三聚合酶、CTD 與藥物（26.2）→ mRNA 共轉錄三加工（26.3）→ rRNA/tRNA/miRNA 與降解（26.4）→ 反轉錄、端粒酶與 RNA 世界（26.5）</b>。
往前接 <b>Ch25</b>：轉錄同樣是 5′→3′ 雙 Mg²⁺ 親核攻擊、同樣會在前方擠出正超螺旋靠 topoisomerase 收拾，TFIIH 直接連到 25.5 的 TC-NER，而 26.5 的 Telomerase 正好解開 25.4 的染色體末端複製難題。</p>
</div>"""

SX = {
"26.1": """<p class="sx"><span class="q">這一節在解決：不用 primer、只抄單股局部區段，細菌怎麼精準開工又收工？</span>
先把<b>轉錄 vs 複製的三個差別</b>記死（免 primer、局部區段、單股模板），再看 <b>α₂ββ′ω 核心酶＋可抽換 σ 因子</b>的模組化設計：
<b>σ⁷⁰ 負責認 -35 (TTGACA) 與 -10 (Pribnow box TATAAT)</b>，一旦開始延長就功成身退交棒給 <b>NusA</b>；
遇到熱休克等壓力只要換成 <b>σ³²</b> 就能一次切換整批基因（國考高頻）。
最後記住兩種原核終止：<b>ρ-independent 靠 hairpin + poly-U</b> 自己掉下來，<b>ρ-dependent 靠 rut 序列 + ATP 依賴性解旋酶</b>追上拆散。</p>""",

"26.2": """<p class="sx"><span class="q">這一節在解決：真核細胞核裡有三台 RNA 聚合酶，Pol II 怎麼被層層啟動，又怎麼被藥物精準攔截？</span>
第一必背表是 <b>Pol I / II / III 的定位、產物與 α-amanitin 敏感度</b>（連考三題國考！）。
第二主軸是 <b>Pol II 的 CTD（—YSPTSPS—）</b>：PIC 依序組裝 <b>TFIID/TBP → TFIIB/A → Pol II–TFIIF → TFIIE/H</b> 後，
由 <b>TFIIH 磷酸化 CTD</b> 才切入延長，同時 TFIIH 也是 <b>NER 修復因子</b>。
第三是三大藥物選擇性：<b>Actinomycin D</b> 夾 G≡C 兩邊都擋、<b>Rifampin</b> 鎖死細菌 β 次單元治肺結核、<b>α-amanitin</b> 猛攻真核 Pol II。</p>""",

"26.3": """<p class="sx"><span class="q">這一節在解決：剛抄出來的真核 pre-mRNA 充滿內含子又脆弱，怎麼同時加帽、剪接、加尾？</span>
核心觀念只有一句：<b>5′ Cap、Splicing、3′ Poly(A) 三件事全都掛在磷酸化 CTD 上共轉錄同步進行</b>（不必等加尾完才剪接！）。
細節考點集中在四個必考處：① <b>5′ Cap 是 5′,5′-triphosphate 反接</b>，使真核 mRNA 兩端都有自由 3′-OH；
② <b>四類 intron</b> 比較（Group I 外來 G 攻擊；Group II 與 Spliceosome 都是內部 A 的 2′-OH 形成 <b>lariat 套繩</b>；tRNA 靠蛋白酵素）；
③ <b>Polyadenylate polymerase 不靠模板</b>，認 <b>AAUAAA</b> 切開後直接接 80–250 個 A（細菌 poly(A) 反而促降解）；
④ 選擇性剪接（Calcitonin/CGRP）與 <b>SMA 三種治療藥物</b>（Zolgensma、Spinraza、Evrysdi）。</p>""",

"26.4": """<p class="sx"><span class="q">這一節在解決：rRNA、tRNA、miRNA 怎麼靠剪裁與修飾成熟？用完的 mRNA 怎麼控制壽命？</span>
這一節最常考的數字與配對很集中：修飾核苷酸最多的是 <b>tRNA（81 種）</b>，其次 rRNA（30 種），且所有成熟 tRNA 的 3′ 端都由 nucleotidyltransferase 補上 <b>-CCA-3′-OH</b>。
真核 rRNA 修飾由 <b>snoRNP</b> 導引，口訣 <b>Box H/ACA → 假尿苷 (Ψ)</b>、<b>Box C/D → 2′-O-甲基化</b>（也順便串起 mRNA 疫苗用假尿苷降發炎的原理）。
<b>miRNA</b> 記流程 <b>pri-miRNA → Drosha → pre-miRNA → Exportin-5 → Dicer → RISC</b>；降解則比較真核 <b>Exosome</b>（半衰期 ~3 hr）與原核 <b>RNase E / PNPase</b>（~1.5 min）。</p>""",

"26.5": """<p class="sx"><span class="q">這一節在解決：RNA 怎麼倒抄回 DNA？這個機制如何串起 HIV 藥物、癌症端粒與生命起源？</span>
<b>反轉錄酶（RT）</b>身兼三職（RNA→DNA、降解 RNA、DNA→DNA），用宿主 <b>tRNA 當引子</b>卻<b>缺乏 3′→5′ 校對</b>，導致 HIV 高突變。
國考連考五次的 <b>AZT</b> 就是缺 3′-OH 的 dTTP 類似物（chain terminator），常與模擬過渡態的 <b>HIV 蛋白酶抑制劑</b>合併治療；反轉錄病毒基因體則記 <b>LTR–gag–pol–env–LTR</b>。
把同一個反轉錄原理搬進人類細胞就是 <b>Telomerase</b>（自帶 ~150 nt RNA 模板延伸 3′ 端 + T loop / TRF1,2 保護，癌細胞活性高致不老化）。
最後以四膜蟲核酶、Joyce 交叉複製核酶與 <b>SELEX（aptamer 篩選）</b>呼應 <b>RNA 世界假說</b>。</p>""",
}

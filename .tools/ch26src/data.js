const QUIZ=[
// ==================== 26.1 原核轉錄與終止 (20 題) ====================
{c:"26.1",s:"p.2 · Types of RNA",q:"Which feature explains why RNA displays much greater structural diversity than DNA, and what are catalytic RNAs called?",a:2,o:[
["RNA is strictly double-stranded; catalytic RNAs are called spliceosomes","RNA 主要以單股形式存在；spliceosome 是 RNP 複合體，不是催化 RNA 的通稱。"],
["RNA lacks a 2'-OH group; catalytic RNAs are called aptamers","缺 2'-OH 的是 DNA；aptamer 是結合特定配體的寡核苷酸。"],
["RNA functions primarily as a single strand; catalytic RNAs are called ribozymes","正確。單股摺疊賦予 RNA 多樣的三維結構，具催化活性的 RNA 稱為 ribozyme（核酶）。"],
["RNA contains thymine instead of uracil; catalytic RNAs are called snRNPs","RNA 含 uracil（非 thymine）；snRNP 是小核核糖核蛋白。"]]},
{c:"26.1",s:"p.5 · Transcription vs Replication",q:"Which statement correctly identifies three key differences between RNA transcription and DNA replication?",a:0,o:[
["Transcription needs no primer, copies only limited segments, and uses only one DNA strand as template","正確。這是轉錄與 DNA 複製最核心的三個差異。"],
["Transcription runs 3'→5', requires an RNA primer, and copies both strands completely","轉錄方向仍是 5'→3'、不需要引子，且只抄局部單股。"],
["Transcription requires a DNA primer, copies the entire chromosome, and uses dNTPs","全錯：免 primer、只抄局部基因、底物是 NTP。"],
["Transcription has no initiation phase, uses two templates per RNA, and needs helicase DnaB","轉錄同樣分起始、延長、終止，且不靠 DnaB。"]]},
{c:"26.1",s:"p.6, 10, 15 · RNA polymerase catalysis (國考 醫師 104-1)",q:"Which statement is NOT a property of transcription catalyzed by RNA polymerase?",a:2,o:[
["It covers roughly 35 bp of DNA when bound","正確敘述：RNA 聚合酶結合 DNA 涵蓋約 35 bp。"],
["It requires Mg²⁺ ions as essential cofactors","正確敘述：雙 Mg²⁺ 離子參與活化 3'-OH 與穩定過渡態及 PPi 離去。"],
["It adds incoming nucleotides onto the 5'-OH end of the growing RNA strand","正確（此項錯誤）。RNA 合成與 DNA 複製相同，是於成長鏈的 3'-OH 末端攻擊進來 NTP 的 α-磷酸！"],
["It elongates the RNA chain in the 5'→3' direction","正確敘述：所有核酸聚合酶一律 5'→3' 延長。"]]},
{c:"26.1",s:"p.8 · Base-catalyzed RNA hydrolysis",q:"Why is RNA much more susceptible to alkaline hydrolysis than DNA?",a:1,o:[
["Uracil undergoes rapid ring cleavage at high pH","鹼水解的化學關鍵在核糖的 2'-OH，不是 uracil。"],
["The 2'-OH group of ribose attacks the adjacent phosphodiester bond to form a 2',3'-cyclic monophosphate intermediate","正確。2'-OH 去質子化後進行分子內親核攻擊形成 2',3'-環單磷酸，再水解為 2'- 與 3'-單磷酸混合物。"],
["RNA has a positively charged phosphate backbone that attracts OH⁻","RNA 與 DNA 的磷酸骨架皆帶負電。"],
["RNA polymerases leave nicks every 10 nucleotides","RNA 鏈是完整連續的磷酸雙酯鍵。"]]},
{c:"26.1",s:"p.9 · Template vs Coding strand",q:"In transcription, how does the base sequence of the newly synthesized RNA compare with the two DNA strands?",a:3,o:[
["It is identical to the template strand (with T replaced by U)","RNA 與 template strand 是「互補」反平行，不是相同。"],
["It is complementary to the coding strand (with T replaced by U)","RNA 與 coding strand 相同，與 template strand 互補。"],
["Only one specific strand of the entire chromosome can ever serve as a template","雙股 DNA 的兩股在不同基因上皆可作為模板股。"],
["It is complementary to the template strand and identical in sequence to the coding strand (with T replaced by U)","正確。Coding strand 又稱非模板股，序列與轉錄出的 RNA 一致（僅 T→U）。"]]},
{c:"26.1",s:"p.10 · Two-Mg²⁺ mechanism",q:"In the active site of RNA polymerase, what are the roles of the two Mg²⁺ ions?",a:0,o:[
["One coordinates the α-phosphate to facilitate 3'-OH SN2 attack; the other aids PPi displacement; both stabilize the negatively charged transition state","正確。左側 Mg²⁺ 助 3'-OH 親核攻擊 α-磷酸，右側 Mg²⁺ 助 PPi 離去。"],
["One unwinds the DNA duplex while the other hydrolyzes ATP","轉錄不需要水解 ATP 來驅動雙股解旋。"],
["One methylates the 5' cap while the other binds the σ subunit","5' 加帽由專門的加帽酵素執行，不是聚合酶活性位的 Mg²⁺。"],
["One performs 3'→5' proofreading while the other removes RNA primers","RNA 聚合酶缺乏專責 3'→5' 校對位點，也不需移除 primer。"]]},
{c:"26.1",s:"p.13–14 · Core enzyme vs Holoenzyme (國考 醫師 102-1)",q:"Which subunit is NOT part of the bacterial RNA polymerase core enzyme?",a:3,o:[
["α subunit","α₂ 屬於核心酶 α₂ββ′ω，負責組裝骨架並結合 UP element。"],
["β subunit","β 屬於核心酶，為主要催化中心。"],
["β′ subunit","β′ 屬於核心酶，負責結合 DNA。"],
["σ subunit","正確。核心酶為 α₂ββ′ω，不含 σ 因子；加上 σ 才構成全酶（holoenzyme）。"]]},
{c:"26.1",s:"p.13–14 · Role of σ factor (國考 醫師 102-2)",q:"What is the primary function of the σ (sigma) factor in E. coli RNA polymerase?",a:1,o:[
["It binds the promoter alone first and then hydrolyzes ATP to recruit core enzyme","σ 先與核心酶組裝成全酶，再一起專一辨識啟動子，不靠水解 ATP。"],
["After binding the core enzyme, it ensures specific recognition and binding of RNA polymerase to DNA promoters","正確。σ 暫時結合核心酶以導引至啟動子，並協助新生 RNA 穿過出口通道。"],
["It terminates RNA chain synthesis at hairpin sequences","終止由髮夾結構或 ρ 蛋白執行，σ 在 promoter clearance 時就已離開。"],
["It catalyzes phosphodiester bond formation and DNA unwinding exclusively","主要催化位點位於 β 次單元。"]]},
{c:"26.1",s:"p.13–14 · Bacterial polymerase subunits",q:"Which pairing of bacterial RNA polymerase subunit and function is correct?",a:0,o:[
["α binds UP elements; β is the main catalytic site; β′ binds DNA; ω protects against denaturation","正確。蟹鉗全酶六次單元（α₂ββ′ω + σ）分工清楚。"],
["α is the catalytic site; β binds UP elements; ω unwinds the transcription bubble","α 與 β 的功能對調，ω 是保護聚合酶免於變性。"],
["β′ protects against denaturation; ω binds DNA; σ forms the crab claw core","ω 防變性、β′ 結合 DNA、σ 不在核心酶內。"],
["β binds only ρ protein; α hydrolyzes PPi; β′ binds GTP exclusively","皆非講義所述次單元功能。"]]},
{c:"26.1",s:"p.15 · Transcription bubble and supercoiling",q:"How long are the unwound transcription bubble and the RNA–DNA hybrid in bacterial transcription, and what topological stress is generated?",a:2,o:[
["~50 bp bubble and ~25 bp hybrid; negative supercoils ahead and positive behind","長度過大，且前後超螺旋方向顛倒。"],
["~8 bp bubble and ~17 bp hybrid; no supercoils because RNA polymerase rotates freely","數字對調，且聚合酶旋轉受阻會產生超螺旋。"],
["~17 bp bubble and ~8 bp hybrid; positive supercoils ahead (relieved by topoisomerase) and negative supercoils behind","正確。延長速率約 50–90 nt/s，前方正超螺旋靠 topoisomerase 解除。"],
["~17 bp bubble and ~17 bp hybrid; positive supercoils on both sides","Hybrid 僅約 8 bp，且後方為負超螺旋。"]]},
{c:"26.1",s:"p.16 · Fidelity of RNA polymerase",q:"Why is the error rate of RNA polymerase (~1 in 10⁴–10⁵) much higher than that of DNA polymerase, and why is this tolerable?",a:1,o:[
["RNA polymerase uses dNTPs by mistake; errors are corrected by mismatch repair","RNA 聚合酶用 NTP，且 MMR 只作用於 DNA。"],
["RNA polymerase lacks a dedicated 3'→5' proofreading exonuclease site; multiple RNA copies are made and continually replaced","正確。單一基因會轉錄多份 RNA 且會定期降解更新，因此不需像 DNA 複製那樣耗能校對。"],
["RNA polymerase moves 100 times faster than DNA Pol III","RNA pol 速率 50–90 nt/s，比 DNA Pol III（250–1,000 nt/s）慢得多。"],
["Base-pair geometry does not apply to RNA synthesis","鹼基配對幾何依然決定基本選鹼準確度（10⁻⁴–10⁵）。"]]},
{c:"26.1",s:"p.17, 19 · E. coli promoter elements",q:"Which combination correctly describes the consensus sequences of a strong E. coli promoter (e.g., an rRNA gene)?",a:3,o:[
["-30 TATA box (TATAAA) and +1 Inr sequence","這是真核 RNA Pol II 的啟動子元件。"],
["-35 TATAAT and -10 TTGACA, plus a GC-rich UP element","−35 與 −10 序列對調，且 UP element 富含 AT（非 GC）。"],
["-70 CAAT box, -35 GC box, and -10 AAUAAA","CAAT/GC box 是真核啟動子；AAUAAA 是真核 poly(A) 訊號。"],
["UP element (-60 to -40, AT-rich, binds α), -35 region (TTGACA), and -10 Pribnow box (TATAAT), both recognized by σ⁷⁰","正確。E. coli 啟動子涵蓋 −70 至 +30 bp，高表現基因常具 AT-rich 的 UP element。"]]},
{c:"26.1",s:"p.18 · DNase I footprinting",q:"In a DNase I footprinting assay of an E. coli promoter, what do the missing bands in the '+ RNA polymerase' lane represent?",a:0,o:[
["The specific promoter region physically bound and protected from DNase I cleavage by RNA polymerase","正確。聚合酶覆蓋處擋住 DNase I 切割，因此電泳膠片上出現空白「足跡」。"],
["Regions where RNA polymerase itself cleaved the DNA","RNA 聚合酶不切割 DNA 骨架。"],
["A=T rich sequences that denatured before electrophoresis","這不是變性造成，而是酵素保護免於 DNase I 切割。"],
["Newly synthesized RNA fragments that migrated off the gel","Footprinting 偵測的是單端放射標記的 DNA 片段。"]]},
{c:"26.1",s:"p.20–23 · Stages of bacterial transcription",q:"Place the events of E. coli transcription in the correct chronological sequence.",a:2,o:[
["Open complex → Closed complex → NusA binds → σ binds → Termination","Closed complex 必在 Open complex 之前，且 σ 在起始前結合、延長時才換 NusA。"],
["Closed complex → σ dissociates → Open complex → Promoter clearance → NusA dissociates","必須先形成 Open complex 開始合成 RNA，才會發生 promoter clearance 與 σ 解離。"],
["Closed complex → Open complex (−10 to +3 unwound) → Initiation & promoter clearance (σ leaves) → Elongation with NusA → Termination & recycling","正確。六個步驟依序進行，終止後 NusA 離開、核心酶再接上 σ 展開新循環。"],
["NusA binds promoter → Open complex → σ replaces NusA → Termination","σ 負責起始，NusA 負責延長，角色顛倒。"]]},
{c:"26.1",s:"p.24–25 · Prokaryotic gene regulation (國考 醫師 103-2)",q:"Which mechanism is most commonly used by prokaryotes to coordinate changes in gene expression?",a:1,o:[
["Binding transcription factors to distant enhancers to speed up elongation","遠端 enhancer 調控是真核的典型機制。"],
["Exchanging the σ (sigma) factor associated with RNA polymerase","正確。更換不同 σ 次單元（如熱休克換 σ³²）可立即切換整組啟動子的辨識。"],
["Adding a 5' 7-methylguanosine cap to stabilize mRNA","5' 7-mG 加帽是真核 mRNA 的加工，不是原核主要調控。"],
["Phosphorylating excess tyrosine residues on DNA","原核不靠磷酸化 DNA 上的酪胺酸調控轉錄。"]]},
{c:"26.1",s:"p.24–25 · Seven E. coli σ subunits (Table 26-1)",q:"In E. coli, which σ subunit handles most housekeeping genes, and which one replaces it during heat shock?",a:0,o:[
["σ⁷⁰ for housekeeping (~78% of holoenzyme); σ³² for heat-shock promoters","正確。另如 σ⁵⁴ 調控氮含量、σ²⁸ 管鞭毛與趨化、σ³⁸ 管穩定期。"],
["σ³² for housekeeping; σ⁷⁰ for heat-shock genes","兩者對調了。"],
["σ²⁸ for housekeeping; σ⁵⁴ for heat-shock genes","σ²⁸ 管鞭毛與趨化性；σ⁵⁴ 調控細胞氮濃度。"],
["σ¹⁸ for housekeeping; σ³⁸ for heat-shock genes","σ¹⁸ 與檸檬酸鐵運輸等胞質外功能有關；σ³⁸ 管穩定期基因。"]]},
{c:"26.1",s:"p.25 · Controlling σ factor availability",q:"Besides regulated synthesis/degradation and posttranslational modification, what else controls the availability of specific bacterial σ subunits?",a:3,o:[
["Alternative splicing of the σ mRNA","細菌幾乎沒有剪接體，不靠選擇性剪接調控 σ。"],
["Covalent attachment of ubiquitin by the proteasome","Ubiquitin–proteasome 是真核系統。"],
["Methylation of GATC sites by Dam methylase","Dam 甲基化參與 DNA 複製再起始與 MMR。"],
["Anti-σ proteins that bind and sequester specific σ subunits","正確。Anti-σ 蛋白可扣留特定 σ 次單元，阻斷其啟動轉錄。"]]},
{c:"26.1",s:"p.26–27 · ρ-independent termination",q:"What are the two hallmark features of a bacterial ρ-independent (intrinsic) terminator?",a:2,o:[
["A CA-rich rut element and an ATP-dependent helicase","這是 ρ-dependent 終止的特徵。"],
["A 5'-AAUAAA-3' box and a downstream G/U-rich region","這是真核 mRNA 3' polyadenylation 的切割訊號。"],
["A self-complementary RNA region forming a hairpin, followed by a string of U residues (from conserved A residues on the template) near the 3' end","正確。髮夾使聚合酶停頓並破壞 RNA–DNA hybrid 中脆弱的 A–U 配對，讓轉錄本脫離。"],
["A 20 bp Ter sequence bound by the Tus protein","Tus–Ter 是 E. coli DNA 複製的終止系統。"]]},
{c:"26.1",s:"p.28 · ρ-dependent termination",q:"How does the bacterial ρ (rho) protein promote transcription termination?",a:1,o:[
["It binds the −10 Pribnow box and pulls RNA polymerase backward","ρ 結合的是新生 RNA 上的 rut 序列，不是 DNA 啟動子。"],
["It recognizes a CA-rich rut element on the RNA and uses ATP-dependent RNA–DNA helicase activity to translocate along RNA and release the transcript","正確。ρ-dependent 終止子缺少模板重複 A，仰賴 rut 序列與 ρ 水解 ATP 解旋釋放轉錄本。"],
["It cleaves the DNA template with an endonuclease domain","ρ 是解旋酶，不切斷 DNA 模板。"],
["It adds a poly(A) tail that destabilizes the RNA polymerase","細菌 poly(A) 促進 mRNA 降解，但與 ρ 終止機制不同。"]]},
{c:"26.1",s:"p.26 · Processivity of RNA polymerase",q:"What happens if bacterial RNA polymerase dissociates prematurely from the DNA template before reaching a terminator?",a:0,o:[
["It cannot resume from the midpoint and must restart transcription from the promoter","正確。因此轉錄必須維持高 processivity，只在特定終止訊號處才放手。"],
["DNA Pol I extends the incomplete RNA strand using dNTPs","DNA 聚合酶不會接著合成 mRNA。"],
["NusA re-attaches the RNA 3' end to the DNA template so elongation resumes","一旦完全解離便無法從中段續抄。"],
["Polyadenylate polymerase finishes the remaining coding sequence","PAP 不具模板依賴性，只能加 A。"]]},

// ==================== 26.2 真核轉錄與藥物 (19 題) ====================
{c:"26.2",s:"p.30, 46 · Eukaryotic RNA Pol I (國考 醫師 100-2)",q:"In vertebrates, which enzyme synthesizes the precursor for 18S, 5.8S, and 28S rRNA, and where is it located?",a:0,o:[
["RNA polymerase I, in the nucleolus","正確。Pol I 位於核仁，合成 18S、5.8S、28S rRNA 的前驅物（對 α-amanitin 不敏感）。"],
["RNA polymerase II, in the nucleoplasm","Pol II 位於核質，合成 hnRNA/mRNA 與多數 snRNA。"],
["RNA polymerase III, in the nucleolus","Pol III 位於核質，合成 tRNA、5S rRNA 與 U6 snRNA。"],
["Ribosomal RNase, in the cytoplasm","RNase 負責切割加工，不是合成 rRNA 的聚合酶。"]]},
{c:"26.2",s:"p.30, 46 · Eukaryotic RNA Pol II (國考 醫師 100-1)",q:"Which transcript is a direct product of eukaryotic RNA polymerase II?",a:1,o:[
["28S rRNA","28S rRNA 由 Pol I 合成。"],
["hnRNA (pre-mRNA) and mRNA","正確。Pol II 合成 hnRNA/mRNA 及許多 ncRNA。"],
["tRNA","所有 tRNA 由 Pol III 合成。"],
["5S rRNA","5S rRNA 由 Pol III 合成（與 18S/5.8S/28S 不同！）。"]]},
{c:"26.2",s:"p.30, 46 · Eukaryotic RNA Pol III (國考 牙醫師 110-1)",q:"Which eukaryotic enzyme synthesizes all tRNA molecules, 5S rRNA, and U6 snRNA?",a:3,o:[
["Poly(A) polymerase","PAP 負責在 3' 端不靠模板加上 poly(A) tail。"],
["RNA polymerase I","Pol I 合成 18S、5.8S、28S rRNA。"],
["RNA polymerase II","Pol II 合成 mRNA 與多數 snRNA（但 U6 snRNA 由 Pol III 合成！）。"],
["RNA polymerase III","正確。Pol III 位於核質，合成 tRNA、5S rRNA 及含 U6 snRNA 的 ncRNA。"]]},
{c:"26.2",s:"p.31 · Subunit homology of RNA Pol II",q:"Eukaryotic RNA polymerase II has 12 subunits (MW >510,000). How do its core subunits correspond to bacterial RNA polymerase?",a:2,o:[
["RBP1 ↔ α; RBP2 ↔ σ; RBP3/11 ↔ ω","對應完全錯誤。"],
["RBP1 ↔ β; RBP2 ↔ β′; RBP3/11 ↔ σ","RBP1 與 RBP2 剛好對調了。"],
["RBP1 ↔ β′; RBP2 ↔ β; RBP3 and RBP11 ↔ the two α subunits","正確。最大的 RBP1 同源於細菌 β′，RBP2 類似 β，RBP3/11 對應兩個 α。"],
["RBP1 ↔ ω; RBP2 ↔ α; RBP3/11 ↔ β′","與細菌核心次單元同源關係不符。"]]},
{c:"26.2",s:"p.32, 41 · CTD of RBP1",q:"What is the consensus heptad repeat of the Pol II RBP1 carboxyl-terminal domain (CTD), and how many repeats exist in yeast versus humans?",a:0,o:[
["—YSPTSPS—; 26 repeats in yeast and 52 repeats in mice/humans","正確。主要在 Ser（S）殘基上動態磷酸化，以協調轉錄與共轉錄 RNA 加工。"],
["—TATAAT—; 13 repeats in yeast and 26 in humans","TATAAT 是原核 Pribnow box 的 DNA 序列。"],
["—YSPTSPS—; 52 repeats in yeast and 26 in humans","酵母與人類的重複次數對調了。"],
["—AAUAAA—; 80 repeats in yeast and 250 in humans","AAUAAA 是 poly(A) 訊號，80–250 是 poly(A) 尾的腺苷酸數目。"]]},
{c:"26.2",s:"p.35, 37 · Eukaryotic promoters (國考 醫師 103-1)",q:"Which statement about eukaryotic gene promoters is FALSE?",a:2,o:[
["Some promoters contain an initiator element (Inr, YYAN(T/A)YY) near the +1 transcription start site","正確敘述：許多 Pol II 啟動子在 +1 處具 Inr 元件。"],
["Some promoters contain a GC box (5'-GGGCGG-3') or CAAT box (5'-GGNCAATCT-3')","正確敘述：GC box 與 CAAT box 皆常見於真核 Pol II 啟動子。"],
["Some eukaryotic nuclear promoters contain a Pribnow box","正確（此項錯誤）。Pribnow box（-10 TATAAT）是細菌原核啟動子特有，真核不含！"],
["Some promoters contain a TATA box (TATAAA) around −30","正確敘述：約 20% 人類啟動子含 −30 TATA box。"]]},
{c:"26.2",s:"p.35 · TATA-less human promoters",q:"Roughly 80% of human Pol II promoters lack a TATA box. How are TBP and Pol II still positioned accurately?",a:1,o:[
["σ⁷⁰ substitutes for TBP to locate the promoter","σ⁷⁰ 是原核細菌的轉錄起始因子。"],
["TBP functions as part of the larger TFIID complex, which recognizes alternative sequences such as the Inr element","正確。即使沒有 TATA box，TFIID 仍藉與 Inr 等序列的交互作用正確定位 TBP 與 Pol II。"],
["TFIIH directly binds the −35 TTGACA sequence","−35 TTGACA 是細菌啟動子序列。"],
["Pol II binds randomly and scans until it hits the first AUG codon","AUG 是轉譯起始密碼子，不是轉錄起點。"]]},
{c:"26.2",s:"p.33–35 · PIC assembly order",q:"Which sequence best reflects the step-by-step assembly of the closed Pol II preinitiation complex (PIC)?",a:3,o:[
["Pol II → TFIID → TFIIH → TFIIB","TFIID/TBP 必須最先認出啟動子。"],
["TFIIH → TFIIE → TFIID → Pol II–TFIIF","TFIIE 與 TFIIH 是最後才加入形成閉合 PIC 的因子。"],
["TFIIA → TFIIF → TBP → TFIIE","TBP/TFIID 先結合 DNA，TFIIB/A 才來穩定。"],
["TFIID (TBP) binds promoter → TFIIB & TFIIA stabilize → Pol II–TFIIF joins → TFIIE & TFIIH join","正確。完整活性起始複合體可包含超過 50 條多肽。"]]},
{c:"26.2",s:"p.34–35, 42 · Role of TFIIF",q:"What is the specific role of TFIIF during eukaryotic Pol II transcription?",a:0,o:[
["It protects and guides Pol II to the promoter, reduces nonspecific DNA binding, and stays associated with Pol II throughout elongation","正確。TFIIE 與 TFIIH 在合成 60–70 nt 後會離開，唯獨 TFIIF 持續伴隨 Pol II 延長。"],
["It phosphorylates the CTD of Pol II on Tyr residues","磷酸化 CTD Ser 的是 TFIIH 與 CDK9 (pTEFb)。"],
["It unwinds DNA at the Inr site using ATP-dependent helicase activity","解旋 Inr DNA 是 TFIIH 的功能。"],
["It dephosphorylates the CTD at transcription termination","去磷酸化由 termination factors 執行。"]]},
{c:"26.2",s:"p.40 · Transcription & DNA repair coupling (國考)",q:"Which eukaryotic protein complex participates in BOTH RNA transcription and DNA repair (NER)?",a:3,o:[
["TFIIA","TFIIA 僅協助穩定 TBP–TFIIB 複合體。"],
["TFIID","TFIID 負責辨識啟動子定位 TBP。"],
["TFIIF","TFIIF 護送 Pol II 並伴隨延長，不主導 NER 招募。"],
["TFIIH","正確。TFIIH 在轉錄時具 helicase 與 CTD 激酶活性；若 Pol II 撞上 DNA 損傷停滯，TFIIH 會互動並招募 NER 複合體。"]]},
{c:"26.2",s:"p.40–41 · CTD phosphorylation trigger (國考 醫師 101-1)",q:"When the carboxyl-terminal domain (CTD) of eukaryotic RNA polymerase II is phosphorylated, which phase begins?",a:1,o:[
["Assembly of the closed preinitiation complex","閉合 PIC 是在 CTD 尚未磷酸化時組裝的。"],
["Elongation","正確。TFIIH 與 CDK9（pTEFb）磷酸化 CTD 的 Ser 殘基引發構形改變，推動 Pol II 進入延長階段。"],
["Termination","終止時反而是將 CTD 去磷酸化。"],
["Carboxylation","與 CTD 磷酸化無關。"]]},
{c:"26.2",s:"p.42–43 · Release of GTFs and termination",q:"During the transition from initiation to elongation (initial 60–70 nt) and at termination of Pol II transcription, what happens?",a:2,o:[
["TFIIF leaves first, TFIIH stays to the end, and termination phosphorylates CTD","正好相反：TFIIE/H 離開、TFIIF 留任、終止去磷酸化 CTD。"],
["All GTFs remain bound until termination, when Pol II is degraded","TFIIE/H 早期即離開，且 Pol II 在終止後會被回收再利用。"],
["TFIIE and then TFIIH are released while TFIIF stays with Pol II; at termination, CTD is dephosphorylated and the machinery is recycled","正確。磷酸化 CTD 在延長期還能招募延長因子抑制停頓並協調 RNA 加工。"],
["TBP travels along the entire gene attached to the CTD","TBP 留在啟動子處，不隨 Pol II 前進。"]]},
{c:"26.2",s:"p.44 · Actinomycin D and Acridine",q:"How do Actinomycin D and Acridine inhibit transcription, and which organisms are affected?",a:0,o:[
["Their planar rings intercalate between successive G≡C base pairs in dsDNA, blocking polymerase movement in BOTH bacteria and eukaryotes","正確。因作用於雙股 DNA 模板本身，原核與真核皆受抑；實驗上可用來測試過程是否仰賴 RNA 合成。"],
["They bind only bacterial β subunit and inhibit only prokaryotic transcription","那是 Rifampin 的作用方式。"],
["They specifically inhibit eukaryotic Pol II without binding DNA","那是 α-amanitin 的作用方式。"],
["They act as nucleotide chain terminators lacking a 3'-OH group","那是 AZT 等反轉錄酶抑制劑的機轉。"]]},
{c:"26.2",s:"p.45 · Rifampin clinical target (國考 醫師 99-1, 104-2)",q:"Rifampin (rifampicin) is a cornerstone antibiotic for tuberculosis (TB). Which enzyme does it inhibit?",a:1,o:[
["Bacterial DNA polymerase III","Rifampin 抑制的是轉錄，不是 DNA 複製。"],
["Bacterial RNA polymerase","正確。Rifampin 專一抑制細菌 RNA 聚合酶，不抑制真核核內 RNA 聚合酶。"],
["Mitochondrial RNA polymerase selectively","其抗結核機轉為抑制細菌 RNA 聚合酶。"],
["Reverse transcriptase","抑制 RT 的是 AZT 等抗 HIV 藥物。"]]},
{c:"26.2",s:"p.45 · Rifampin mechanism and resistance",q:"At which exact step does Rifampin arrest bacterial transcription, and where do resistance mutations occur?",a:3,o:[
["It blocks ρ-dependent termination; mutations occur in the ρ gene","Rifampin 卡在起始進入延長的關卡，不在終止。"],
["It prevents σ factor from binding −35; mutations occur in σ⁷⁰","結合啟動子仍可發生，但 RNA 延伸過不了 2–3 nt。"],
["It blocks α-subunit binding to UP elements; mutations occur in α","抗藥突變位於 β 次單元。"],
["It prevents RNA extension beyond 2–3 nucleotides (blocking promoter clearance); resistance mutations occur at Asp516, His526, or Ser531 of the β subunit","正確。這些位點正是 Rifampin 結合於細菌 β 次單元活性位附近的關鍵胺基酸。"]]},
{c:"26.2",s:"p.45–46 · Inhibiting mammalian mRNA synthesis (國考 醫師 100-1)",q:"Which compound most effectively inhibits mRNA synthesis in mice?",a:1,o:[
["Erythromycin","Erythromycin 是結合細菌核糖體的轉譯抑制劑。"],
["α-Amanitin","正確。α-Amanitin 專一且強烈抑制真核 RNA polymerase II，直接阻斷哺乳類 mRNA 合成。"],
["Tetracycline","Tetracycline 抑制細菌轉譯（阻擋 tRNA 進 A site）。"],
["Rifampicin","Rifampicin 只抑制細菌 RNA 聚合酶。"]]},
{c:"26.2",s:"p.46 · Differential sensitivity to α-amanitin (國考 醫師 108-2)",q:"Which eukaryotic RNA polymerase is MOST sensitive to α-amanitin from the death-cap mushroom (Amanita phalloides)?",a:1,o:[
["RNA polymerase I","Pol I 對 α-amanitin 不敏感（Insensitive）。"],
["RNA polymerase II","正確。敏感度順序：Pol II（極度敏感）≫ Pol III（高濃度受抑）> Pol I（不敏感）。"],
["RNA polymerase III","Pol III 僅在高濃度下受抑制。"],
["Reverse transcriptase","α-Amanitin 標靶為真核核內 RNA 聚合酶 II。"]]},
{c:"26.2",s:"p.46 · α-Amanitin clinical toxicology",q:"What is the hallmark clinical course and management of α-amanitin (destroying angel / death cap) poisoning?",a:2,o:[
["Mild transient nausea resolving spontaneously; treated with high-dose vitamin K","毒性極強，致死量小如一粒米。"],
["Acute hemolytic anemia; treated with Rifampin","骨髓抑制貧血是 AZT 副作用。"],
["Massive liver damage within 48 hours; supportive care and liver transplantation are the only definitive therapy","正確。α-Amanitin 對人類劇毒，48 小時內造成猛爆性肝衰竭。"],
["Selective peripheral neuropathy; reversed by folic acid","主要靶器官是肝臟，致猛爆性肝壞死。"]]},
{c:"26.2",s:"p.41 · Kinases acting on Pol II CTD",q:"Besides TFIIH, which kinase phosphorylates Ser residues in the Pol II CTD repeat to drive productive elongation and RNA processing?",a:0,o:[
["CDK9 (part of the pTEFb complex)","正確。TFIIH 與 CDK9（pTEFb）共同磷酸化 CTD 的 Ser，並動態改變磷酸化狀態以招募加工元件。"],
["DDK (Dbf4-dependent kinase)","DDK 負責在 S 期活化真核 DNA 複製的 Mcm2-7 helicase（Ch25）。"],
["Protein kinase A (PKA)","PKA 屬於 cAMP 訊號傳遞路徑（Ch12）。"],
["Dam methylase","Dam 是細菌 DNA 腺嘌呤甲基化酶（Ch25）。"]]},

// ==================== 26.3 真核 mRNA 加工 (22 題) ====================
{c:"26.3",s:"下 p.2–4, 25 · Coordination of mRNA processing (國考 醫師 100-2)",q:"Which statement about posttranscriptional processing of eukaryotic mRNA is FALSE?",a:3,o:[
["5'-capping protects mRNA from 5'-exonuclease degradation","正確敘述：5' cap 保護 5' 端免受外切酶分解。"],
["3' poly(A) addition affects mRNA stability and translation","正確敘述：poly(A) tail 結合特定蛋白以維持穩定性並協調轉譯。"],
["Intron splicing of nuclear pre-mRNA involves snRNAs","正確敘述：spliceosome 由 U1/U2/U4/U5/U6 snRNPs 構成。"],
["Splicing can only begin after 3' poly(A) tail addition is completely finished","正確（此項錯誤）。5' capping、splicing 與 3' polyadenylation 是由磷酸化 Pol II CTD 協調的共轉錄連動過程，不必等 poly(A) 完成才剪接！"]]},
{c:"26.3",s:"下 p.5–6 · Free 3'-OH at BOTH ends of eukaryotic mRNA (國考 醫師 104-1)",q:"Which RNA molecule is most likely to have a free 3'-OH group on its ribose at BOTH the 5' end and the 3' end?",a:0,o:[
["Eukaryotic mRNA","正確。因為 5' Cap 是將 7-methylguanosine 以 5',5'-triphosphate 鍵結「反接」到 5' 端，使 5' 端也露出一個自由 3'-OH！"],
["Prokaryotic mRNA","原核 mRNA 沒有 5' 7-mG cap，5' 端為三磷酸。"],
["Eukaryotic rRNA","rRNA 不具 5' 7-mG cap。"],
["Prokaryotic rRNA","原核 rRNA 不具 5' cap。"]]},
{c:"26.3",s:"下 p.5–6 · 5' Cap structure and timing",q:"When is the eukaryotic mRNA 5' cap added, and what unusual covalent linkage connects 7-methylguanosine to the transcript?",a:2,o:[
["After export to the cytoplasm, via a standard 3',5'-phosphodiester bond","加帽在核內轉錄極早期就發生，且非標準 3',5' 鍵。"],
["After polyadenylation, via a 2',5'-phosphodiester bond","2',5' 鍵出現於 lariat 套繩分支點，不是 5' cap。"],
["Very early in transcription (after the first 20–30 nt), via an unusual 5',5'-triphosphate linkage","正確。加帽酵素直接掛在 Pol II CTD 上，剛抄出 20–30 nt 就立刻加帽。"],
["Before transcription starts, acting as a primer for Pol II","Pol II 不需要引子；cap 是在轉錄開始後才加上。"]]},
{c:"26.3",s:"下 p.6 · Four enzymes of 5' capping",q:"Place the four enzymatic reactions that build the eukaryotic mRNA 5' cap in the correct order.",a:1,o:[
["Guanylyl transferase → Phosphohydrolase → 2'-O-MTase → Guanine-7-MTase","必須先由 phosphohydrolase 切掉 1 個 Pi，guanylyl transferase 才能接上 GTP。"],
["Phosphohydrolase (removes 1 Pi) → Guanylyl transferase (adds GTP to β-P) → Guanine-7 methyltransferase → 2'-O-methyltransferase","正確。四種酵素均由 Pol II CTD 招募固定，最後將第 1、2 核苷酸 2'-OH 甲基化。"],
["Guanine-7 methyltransferase → Phosphohydrolase → Guanylyl transferase → PAP","PAP 是 3' 端加 poly(A) 的酵素。"],
["RNase P → Guanylyl transferase → Ligase → 2'-O-MTase","RNase P 負責修剪 tRNA/rRNA 的 5' 端。"]]},
{c:"26.3",s:"下 p.7 · Functions of 5' Cap",q:"Which list accurately summarizes the major functions of the eukaryotic mRNA 5' cap?",a:0,o:[
["Protection from 5'-exonuclease, recognition by cap-binding complexes, enhanced ribosome binding/translation, and nuclear export","正確。這是 5' Cap 的四大核心生理功能。"],
["Preventing 3'-exonuclease attack and recruiting poly(A) polymerase","保護 3' 端主要是 poly(A) tail 的功能。"],
["Marking introns for excision by Group I self-splicing","5' cap 不標記 Group I intron。"],
["Promoting rapid bacterial mRNA decay","原核促降解訊號是 3' poly(A)，與真核 5' cap 無關。"]]},
{c:"26.3",s:"下 p.9 · Expressing eukaryotic genes in E. coli (國考 醫師 95-2)",q:"A genomic DNA fragment encoding a eukaryotic protein is inserted into E. coli, yet the functional protein cannot be expressed. What is the most likely reason?",a:2,o:[
["Prokaryotes and eukaryotes use completely different genetic codes","遺傳密碼在原核與真核之間幾乎完全通用。"],
["Prokaryotic ribosomes can only translate polycistronic mRNA","原核核糖體當然可以轉譯單順反子 mRNA（如 cDNA）。"],
["E. coli lacks the splicing machinery to remove eukaryotic introns","正確。真核基因含大量 introns，細菌無法剪除，故表現真核蛋白常須改用 cDNA。"],
["E. coli RNA polymerase cannot transcribe eukaryotic DNA into RNA","只要接上原核啟動子，細菌 RNA pol 可轉錄真核 DNA。"]]},
{c:"26.3",s:"下 p.9, 24 · Intron/exon statistics and Histones (國考 牙醫師 110-1)",q:"Which region is absent from mature eukaryotic mRNA, and which vertebrate protein-coding genes are classic exceptions that lack introns?",a:1,o:[
["5'-UTR is absent; globin genes lack introns","成熟 mRNA 仍保留 5'-UTR 與 3'-UTR；globin 基因含 introns。"],
["Introns are absent from mature mRNA; histone genes are among the few vertebrate genes without introns","正確。人類平均每個基因約 8 個 introns（均長 ~1,800 bp），而 histone 既無 intron 也無 3' poly(A)。"],
["3'-UTR is absent; actin genes lack introns","成熟 mRNA 含 3'-UTR（上有 AAUAAA 訊號）。"],
["Exons are removed during splicing; collagen genes lack introns","剪除的是 introns，保留接合的是 exons。"]]},
{c:"26.3",s:"下 p.10–12 · Group I intron cofactor (國考 醫師 107-2)",q:"Which molecule is required as a cofactor to initiate self-splicing of a Group I intron?",a:0,o:[
["A free guanine nucleoside or guanine nucleotide (guanosine/GMP/GDP/GTP)","正確。外來鳥嘌呤核苷/核苷酸的 3'-OH 作為親核基攻擊 5' 剪接位（不需蛋白、不形成套繩）。"],
["DNA ligase","Group I 自我剪接完全不需蛋白連接酶。"],
["snRNPs (U1–U6) and ligase","snRNP 屬於 Spliceosomal intron。"],
["ATP and NAD⁺","Group I 兩步轉酯化能量守恆，不消耗 ATP 或 NAD⁺。"]]},
{c:"26.3",s:"下 p.12–13 · Group I vs Group II self-splicing chemistry",q:"How does the first nucleophilic attack differ between Group I and Group II self-splicing introns?",a:3,o:[
["Group I uses an internal A 2'-OH to form a lariat; Group II uses an external guanosine 3'-OH","兩者完全顛倒！"],
["Both Group I and Group II require a spliceosome and form a lariat","兩者都是「自剪接」不需 spliceosome，且 Group I 不形成套繩。"],
["Group I uses a protein endonuclease; Group II uses RNase P","兩者皆為 RNA 自身催化的 ribozyme。"],
["Group I uses the 3'-OH of an external guanine cofactor (no lariat); Group II uses the 2'-OH of an internal adenosine residue to form a lariat","正確。兩者的第二步皆是由 5' exon 釋出的 3'-OH 攻擊 3' 剪接位完成接合。"]]},
{c:"26.3",s:"下 p.14–15 · Discovery of ribozymes",q:"Who discovered in 1982 that a Group I rRNA intron from Tetrahymena could splice itself in vitro without any protein enzymes?",a:2,o:[
["Phillip Sharp and Richard Roberts","Sharp 與 Roberts 於 1977 年發現真核基因含 introns。"],
["Howard Temin and David Baltimore","Temin 與 Baltimore 發現反轉錄酶。"],
["Thomas Cech and colleagues","正確。Cech 發現四膜蟲 26S rRNA Group I intron 可自剪接，定義了 ribozyme 並支撐 RNA 世界假說。"],
["Elizabeth Blackburn and Carol Greider","Blackburn 與 Greider 發現並闡明端粒酶。"]]},
{c:"26.3",s:"下 p.16 · Spliceosomal introns (國考 醫師 96-2)",q:"How are introns removed from nuclear pre-mRNA transcripts in eukaryotes, and what are the consensus intron boundary dinucleotides?",a:1,o:[
["Self-splicing without protein factors; 5'-AU and AC-3'","核內主類 pre-mRNA 並非自剪接，且 AU–AC 是佔 1% 的 minor intron。"],
["By the spliceosome (an RNP complex); 5'-GU and AG-3'","正確。Spliceosomal intron 是最大一類，辨識 Exon/GU—intron—AG/Exon，以類似 Group II 的套繩機制剪接。"],
["By RNA polymerase II directly; 5'-TATA and CAAT-3'","Pol II 透過 CTD 招募剪接體，但剪接反應由 spliceosome 執行。"],
["By splicing endonuclease and ligase; 5'-CCA and UAA-3'","蛋白酵素剪接用於部分 tRNA 與 XBP-1。"]]},
{c:"26.3",s:"下 p.16–19 · snRNP roles in the Major Spliceosome",q:"Which pairing of spliceosomal snRNP and function is CORRECT?",a:0,o:[
["U1 binds 5' splice site (later replaced by U5); U2 identifies the branch-point A; U4 masks U6; U5 aligns splice sites; U6 provides catalytic activity after ATP-dependent unwinding from U4","正確。加上 NTC（NineTeen Complex）共同構成活性剪接體。"],
["U1 identifies the branch-point A; U2 binds the 5' GU site; U4 catalyzes transesterification","U1 與 U2 對調，且催化核心是 U6，U4 負責鎖住 U6 防誤切。"],
["U6 masks U4 to prevent catalysis; U5 binds the 5' cap; U2 adds the poly(A) tail","皆錯：是 U4 鎖住 U6，且 U5 對齊剪接位。"],
["All five snRNPs act solely as structural scaffolds with catalysis performed exclusively by protein subunits","剪接體的活性催化中心位於 RNA（U6），展現與 Group II intron 的演化同源性。"]]},
{c:"26.3",s:"下 p.21 · Minor Spliceosome",q:"Roughly 1% of human introns are processed by the minor spliceosome. Which terminal sequences and snRNPs characterize it?",a:3,o:[
["5'-GU / AG-3', using U1, U2, U4, U5, and U6","這是佔 99% 的 Major spliceosome。"],
["5'-GC / UG-3', using only U5 and NTC","不符合 Minor spliceosome 組成。"],
["5'-AAU / AAA-3', using Box C/D and Box H/ACA snoRNPs","AAUAAA 是加尾訊號，snoRNP 修飾 rRNA。"],
["5'-AU / AC-3', replacing U1, U2, U4, and U6 with U11, U12, U4atac, and U6atac (while keeping U5)","正確。Minor spliceosome 處理約 1% 的稀有 AU–AC 內含子。"]]},
{c:"26.3",s:"下 p.10–11 · Protein-catalyzed introns",q:"Which transcripts contain the fourth class of introns that rely strictly on protein enzymes (splicing endonuclease and ligase) for removal?",a:2,o:[
["All nuclear pre-mRNAs","核內 pre-mRNA 主要走 spliceosome。"],
["Tetrahymena 26S rRNA","四膜蟲 26S rRNA 是 Group I 自剪接核酶。"],
["Some tRNAs and a few mRNAs such as XBP-1","正確。第四類內含子仰賴剪接內切酶與連接酶兩個蛋白酵素。"],
["Mitochondrial mRNAs exclusively","粒線體與葉綠體 mRNA 常見 Group I 與 Group II 自剪接內含子。"]]},
{c:"26.3",s:"下 p.24 · Polyadenylation signal (國考 醫師 98-1, 99-2)",q:"A mutation in the 3'-UTR changes 5'-AAUAAA-3' (DNA: AATAAA) to AAGAAA. Which RNA processing step is impaired?",a:1,o:[
["5' capping","5' capping 發生於 5' 端前 20–30 nt。"],
["3' cleavage and polyadenylation","正確。上游 10–30 nt 的 5'-AAUAAA-3' 與下游 20–40 nt 的 G/U-rich 區共同決定內切與 poly(A) 加尾。"],
["Spliceosome assembly at the 5' GU site","Splicing 辨識的是 GU–AG 與分支點 A。"],
["Nuclear export of tRNA","tRNA 不依賴 AAUAAA 訊號。"]]},
{c:"26.3",s:"下 p.24 · Template-independent PAP (國考 醫師 98-2)",q:"Which statement about eukaryotic RNA is FALSE?",a:2,o:[
["The 5' cap protects mRNA from 5' degradation and improves stability","正確敘述。"],
["rRNA and tRNA do not receive a 5' 7-methylguanosine cap","正確敘述：5' cap 專屬於 Pol II 轉錄的 mRNA。"],
["The 3' poly(A) tail of mRNA is transcribed directly from a poly(T) stretch in the DNA template","正確（此項錯誤）。Polyadenylate polymerase（PAP）完全不需模板，是以切開後的 mRNA 3'-OH 當引子直接接上 80–250 個 A！"],
["Histone mRNAs lack a 3' poly(A) tail","正確敘述：histone 是少數沒有 poly(A) 與 intron 的真核 mRNA。"]]},
{c:"26.3",s:"下 p.23–24 · Eukaryotic 3' end stabilization (國考 醫師 107-2)",q:"Which statement about eukaryotic gene expression is FALSE?",a:1,o:[
["mRNA synthesis is carried out primarily by RNA polymerase II","正確敘述。"],
["The 3' end of eukaryotic mRNA is phosphorylated to stabilize its structure","正確（此項錯誤）。真核 mRNA 3' 端是加上 poly(A) tail 來增加穩定性與協助轉譯，不是磷酸化！"],
["Methylation of CpG islands in DNA can silence gene expression","正確敘述（表觀遺傳調控）。"],
["Acetylation of histones influences gene expression","正確敘述（組蛋白乙醯化放鬆染色質促進轉錄）。"]]},
{c:"26.3",s:"下 p.23 · Eukaryotic vs Bacterial poly(A) tails",q:"How does the biological role of a 3' poly(A) tail differ between eukaryotic and bacterial mRNAs?",a:0,o:[
["In eukaryotes it stabilizes mRNA and coordinates translation (shortening in cytoplasm); in bacteria it promotes mRNA decay","正確。同樣都是 poly(A)，在真核是保命符、在細菌反而是催命符！"],
["In both eukaryotes and bacteria it strongly stabilizes mRNA","細菌加上 poly(A) 會促進降解。"],
["In eukaryotes it triggers immediate exosome degradation; in bacteria it aids ribosome binding","完全顛倒了。"],
["Bacteria never add adenine nucleotides to the 3' end of mRNAs","細菌也會加 poly(A)，目的是促進降解。"]]},
{c:"26.3",s:"下 p.26–27 · Alternative processing of Calcitonin gene",q:"In rats, how does a single calcitonin gene yield Calcitonin in the thyroid versus CGRP in the brain?",a:3,o:[
["By using two different RNA polymerases (Pol II in thyroid, Pol III in brain)","兩組織皆由 Pol II 轉錄同一基因。"],
["By reverse-transcribing the mRNA in brain cells","與反轉錄無關。"],
["By editing all C residues to U in the thyroid","這是差異剪接與 poly(A) 選位，不是 C→U 編輯。"],
["By tissue-specific alternative splicing and poly(A) site choice: Exons 1–2–3–4-poly(A) in thyroid vs Exons 1–2–3–5–6-poly(A) in brain","正確。同時展示選擇性剪接與多重 poly(A) 位點選擇。"]]},
{c:"26.3",s:"下 p.28–30 · Molecular pathology of SMA",q:"Why do patients with Spinal Muscular Atrophy (SMA) lack sufficient functional SMN protein even though they still carry the backup SMN2 gene?",a:1,o:[
["SMN2 lacks a promoter and is never transcribed","SMN2 會正常轉錄，問題出在剪接。"],
["SMN1 is mutated, while ~90% of SMN2 transcripts undergo Exon 7 skipping (recruiting hnRNP) to yield unstable SMNΔ7 protein","正確。SMN2 的單鹼基差異導致 hnRNP 結合、跳過 Exon 7，只能產生 ~10% 正常蛋白。"],
["SMN2 transcripts lack a 5' cap and are degraded in the nucleus","問題在於 Exon 7 skipping，不是缺少 5' cap。"],
["SMN2 is transcribed by RNA Pol I into rRNA","SMN2 是由 Pol II 轉錄的編碼基因。"]]},
{c:"26.3",s:"下 p.29–30 · SMA therapies comparison",q:"How does Spinraza (nusinersen) restore SMN protein production in SMA patients, and how do Zolgensma and Evrysdi differ?",a:0,o:[
["Spinraza is an intrathecal antisense oligonucleotide (ASO) that blocks hnRNP to promote SMN2 Exon 7 inclusion; Zolgensma is IV AAV9 SMN1 gene therapy; Evrysdi is an oral small-molecule splicing modifier","正確。三種核准藥物分別對應「基因取代」與「反義寡核苷酸/小分子剪接調控」。"],
["All three drugs are oral small molecules that inhibit SMN1 degradation","Zolgensma 是單劑靜脈 AAV9 基因療法，Spinraza 是鞘內注射 ASO。"],
["Spinraza deletes SMN2; Zolgensma blocks hnRNP; Evrysdi is an IV antibody","機制全部張冠李戴。"],
["Spinraza is an AAV9 vector; Zolgensma is an oral splicing modifier","兩者剛好對調了。"]]},
{c:"26.3",s:"下 p.23–24 · Poly(A) tail length dynamics",q:"Roughly how many adenines does PAP initially add in the nucleus, and what length is typically found on translating cytoplasmic mRNAs in animals?",a:2,o:[
["Initially 10–20 A in nucleus, elongated to 500 A in cytoplasm","是在核內先加長、出核到胞質後縮短。"],
["Initially 80–250 A in nucleus, completely removed before translation","胞質中仍保留一段 poly(A) 以結合蛋白協調轉譯。"],
["Initially 80–250 A in the nucleus, later shortened in the cytoplasm to ~50–100 A in animals (~30 A in yeast)","正確。核內加長、胞質縮短是真核 mRNA 壽命與調控的重要特徵。"],
["Exactly 52 A matching the human CTD repeats","52 是人類 CTD 七肽重複數，與 poly(A) 長度無關。"]]},

// ==================== 26.4 其他 RNA 加工與降解 (15 題) ====================
{c:"26.4",s:"下 p.31 · Most heavily modified RNA (國考 醫師 101-1)",q:"Which class of cellular RNA contains the greatest variety of modified nucleotides?",a:0,o:[
["tRNA (81 types of modifications)","正確。tRNA 具多達 81 種修飾核苷酸（如 i⁶A、T、Ψ、D），遠多於 rRNA 的 30 種。"],
["rRNA (30 types of modifications)","rRNA 雖有 30 種修飾，仍遠少於 tRNA。"],
["mRNA","mRNA 修飾種類遠少於 tRNA。"],
["hnRNA","hnRNA 為未成熟 mRNA 前驅物，修飾種類少於 tRNA。"]]},
{c:"26.4",s:"下 p.35 · mRNA vaccine nucleoside modification",q:"Why was replacing standard uridine with pseudouridine (Ψ) a Nobel-winning breakthrough for mRNA vaccines?",a:2,o:[
["Pseudouridine enables the mRNA to integrate permanently into human chromosomes","mRNA 疫苗不會嵌入染色體。"],
["Pseudouridine allows mRNA to replicate autonomously like a retrovirus","mRNA 疫苗不會自我複製。"],
["Pseudouridine prevents the exogenous mRNA from triggering damaging innate inflammatory responses while boosting immune protein production","正確。未修飾的尿苷會觸發發炎反應；換成假尿苷後不發炎且產出更多抗原蛋白。"],
["Pseudouridine eliminates the need for ribosomes during translation","仍需細胞核糖體轉譯出棘蛋白等抗原。"]]},
{c:"26.4",s:"下 p.32 · E. coli 30S Pre-rRNA processing",q:"What is encoded within the ~6,500 nt E. coli 30S pre-rRNA transcript, and which three enzymes cleave it?",a:1,o:[
["18S, 5.8S, and 28S rRNA; cleaved by Drosha, Dicer, and RISC","那是真核 rRNA 產物與 miRNA 酵素。"],
["16S rRNA, tRNA (4S), 23S rRNA, and 5S rRNA; cleaved by RNase III, RNase P (ribozyme), and RNase E","正確。加工前還伴隨甲基化（SAM）、假尿苷（ΨU）與二氫尿苷（diHU）三類修飾。"],
["Only 16S rRNA; cleaved exclusively by PNPase","單一 30S 前驅物同時包辦 16S、tRNA、23S、5S。"],
["mRNA and 5S rRNA; cleaved by spliceosomal snRNPs","細菌沒有 spliceosome。"]]},
{c:"26.4",s:"下 p.33 · Eukaryotic snoRNP modifications",q:"In eukaryotic rRNA processing, how do Box H/ACA snoRNPs and Box C/D snoRNPs differ in the modifications they guide?",a:3,o:[
["Box H/ACA adds 3'-CCA; Box C/D adds 5' 7-mG cap","兩者皆用於真核 rRNA 核苷修飾，不是加 CCA 或 5' cap。"],
["Box H/ACA catalyzes 2'-O-methylation; Box C/D catalyzes pseudouridine (Ψ) formation","兩者剛好對調了！"],
["Box H/ACA removes introns; Box C/D degrades mRNA","皆非 snoRNP 功能。"],
["Box H/ACA guides pseudouridine (Ψ) formation; Box C/D guides 2'-OH methylation using adoMet","正確。60–300 nt 的 snoRNA 內含 10–21 nt 完全互補導引序列，精準定位修飾點。"]]},
{c:"26.4",s:"下 p.34 · Common 3' end of all tRNAs (國考 醫師 109-1)",q:"Most eukaryotic cells contain 40–50 distinct tRNA species. Which terminal sequence is shared by all mature tRNAs?",a:0,o:[
["3'-CCA-3'-OH at the 3' end","正確。由 tRNA nucleotidyltransferase 接上，為胺基酸共價鍵結的位點。"],
["3'-AAC-3'-OH at the 3' end","序列順序顛倒，正確是 5'→3' 的 CCA。"],
["5'-CCAp-5' at the 5' end","CCA 位於 3' 端，不在 5' 端。"],
["5'-AACp-5' at the 5' end","位置與序列皆錯。"]]},
{c:"26.4",s:"下 p.34 · tRNA processing enzymes",q:"Which enzymes trim the 5' and 3' ends of pre-tRNA, and how does tRNA nucleotidyltransferase know to add CCA?",a:2,o:[
["RNase D trims 5' and RNase P trims 3'; nucleotidyltransferase copies a DNA template","RNase P 切 5'、RNase D 切 3'，且不靠 DNA 模板。"],
["Drosha trims 5' and Dicer trims 3'; nucleotidyltransferase copies an snoRNA template","Drosha 與 Dicer 是 miRNA 加工酶。"],
["RNase P (ribozyme) trims 5' and RNase D trims 3'; tRNA nucleotidyltransferase uses its own binding site as the template without a nucleic acid template","正確。另外少數真核 tRNA 含 intron，由蛋白剪接酶切除。"],
["Exosome trims both ends; PAP adds CCA","Exosome 降解 RNA；PAP 加 poly(A)。"]]},
{c:"26.4",s:"下 p.36 · Nuclear vs cytoplasmic miRNA processing",q:"Place the key steps of human microRNA (miRNA) maturation in the correct order.",a:1,o:[
["pri-miRNA → Dicer (nucleus) → Exportin-5 → Drosha (cytoplasm) → RISC","Drosha 在細胞核、Dicer 在細胞質，兩者對調了！"],
["pri-miRNA → Drosha (nucleus, 70–80 nt pre-miRNA) → Exportin-5 + Ran-GTPase → Dicer (cytoplasm, ~22 nt) → RISC","正確。人類約 1,500 個基因編碼 miRNA，調控多數蛋白編碼基因。"],
["pre-miRNA → Exportin-5 → Drosha → Dicer → Spliceosome","pri-miRNA 先在核內被 Drosha 切成 pre-miRNA 才出核。"],
["pri-miRNA → RNase P → Exosome → Dicer → RISC","RNase P 修剪 tRNA/rRNA，Exosome 負責降解。"]]},
{c:"26.4",s:"下 p.36 · RISC target outcomes",q:"Once a mature ~22 nt miRNA is loaded into RISC and binds its target mRNA, what determines whether the mRNA is cleaved or translationally repressed?",a:3,o:[
["Whether the mRNA has a 5' cap or not","取決於 miRNA 與目標 mRNA 的互補程度。"],
["Whether the gene was transcribed by Pol I or Pol II","mRNA 皆由 Pol II 轉錄。"],
["Whether Exportin-5 remains bound to RISC","Exportin-5 只負責出核運輸。"],
["Near-perfect complementarity leads to mRNA cleavage; partial complementarity blocks translation","正確。兩種結果都達到微調基因表現的目的。"]]},
{c:"26.4",s:"下 p.37 · mRNA half-life comparison",q:"How does the average half-life of eukaryotic mRNAs compare with that of prokaryotic mRNAs?",a:0,o:[
["About 3 hours in eukaryotes versus about 1.5 minutes in prokaryotes","正確。原核 mRNA 壽命極短，使細菌能迅速回應環境變化。"],
["About 1.5 minutes in eukaryotes versus 3 hours in prokaryotes","兩者對調了。"],
["About 30 minutes in both eukaryotes and prokaryotes","兩者差距超過百倍。"],
["Eukaryotic mRNAs are never degraded once capped","所有細胞 mRNA 皆有受控的半衰期，最終由 Exosome 等降解。"]]},
{c:"26.4",s:"下 p.37 · Bacterial mRNA degradation enzymes",q:"In bacteria, which enzymes initiate internal cleavage of mRNA, and which exoribonucleases degrade it from the 3'→5' versus 5'→3' direction?",a:2,o:[
["Exosome initiates cleavage; Drosha degrades 3'→5'","Exosome 與 Drosha 屬於真核系統。"],
["RNase P initiates cleavage; DNA Pol I degrades both directions","RNase P 修剪 tRNA/rRNA，Pol I 是 DNA 聚合酶。"],
["RNase E or RNase Y initiates cleavage; 3'→5' degradation by RNase E (E. coli) or 5'→3' degradation by RNase J (B. subtilis)","正確。細菌 mRNA 靠 5' cap 與 3' hairpin 保護，切開後迅速被外切酶分解。"],
["UvrABC initiates cleavage; MutH degrades 5'→3'","UvrABC 與 MutH 屬於 DNA 修復（Ch25）。"]]},
{c:"26.4",s:"下 p.38 · PNPase mechanism",q:"Polynucleotide phosphorylase (PNPase) degrades mRNAs in bacteria, chloroplasts, and mitochondria. What nucleophile does it use, and what surprising reverse activity does it have?",a:1,o:[
["Water (irreversible hydrolysis); it cannot add nucleotides","PNPase 不用「水」，是用「無機磷酸」做可逆磷酸解！"],
["Orthophosphate (Pi) for reversible phosphorolysis (3'→5'); in reverse it can add nucleotides to bacterial mRNA 3' ends","正確。暫時加長 3' 端能延緩過快降解，對 3' 髮夾結構則可反覆加長/縮短直至徹底拆解。"],
["ATP for 5'→3' cleavage; it adds 5' 7-mG caps","PNPase 是 3'→5' 磷酸解酶，與 5' cap 無關。"],
["Guanosine 3'-OH; it self-splices Group I introns","那是 Group I ribozyme 的機制。"]]},
{c:"26.4",s:"下 p.39 · Eukaryotic Exosome",q:"What is the structure and function of the eukaryotic exosome in RNA metabolism?",a:3,o:[
["An extracellular vesicle that synthesizes tRNA","注意別與細胞外囊泡混淆！這裡講的是細胞內降解 RNA 的 exosome 複合體。"],
["A single-subunit 5'→3' endonuclease that only degrades rRNA","它是由約 10 個蛋白組成的複合體，且主要連結 3'→5' 外切酶並降解幾乎所有類型 RNA。"],
["A ribozyme complex that adds poly(A) tails in the nucleus","加尾由 PAP 執行。"],
["A barrel-like complex of ~10 proteins with associated ATPase/RNA helicase that unwinds secondary structures and threads RNA into 3'→5' exonucleases and endonucleases","正確。負責降解真核細胞內幾乎所有類型的 RNA。"]]},
{c:"26.4",s:"下 p.32 · Modifications in E. coli 30S Pre-rRNA",q:"Which three types of nucleoside modifications occur on E. coli 30S pre-rRNA during maturation?",a:0,o:[
["Methylation (using S-adenosylmethionine), pseudouridine (ΨU), and dihydrouridine (diHU)","正確。三種修飾配合 RNase III、P、E 切割產生成熟 16S、23S、5S rRNA 與 tRNA。"],
["5' 7-mG capping, polyadenylation, and splicing","這是真核 mRNA 的加工。"],
["Phosphorylation, ubiquitination, and acetylation","這是蛋白質轉譯後修飾。"],
["Deamination to hypoxanthine, 8-oxoG formation, and thymine dimerization","這些是 DNA 損傷（Ch25）。"]]},
{c:"26.4",s:"下 p.33 · snoRNA guide pairing",q:"How do eukaryotic snoRNPs achieve site-specific modification of rRNA nucleotides?",a:2,o:[
["By recognizing the TATA box on DNA","snoRNP 作用於轉錄出的 rRNA 上，不是 DNA。"],
["By using a protein zinc-finger motif to read rRNA directly","精準定位靠的是 snoRNA 的互補配對序列。"],
["Each 60–300 nt snoRNA contains a 10–21 nt sequence perfectly complementary to the region surrounding the target modification site","正確。加上 4–5 個蛋白（含催化酶）即構成 Box H/ACA 或 Box C/D snoRNP。"],
["By randomly modifying every uridine and ribose in the nucleolus","修飾位置高度專一，不是隨機修飾。"]]},
{c:"26.4",s:"下 p.38 · PNPase dealing with 3' hairpins",q:"How does PNPase handle bacterial mRNAs that possess a stable 3' hairpin left by ρ-independent transcription termination?",a:1,o:[
["It stops permanently and cannot degrade the mRNA","PNPase 有辦法克服髮夾結構。"],
["Because phosphorolysis is reversible, PNPase can repeatedly lengthen and shorten the 3' end until the hairpin is overcome and the mRNA is fully degraded","正確。可逆加長/縮短的循環協助打開複雜的 3' 二級結構。"],
["It recruits the eukaryotic spliceosome to cut out the hairpin","細菌沒有剪接體。"],
["It converts the hairpin into a 5' cap","與 5' cap 無關。"]]},

// ==================== 26.5 反轉錄、端粒酶與 RNA 世界 (19 題) ====================
{c:"26.5",s:"下 p.42, 47 · When reverse transcriptase acts (國考 醫師 102-2)",q:"Under which situation is reverse transcriptase activity involved in cells?",a:2,o:[
["Lagging-strand synthesis during normal E. coli chromosomal replication","細菌染色體複製由 DNA Pol III 執行，不靠反轉錄酶。"],
["Leading-strand synthesis of bacterial DNA","同上，由 DNA Pol III 執行。"],
["Replication of certain RNA viruses (retroviruses)","正確。反轉錄病毒進入宿主細胞後靠 RT 將病毒 RNA 轉為 dsDNA 並嵌入宿主基因體。"],
["Replication of SV40 DNA virus","SV40 是雙股 DNA 病毒，不需反轉錄酶。"]]},
{c:"26.5",s:"下 p.42 · Three reactions of Reverse Transcriptase",q:"Which three enzymatic reactions are performed by retroviral reverse transcriptase (discovered by Howard Temin and David Baltimore)?",a:0,o:[
["RNA-dependent DNA synthesis, RNA template degradation, and DNA-dependent DNA synthesis","正確。三合一活性把單股病毒 RNA 轉成雙股 DNA，合成方向 5'→3'。"],
["DNA-dependent RNA synthesis, 5' capping, and 3' polyadenylation","這是真核 RNA Pol II 與加帽/加尾酶的工作。"],
["RNA-dependent RNA synthesis, 3'→5' proofreading, and ligation","RT 沒有 3'→5' 校對，也不負責 RNA→RNA。"],
["Exon splicing, DNA integration, and polyprotein cleavage","整合靠 integrase，多蛋白切割靠 protease，皆屬 pol 基因另兩個產物。"]]},
{c:"26.5",s:"下 p.42 · Primer and error rate of Reverse Transcriptase",q:"What primer does retroviral reverse transcriptase use, and why do retroviruses mutate so rapidly?",a:3,o:[
["No primer is required; high error rate is due to UV exposure","RT 合成 DNA 必須要有引子！"],
["A host mRNA cap serves as primer; RT uses 5'→3' proofreading","引子是前宿主細胞的 tRNA，且 RT 無校對功能。"],
["A DNA primer synthesized by host Pol α; RT has an error rate of 1 in 10⁹","錯誤率遠高於 1/10⁹。"],
["A host cellular tRNA carried from the previous infection serves as primer; RT lacks 3'→5' proofreading, causing an error rate of ~1 in 20,000","正確。高錯誤率驅動病毒快速演化並產生新病毒株。"]]},
{c:"26.5",s:"下 p.44 · Retroviral LTRs (國考 醫師 110-1)",q:"Which element of a retroviral genome appears repeated at BOTH ends of the viral DNA integrated into the host chromosome?",a:0,o:[
["Long terminal repeats (LTRs)","正確。兩端 LTR 不僅協助病毒 DNA 嵌入宿主基因體，也內含啟動病毒基因表現的啟動子。"],
["The gag gene","gag 位於內部，編碼病毒核心蛋白。"],
["The pol gene","pol 位於內部，編碼蛋白酶、整合酶與反轉錄酶。"],
["The env gene","env 位於內部，編碼病毒套膜蛋白。"]]},
{c:"26.5",s:"下 p.44 · gag, pol, and env genes",q:"Which gene of an integrated retrovirus encodes the viral protease, integrase, and reverse transcriptase?",a:1,o:[
["gag","gag 編碼病毒顆粒內部的核心與衣殼蛋白。"],
["pol","正確。pol 基因一次編碼病毒複製與成熟所需的三大酵素：protease、integrase、reverse transcriptase。"],
["env","env 編碼病毒外層套膜蛋白。"],
["src","src 是 Rous sarcoma virus 額外攜帶的致癌基因（tyrosine kinase）。"]]},
{c:"26.5",s:"下 p.43, 45 · Host DNA staggered cut and 9-bp repeats",q:"During integration of retroviral DNA (similar to bacterial transposon insertion), how are short host DNA direct repeats generated at both ends?",a:2,o:[
["Reverse transcriptase copies the host promoter twice","短重複源自宿主 DNA 被交錯切開後的補齊，非 RT 重抄。"],
["Host RNA Pol II transcribes the junction backward","與 Pol II 無關。"],
["Integrase makes staggered cuts in the two host DNA strands; after ligation, two 9-bp gaps are filled by DNA Pol I, creating 9-bp host repeats flanking the insert","正確。交錯切割 + 接合 + Pol I 填補缺口自然產生兩端 9-bp 同向重複。"],
["Telomerase adds 9-bp repeats to both ends of the viral DNA","端粒酶只延伸染色體 3' 端。"]]},
{c:"26.5",s:"下 p.46 · Rous sarcoma virus and src",q:"What does the src oncogene carried by Rous sarcoma virus encode, and how does it cause cancer?",a:0,o:[
["A tyrosine kinase regulating cell division and communication; overexpression drives uncontrolled cell proliferation","正確。Peyton Rous 發現可致雞肉瘤的首個 RNA 腫瘤病毒。"],
["A viral protease that kills T lymphocytes","殺死 T 細胞的是 HIV，不是 Rous sarcoma virus。"],
["A telomerase RNA template that prevents apoptosis","src 是酪胺酸激酶基因。"],
["A DNA repair helicase that causes xeroderma pigmentosum","那是 NER 的 XPB/XPD 基因。"]]},
{c:"26.5",s:"下 p.47–48 · HIV genome, mutation rate, and vaccine challenge",q:"Which set of features characterizes HIV and makes vaccine development unusually difficult?",a:3,o:[
["Huge 200 kb genome, high-fidelity RT, and tumor induction without cell death","HIV 基因體僅 9.7 kb、RT 錯誤率極高，且會殺死 T 細胞。"],
["DNA genome that never integrates into host chromosomes","HIV 是整合進宿主 DNA 的 RNA 反轉錄病毒。"],
["Lack of alternative splicing and inability to mutate the env gene","HIV 靠選擇性剪接生出多蛋白，且 env 基因頻繁突變。"],
["Small 9.7 kb genome using alternative splicing, destruction of T lymphocytes, and an RT ~10× more error-prone than other RTs (rapidly mutating env)","正確。幾乎每輪複製都會產生 1 個以上突變，使 env 套膜蛋白不斷改變，疫苗極難鎖定。"]]},
{c:"26.5",s:"下 p.49 · AZT mechanism of action (國考 醫師 106-2, 107-1, 110-1)",q:"How does AZT (3'-azido-2',3'-dideoxythymidine) inhibit HIV replication?",a:1,o:[
["It irreversibly inhibits HIV protease by mimicking a peptide bond","抑制蛋白酶的是 Indinavir、Lopinavir 等 PI。"],
["Converted to AZT triphosphate, it is incorporated by HIV RT and acts as a chain terminator because it lacks a 3'-OH group","正確。國考連考 5 次！AZT-TP 對 HIV RT 親和力高於 dTTP，嵌入後因無 3'-OH 而終止 DNA 鏈延長。"],
["It blocks RNase H exclusively without being incorporated into DNA","AZT 是被摻入新生 DNA 鏈的鏈終止劑。"],
["It prevents ATP synthesis in T lymphocytes","與 ATP 合成無關。"]]},
{c:"26.5",s:"下 p.49 · AZT selectivity and toxicity (國考 醫師 99-2, 104-1)",q:"Which statement about AZT in the treatment of HIV-1 infection is FALSE?",a:3,o:[
["AZT enters HIV-infected T lymphocytes and is phosphorylated to AZT triphosphate","正確敘述：進入細胞後轉成活性的 AZT-TP。"],
["HIV reverse transcriptase binds AZT triphosphate with higher affinity than normal dTTP","正確敘述：這是其高療效的來源。"],
["Incorporation of AZT triphosphate into the growing viral DNA chain causes premature chain termination","正確敘述：因缺少 3'-OH 無法繼續延長。"],
["Human T-lymphocyte cellular DNA polymerases have high affinity for AZT triphosphate, which is the intended therapeutic mechanism","正確（此項錯誤！）。人類細胞 DNA 聚合酶對 AZT-TP 的親和力「較低」，才得以選擇性抑病毒；但它仍會影響骨髓細胞而造成貧血副作用！"]]},
{c:"26.5",s:"下 p.49 · Dual HIV/HBV reverse transcriptase inhibitors",q:"Which nucleotide reverse transcriptase inhibitors are highlighted in the lecture for treating BOTH HIV/AIDS and HBV?",a:2,o:[
["Rifampin and Actinomycin D","兩者皆為 DNA 依賴性轉錄抑制劑。"],
["Zolgensma and Spinraza","兩者為治療 SMA 的基因/剪接藥物。"],
["Entecavir and Tenofovir disoproxil","正確。兩者皆屬核苷酸反轉錄酶抑制劑，同時用於治療 HIV 與 B 型肝炎病毒（HBV）。"],
["Indinavir and Saquinavir","兩者為 HIV 蛋白酶抑制劑（PI）。"]]},
{c:"26.5",s:"下 p.48, 50 · HIV protease inhibitors and combination therapy",q:"In HIV protease inhibitors (such as Indinavir, Lopinavir, Nelfinavir, Saquinavir), what are the chemical roles of the key hydroxyl (–OH) and adjacent benzyl groups, and why are they combined with RT inhibitors?",a:0,o:[
["The –OH mimics the tetrahedral transition-state intermediate and the benzyl group positions the drug in the active site; combination therapy counters rapid HIV mutation","正確。過渡態類似物緊密卡死 Asp²⁵ 活性位，與 RT 抑制劑合併大幅降低抗藥性。"],
["The –OH acts as a nucleophile to extend DNA and the benzyl group intercalates G≡C","這是蛋白酶過渡態抑制劑，不延長 DNA 也不嵌入鹼基對。"],
["They degrade viral RNA directly via phosphorolysis","磷酸解是細菌 PNPase 的作用。"],
["They bind host ribosomes to block translation of gag","它們直接抑制病毒本身的蛋白酶。"]]},
{c:"26.5",s:"下 p.51–52 · Telomerase in cancer cells (國考 醫師 97-2)",q:"Increased activity of which enzyme allows cancer cells to bypass normal cellular aging (senescence)?",a:3,o:[
["DNA polymerase α","Pol α 負責起始引子延伸，無法解決末端複製縮短問題。"],
["DNA polymerase δ","Pol δ 合成 lagging strand，移除末端引子後仍留缺口。"],
["DNA ligase","DNA ligase 只封閉 nick，不能延長端粒。"],
["Telomerase","正確。端粒酶持續延長染色體 3' 端粒，避免染色體逐代縮短，使癌細胞不會進入正常老化。"]]},
{c:"26.5",s:"下 p.51–53 · Telomerase structure and mechanism",q:"Why is human telomerase classified as a specialized cellular reverse transcriptase?",a:1,o:[
["It copies the entire cellular mRNA transcriptome into DNA","它只抄自己攜帶的一小段 RNA 模板。"],
["It is an RNP carrying an ~150 nt RNA component (with 1.5 copies of the CyAx repeat) that serves as an internal template to extend the TxGy 3' overhang of telomeres","正確。延伸 3' 端後，互補股再由 DNA 聚合酶（用 RNA primer）與 ligase 補齊。"],
["It uses a host tRNA primer to integrate telomeres into retroviruses","使用宿主 tRNA 引子的是反轉錄病毒 RT，不是 telomerase。"],
["It synthesizes RNA from a telomeric DNA template without any RNA subunit","Telomerase 是以自帶 RNA 為模板合成 DNA（RNA→DNA）。"]]},
{c:"26.5",s:"下 p.53–54 · T loop and TRF1/TRF2",q:"How do mammalian cells protect the long single-stranded 3' overhang of telomeres from nucleases and double-strand break (DSB) repair enzymes?",a:2,o:[
["By attaching a 5' 7-methylguanosine cap to the DNA end","5' cap 只加在真核 mRNA 上。"],
["By covalently ligating the two ends of each chromosome into a circle","真核線性染色體不會環化。"],
["The 3' single-stranded overhang folds back and invades the double-stranded telomere to form a T loop, stabilized by TRF1 and especially TRF2","正確。T loop 入侵結構類似同源重組，TRF2 是促成 T loop 形成並隱藏染色體末端的關鍵。"],
["By coating the overhang with bacterial SSB and SeqA","SSB 與 SeqA 是細菌 DNA 複製蛋白。"]]},
{c:"26.5",s:"下 p.55–56 · RNA World Hypothesis & prebiotic adenine",q:"What evolutionary paradox does the RNA World Hypothesis (Woese, Crick, Orgel) resolve, and which nucleobase forms readily from HCN in prebiotic simulations?",a:0,o:[
["The 'information or enzyme first' paradox (RNA does both); adenine forms in notable yields from concentrated ammonium cyanide (HCN)","正確。這也呼應為何 adenosine 是許多現代酵素輔酶的核心組件。"],
["The origin of the nuclear envelope; thymine forms directly from methane alone","假說核心是解決資訊與催化誰先出現的難題，且早地易合成的是 adenine。"],
["Why proteins cannot fold without DNA; uracil is the sole component of all cofactors","現代輔酶核心是 adenosine（源自 adenine）。"],
["Why mitochondria have circular DNA; cytosine is formed from O₂ and N₂","早期地球大氣為還原性（CH₄、NH₃、H₂O、H₂），非富氧。"]]},
{c:"26.5",s:"下 p.57 · Gerald Joyce's cross-replicating ribozymes",q:"In Gerald Joyce's 2009 experiment demonstrating self-sustained RNA replication, how do Ribozymes E and E′ achieve exponential growth without proteins?",a:1,o:[
["Ribozyme E directly copies itself using NTP monomers like RNA Pol II","系統靠的是「交叉催化組裝寡核苷酸片段」。"],
["Ribozyme E catalyzes assembly of substrates A′ and B′ into complementary Ribozyme E′, which in turn assembles A and B into more Ribozyme E","正確。兩個核酶互相催化對方合成，在底物充足時不靠蛋白即可指數倍增。"],
["Ribozyme E recruits E. coli Pol III to amplify E′","全程完全沒有蛋白質參與。"],
["Ribozyme E cleaves itself into 41 nt hammerhead fragments","這是交叉組裝合成，不是自我切碎。"]]},
{c:"26.5",s:"下 p.58 · Shared properties of ribozymes and protein enzymes",q:"Which statement accurately compares ribozymes (from >400 nt Tetrahymena Group I intron to 41 nt hammerhead) with protein enzymes?",a:3,o:[
["Ribozymes are immune to heat denaturation because RNA has no 3D structure","核酶高度仰賴精密的 3D 結構，高於 Tm 加熱即失活。"],
["Single-nucleotide mutations never affect ribozyme catalysis","關鍵核苷酸突變會破壞催化活性，如同胺基酸突變影響蛋白酵素。"],
["Complementary oligonucleotides enhance ribozyme folding","能干擾鹼基配對的互補序列會破壞核酶結構而使其失活。"],
["Both depend on precise 3D folding stabilized by noncovalent interactions and lose activity upon heating above Tm, denaturants, or essential sequence mutations","正確。這是核酶與蛋白酵素在結構功能上的高度平行性。"]]},
{c:"26.5",s:"下 p.59 · SELEX method and aptamers",q:"What is the correct workflow and goal of SELEX (Systematic Evolution of Ligands by Exponential Enrichment)?",a:2,o:[
["Synthesizing a single known RNA sequence and cutting it with RNase P to make siRNA","SELEX 從高達 10¹⁵ 種隨機序列池出發進行多輪富集。"],
["Sequencing genomic DNA by dideoxy chain termination","那是 Sanger 定序（Ch8/Ch9）。"],
["Passing a diverse pool (~10¹⁵ random ~25 nt RNAs) over a target-bound resin (e.g., ATP), eluting bound RNAs with salt, amplifying via reverse transcription + transcription, and repeating cycles to evolve high-affinity aptamers","正確。透過反覆「結合→洗脫→反轉錄擴增→轉錄」指數富集出高親和力目標結合子（aptamer）。"],
["Using CRISPR-Cas9 to delete introns from human cell lines","那是基因編輯技術（Ch9）。"]]}
];

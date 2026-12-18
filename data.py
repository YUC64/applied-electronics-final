# -*- coding: utf-8 -*-
"""題庫：應用電子學(一) 第三次、第四次作業（光電二乙 115-1）

資料依 iLearn「應用電子學(一)」作業三、作業四 PDF（含老師答案）與
「作業三&四解析」影片逐題整理。ans 為正確選項索引（0=A）。
"""

HW3 = [
    dict(
        id="h3-1", hw=3, no="1", topic="集極回授偏壓", tag="DC 偏壓",
        prompt="根據附圖的集極回授電路，求下列各值。",
        fig="h3_1",
        tip="回授電阻 R_B 接在 C 與 B 之間：分母要用 R_B + β(R_C + R_E)。",
        qs=[
            dict(n="1.1", q="基極電流 I<sub>B</sub> 為何？", opts=["20.91 µA", "11.42 µA", "26.14 µA", "15.88 µA"], ans=3),
            dict(n="1.2", q="集極電流 I<sub>C</sub> 為何？", opts=["3.13 mA", "2.51 mA", "1.91 mA", "1.37 mA"], ans=2),
            dict(n="1.3", q="集極電壓 V<sub>C</sub> 為何？", opts=["6.56 V", "15 V", "12 V", "9.12 V"], ans=3),
        ],
        steps=[
            dict(t="輸入迴路：V<sub>CC</sub> → R<sub>B</sub> → B–E 接面 → R<sub>E</sub>（R<sub>B</sub> 由集極回授，等效電阻要加 β(R<sub>C</sub>+R<sub>E</sub>)）"),
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B+\beta(R_C+R_E)}=\frac{16-0.7}{470\text{k}+120(3.6\text{k}+0.51\text{k})}=15.88\ \mu\text{A}"),
            dict(f=r"I_C=\beta I_B=120(15.88\ \mu\text{A})=1.91\ \text{mA}"),
            dict(f=r"V_C=V_{CC}-I_C R_C=16-(1.91\text{m})(3.6\text{k})=9.12\ \text{V}"),
        ],
    ),
    dict(
        id="h3-2", hw=3, no="2", topic="電壓回授偏壓", tag="DC 偏壓",
        prompt="根據附圖的電壓回授電路，求下列各值。",
        fig="h3_2",
        tip="R<sub>B</sub> 是 470 kΩ 與 220 kΩ 串聯 = 690 kΩ（中間那顆 5 µF 是旁路，直流不影響）。",
        qs=[
            dict(n="2.1", q="集極電流 I<sub>C</sub> 為何？", opts=["1.44 mA", "2.64 mA", "2.01 mA", "3.29 mA"], ans=2),
            dict(n="2.2", q="集極電壓 V<sub>C</sub> 為何？", opts=["12.65 V", "23.12 V", "28.91 V", "17.54 V"], ans=3),
            dict(n="2.3", q="射極電壓 V<sub>E</sub> 為何？", opts=["2.18 V", "4.99 V", "3.99 V", "3.02 V"], ans=3),
            dict(n="2.4", q="集射極電壓 V<sub>CE</sub> 為何？", opts=["19.12 V", "10.42 V", "14.52 V", "23.91 V"], ans=2),
        ],
        steps=[
            dict(t="R<sub>B</sub> = 470 kΩ + 220 kΩ = 690 kΩ"),
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B+\beta(R_C+R_E)}=\frac{30-0.7}{690\text{k}+100(6.2\text{k}+1.5\text{k})}=20.07\ \mu\text{A}"),
            dict(f=r"I_C=\beta I_B=100(20.07\ \mu\text{A})=2.01\ \text{mA}"),
            dict(f=r"V_C=V_{CC}-I_C R_C=30-(2.01\text{m})(6.2\text{k})=17.54\ \text{V}"),
            dict(f=r"V_E\simeq I_E R_E\simeq I_C R_E=(2.01\text{m})(1.5\text{k})=3.02\ \text{V}"),
            dict(f=r"V_{CE}=V_{CC}-I_C(R_C+R_E)=30-(2.01\text{m})(6.2\text{k}+1.5\text{k})=14.52\ \text{V}"),
        ],
    ),
    dict(
        id="h3-3", hw=3, no="3", topic="回授偏壓（已知 V<sub>B</sub>）", tag="DC 偏壓",
        prompt="已知附圖電路的 V<sub>B</sub> = 4 V，求下列各值。",
        fig="h3_3",
        tip="由 V<sub>B</sub> 反推 V<sub>E</sub>→I<sub>C</sub>→V<sub>C</sub>；R<sub>B</sub> 跨 C–B，所以 I<sub>B</sub>=(V<sub>C</sub>−V<sub>B</sub>)/R<sub>B</sub>。",
        qs=[
            dict(n="3.1", q="射極電壓 V<sub>E</sub> 為何？", opts=["2.38 V", "5.44 V", "3.3 V", "4.36 V"], ans=2),
            dict(n="3.2", q="集極電流 I<sub>C</sub> 為何？", opts=["2.75 mA", "3.6 mA", "1.96 mA", "4.5 mA"], ans=0),
            dict(n="3.3", q="集極電壓 V<sub>C</sub> 為何？", opts=["15.85 V", "19.75 V", "11.95 V", "8.65 V"], ans=2),
            dict(n="3.4", q="集射極電壓 V<sub>CE</sub> 為何？", opts=["11.4 V", "6.23 V", "14.3 V", "8.65 V"], ans=3),
            dict(n="3.5", q="基極電流 I<sub>B</sub> 為何？", opts=["39.75 µA", "31.89 µA", "17.35 µA", "24.09 µA"], ans=3),
            dict(n="3.6", q="電流增益 β 為何？", opts=["187.25", "81.56", "114.16", "149.62"], ans=2),
        ],
        steps=[
            dict(f=r"V_E=V_B-V_{BE}=4-0.7=3.3\ \text{V}"),
            dict(f=r"I_C\simeq I_E=\frac{V_E}{R_E}=\frac{3.3}{1.2\text{k}}=2.75\ \text{mA}"),
            dict(f=r"V_C=V_{CC}-I_C R_C=18-(2.75\text{m})(2.2\text{k})=11.95\ \text{V}"),
            dict(f=r"V_{CE}=V_C-V_E=11.95-3.3=8.65\ \text{V}"),
            dict(t="R<sub>B</sub> 接在 C 與 B 之間，流過它的電流才是 I<sub>B</sub>："),
            dict(f=r"I_B=\frac{V_C-V_B}{R_B}=\frac{11.95-4}{330\text{k}}=24.09\ \mu\text{A},\qquad \beta=\frac{I_C}{I_B}=\frac{2.75\text{m}}{24.09\ \mu\text{A}}=114.16"),
        ],
    ),
    dict(
        id="h3-4", hw=3, no="4", topic="負電源射極偏壓", tag="DC 偏壓",
        prompt="求附圖電路中的射極電壓 V<sub>E</sub> 與射極電流 I<sub>E</sub>。",
        fig="h3_4",
        tip="射極經 1.2 kΩ 接到 −6 V：V<sub>E</sub> = −6 + I<sub>E</sub>(1.2 kΩ)；基極由 +6 V 經 330 kΩ 供電。",
        qs=[
            dict(n="4.1", q="射極電壓 V<sub>E</sub> 為多少？", opts=["−2.54 V", "−3.45 V", "2.54 V", "3.45 V"], ans=0),
            dict(n="4.2", q="射極電流 I<sub>E</sub> 為何？", opts=["2.88 mA", "2.07 mA", "4.75 mA", "3.8 mA"], ans=0),
        ],
        steps=[
            dict(t="迴路：+6 V → R<sub>B</sub> → V<sub>BE</sub> → R<sub>E</sub> → (−6 V)，總壓差 6 − 0.7 + 6 = 11.3 V"),
            dict(f=r"I_B=\frac{6-0.7+6}{R_B+(\beta+1)R_E}=\frac{11.3}{330\text{k}+121(1.2\text{k})}=23.78\ \mu\text{A}"),
            dict(f=r"I_E=(\beta+1)I_B=121(23.78\ \mu\text{A})=2.88\ \text{mA}"),
            dict(f=r"V_E=-6+I_E R_E=-6+(2.88\text{m})(1.2\text{k})=-2.54\ \text{V}"),
        ],
    ),
    dict(
        id="h3-5", hw=3, no="5", topic="射極穩定偏壓 + r<sub>o</sub> 小訊號", tag="BJT 小訊號",
        prompt="針對附圖電路，求下列各值；(d) 將 r<sub>o</sub> 改為 20 kΩ，重做 (b)、(c)。",
        fig="h3_5",
        tip="有 r<sub>o</sub> 時：Z<sub>b</sub> = βr<sub>e</sub> + [(β+1)+R<sub>C</sub>/r<sub>o</sub>]·R<sub>E</sub> / [1+(R<sub>C</sub>+R<sub>E</sub>)/r<sub>o</sub>]。",
        qs=[
            dict(n="5.1", q="小訊號射極電阻 r<sub>e</sub> 為何？", opts=["8.82 Ω", "5.34 Ω", "7.05 Ω", "3.85 Ω"], ans=1),
            dict(n="5.2", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["83.31 kΩ", "191.23 kΩ", "153.14 kΩ", "118.37 kΩ"], ans=3),
            dict(n="5.3", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["1.58 kΩ", "3.63 kΩ", "2.2 kΩ", "2.9 kΩ"], ans=2),
            dict(n="5.4", q="電壓增益 A<sub>v</sub> 為何？", opts=["−2.99", "−2.39", "−1.3", "−1.81"], ans=3),
            dict(n="5.5", q="r<sub>o</sub> = 20 kΩ 時的 Z<sub>i</sub> 為何？", opts=["105.95 kΩ", "76.35 kΩ", "140.45 kΩ", "175.35 kΩ"], ans=0),
            dict(n="5.6", q="r<sub>o</sub> = 20 kΩ 時的 Z<sub>o</sub> 為何？", opts=["2.2 kΩ", "2.9 kΩ", "3.63 kΩ", "1.58 kΩ"], ans=0),
            dict(n="5.7", q="r<sub>o</sub> = 20 kΩ 時的 A<sub>v</sub> 為何？", opts=["−1.81", "−2.98", "−2.39", "−1.3"], ans=0),
        ],
        steps=[
            dict(t="先做直流（r<sub>o</sub> 不影響直流）："),
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}=\frac{20-0.7}{390\text{k}+141(1.2\text{k})}=34.51\ \mu\text{A}"),
            dict(f=r"I_E=(\beta+1)I_B=141(34.51\ \mu\text{A})=4.866\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{I_E}=5.34\ \Omega"),
            dict(f=r"Z_b=\beta r_e+(\beta+1)R_E=(140)(5.34)+(141)(1.2\text{k})=747.6+169.2\text{k}=169.95\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=390\text{k}\parallel169.95\text{k}=118.37\ \text{k}\Omega,\qquad Z_o=R_C=2.2\ \text{k}\Omega"),
            dict(f=r"A_v=-\frac{\beta R_C}{Z_b}=-\frac{(140)(2.2\text{k})}{169.95\text{k}}=-1.81"),
            dict(t="(d) r<sub>o</sub> = 20 kΩ 時（依解析影片公式）："),
            dict(f=r"Z_b=\beta r_e+\Big[(\beta+1)+\frac{R_C}{r_o}\Big]\frac{R_E}{1+(R_C+R_E)/r_o}=747.6+144.72\text{k}=145.47\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=390\text{k}\parallel145.47\text{k}=105.95\ \text{k}\Omega,\qquad Z_o=R_C=2.2\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{-\beta R_C/Z_b}{1+(R_C+R_E)/r_o}=\frac{-2.117}{1.17}=-1.81"),
        ],
    ),
    dict(
        id="h3-6", hw=3, no="6", topic="射極穩定偏壓（C<sub>E</sub> 旁路 0.47 kΩ）", tag="BJT 小訊號",
        prompt="針對附圖電路，求 (a) r<sub>e</sub>；(b) Z<sub>i</sub> 與 A<sub>v</sub>。",
        fig="h3_6",
        tip="C<sub>E</sub> 把 0.47 kΩ 旁路掉 → 小訊號只剩 R<sub>E</sub> = 1.2 kΩ；但直流兩顆都要算。",
        qs=[
            dict(n="6.1", q="小訊號射極電阻 r<sub>e</sub> 為何？", opts=["5 Ω", "11 Ω", "9 Ω", "7 Ω"], ans=3),
            dict(n="6.2", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["88.2 kΩ", "110 kΩ", "66.8 kΩ", "48.1 kΩ"], ans=2),
            dict(n="6.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["−6.03", "−4.57", "−3.29", "−7.54"], ans=1),
        ],
        steps=[
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B+(\beta+1)(R_E+0.47\text{k})}=\frac{22-0.7}{330\text{k}+81(1.2\text{k}+0.47\text{k})}=45.78\ \mu\text{A}"),
            dict(f=r"I_E=81(45.78\ \mu\text{A})=3.71\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{3.71\ \text{mA}}=7\ \Omega"),
            dict(f=r"Z_b=\beta r_e+\Big[(\beta+1)+\frac{R_C}{r_o}\Big]\frac{R_E}{1+(R_C+R_E)/r_o}=560+\frac{81.14}{1.17}(1.2\text{k})=83.78\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=330\text{k}\parallel83.78\text{k}=66.82\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{-\beta R_C/Z_b}{1+(R_C+R_E)/r_o}=\frac{-(80)(5.6\text{k})/83.78\text{k}}{1.17}=-4.57"),
        ],
    ),
    dict(
        id="h3-7", hw=3, no="7", topic="射極隨耦器（CC）", tag="BJT 小訊號",
        prompt="針對附圖電路，求 (a) r<sub>e</sub> 與 βr<sub>e</sub>；(b) Z<sub>i</sub> 與 Z<sub>o</sub>；(c) A<sub>v</sub>。",
        fig="h3_7",
        tip="集極直接接 V<sub>CC</sub>（交流接地），輸出在射極：A<sub>v</sub> = R<sub>E</sub>/(R<sub>E</sub>+r<sub>e</sub>)，Z<sub>o</sub> = R<sub>E</sub>∥r<sub>e</sub>。",
        qs=[
            dict(n="7.1", q="r<sub>e</sub> 為何？", opts=["6.28 Ω", "14.4 Ω", "8.72 Ω", "11.5 Ω"], ans=2),
            dict(n="7.2", q="βr<sub>e</sub> 為何？", opts=["1581.5 Ω", "1270.6 Ω", "691.4 Ω", "959.2 Ω"], ans=3),
            dict(n="7.3", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["99.95 kΩ", "229.55 kΩ", "142.25 kΩ", "183.65 kΩ"], ans=2),
            dict(n="7.4", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["14.25 Ω", "6.21 Ω", "8.69 Ω", "11.46 Ω"], ans=2),
            dict(n="7.5", q="電壓增益 A<sub>v</sub> 為何？", opts=["0.997", "0.718", "1.32", "1.64"], ans=0),
        ],
        steps=[
            dict(f=r"I_B=\frac{16-0.7}{270\text{k}+111(2.7\text{k})}=\frac{15.3}{569.7\text{k}}=26.86\ \mu\text{A}"),
            dict(f=r"I_E=111(26.86\ \mu\text{A})=2.98\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{2.98\ \text{mA}}=8.72\ \Omega"),
            dict(f=r"\beta r_e=(110)(8.72)=959.2\ \Omega"),
            dict(f=r"Z_b=\beta r_e+(\beta+1)R_E=959.2+111(2.7\text{k})=300.66\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=270\text{k}\parallel300.66\text{k}=142.25\ \text{k}\Omega,\qquad Z_o=R_E\parallel r_e=2.7\text{k}\parallel8.72=8.69\ \Omega"),
            dict(f=r"A_v=\frac{R_E}{R_E+r_e}=\frac{2.7\text{k}}{2.7\text{k}+8.72}=0.997"),
        ],
    ),
    dict(
        id="h3-8", hw=3, no="8", topic="射極隨耦器（負電源）", tag="BJT 小訊號",
        prompt="針對附圖電路，求 (a) Z<sub>i</sub> 與 Z<sub>o</sub>；(b) A<sub>v</sub>；(c) 當 V<sub>i</sub> = 1 mV 時的 V<sub>o</sub>。",
        fig="h3_8",
        tip="R<sub>E</sub> 接到 −8 V：直流用 8 V 壓差；小訊號 R<sub>E</sub>' = R<sub>E</sub>∥r<sub>o</sub>。",
        qs=[
            dict(n="8.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["312 kΩ", "236 kΩ", "390 kΩ", "170 kΩ"], ans=1),
            dict(n="8.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["31.2 Ω", "51.1 Ω", "40.9 Ω", "22.3 Ω"], ans=0),
            dict(n="8.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["0.994", "0.715", "1.31", "1.64"], ans=0),
            dict(n="8.4", q="輸出電壓 V<sub>o</sub> 為何？", opts=["0.715 mV", "1.64 mV", "0.994 mV", "1.31 mV"], ans=2),
        ],
        steps=[
            dict(f=r"I_B=\frac{8-0.7}{390\text{k}+121(5.6\text{k})}=\frac{7.3}{1067.6\text{k}}=6.84\ \mu\text{A}"),
            dict(f=r"I_E=121(6.84\ \mu\text{A})=0.828\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{0.828\ \text{mA}}=31.4\ \Omega"),
            dict(f=r"R_E'=R_E\parallel r_o=5.6\text{k}\parallel40\text{k}=4.914\text{k}\Omega"),
            dict(f=r"Z_b=\beta r_e+(\beta+1)R_E'=(120)(31.4)+(121)(4.914\text{k})=598.16\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=390\text{k}\parallel598.16\text{k}=236.1\ \text{k}\Omega,\qquad Z_o=R_E\parallel r_e=31.2\ \Omega"),
            dict(f=r"A_v=\frac{(\beta+1)R_E'}{Z_b}=\frac{(121)(4.914\text{k})}{598.16\text{k}}=0.994"),
            dict(f=r"V_o=A_v V_i=(0.994)(1\ \text{mV})=0.994\ \text{mV}"),
        ],
    ),
    dict(
        id="h3-9", hw=3, no="9", topic="JFET 固定偏壓（量得 V<sub>D</sub>）", tag="FET 直流",
        prompt="已知附圖中量測所得的 V<sub>D</sub>，求下列各值。",
        fig="h3_9",
        tip="先由 V<sub>D</sub> 求 I<sub>D</sub>，再用 Shockley 方程式反推 V<sub>GS</sub>（V<sub>GG</sub> = −V<sub>GS</sub>）。",
        qs=[
            dict(n="9.1", q="汲極電流 I<sub>D</sub> 為何？", opts=["2.255 mA", "4.125 mA", "3.125 mA", "5.165 mA"], ans=2),
            dict(n="9.2", q="汲源極電壓 V<sub>DS</sub> 為何？", opts=["6.48 V", "11.9 V", "14.8 V", "9 V"], ans=3),
            dict(n="9.3", q="閘極偏壓電源大小 V<sub>GG</sub> 為何？", opts=["1.08 V", "1.5 V", "1.98 V", "2.47 V"], ans=1),
        ],
        steps=[
            dict(f=r"I_D=\frac{V_{DD}-V_D}{R_D}=\frac{14-9}{1.6\text{k}}=3.125\ \text{mA}"),
            dict(f=r"V_{DS}=V_D-V_S=9-0=9\ \text{V}"),
            dict(f=r"I_D=I_{DSS}\Big(1-\frac{V_{GS}}{V_P}\Big)^2\ \Rightarrow\ V_{GS}=V_P\Big(1-\sqrt{\frac{I_D}{I_{DSS}}}\Big)=(-4)\Big(1-\sqrt{\tfrac{3.125}{8}}\Big)=-1.5\ \text{V}"),
            dict(f=r"\therefore\ V_{GG}=1.5\ \text{V}"),
        ],
    ),
    dict(
        id="h3-10", hw=3, no="10", topic="JFET 共源極放大器（固定偏壓）", tag="FET 小訊號",
        prompt="若 I<sub>DSS</sub> = 12 mA、V<sub>P</sub> = −6 V、y<sub>os</sub> = 40 µS，求附圖電路的 Z<sub>i</sub>、Z<sub>o</sub> 與 A<sub>v</sub>。",
        fig="h3_10",
        tip="g<sub>m</sub> = (2I<sub>DSS</sub>/|V<sub>P</sub>|)(1 − V<sub>GS</sub>/V<sub>P</sub>)；r<sub>d</sub> = 1/y<sub>os</sub>；A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)。",
        qs=[
            dict(n="10.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["1 MΩ", "1.32 MΩ", "0.72 MΩ", "1.65 MΩ"], ans=0),
            dict(n="10.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["1.21 kΩ", "1.68 kΩ", "2.77 kΩ", "2.22 kΩ"], ans=1),
            dict(n="10.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["−8.31", "−3.63", "−6.65", "−5.04"], ans=3),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.5\ \text{V},\qquad g_m=\frac{2I_{DSS}}{|V_P|}\Big(1-\frac{V_{GS}}{V_P}\Big)=\frac{2(12\text{m})}{6}\Big(1-\frac{-1.5}{-6}\Big)=4\text{m}(0.75)=3\ \text{mS}"),
            dict(f=r"Z_i=R_G=1\ \text{M}\Omega"),
            dict(f=r"r_d=\frac{1}{y_{os}}=\frac{1}{40\ \mu\text{S}}=25\ \text{k}\Omega,\qquad Z_o=R_D\parallel r_d=1.8\text{k}\parallel25\text{k}=1.68\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(R_D\parallel r_d)=-(3\ \text{mS})(1.68\ \text{k}\Omega)=-5.04"),
        ],
    ),
]

HW4 = [
    dict(
        id="h4-1", hw=4, no="1", topic="JFET 固定偏壓（V<sub>GS</sub> = V<sub>P</sub>）", tag="FET 直流",
        prompt="根據附圖所示電路及參數，回答下列問題。",
        fig="h4_1",
        tip="注意 4 V 電源的極性：閘極比地低 4 V → V<sub>GS</sub> = −4 V = V<sub>P</sub>，電晶體截止。",
        qs=[
            dict(n="1.1", q="求汲極電壓 V<sub>D</sub> 為何？", opts=["0 V", "2 V", "10 V", "18 V"], ans=3),
        ],
        steps=[
            dict(f=r"V_{GS}=-4\ \text{V}=V_P\ \Rightarrow\ I_D=0\ (\text{夾止})"),
            dict(f=r"V_D=V_{DD}-I_D R_D=18-0=18\ \text{V}"),
        ],
    ),
    dict(
        id="h4-2", hw=4, no="2", topic="JFET 自偏壓（數學解 vs 圖解）", tag="FET 直流",
        prompt="所示電路及參數，回答下列問題。",
        fig="h4_2",
        tip="自偏壓：V<sub>GS</sub> = −I<sub>D</sub>R<sub>S</sub>，代入 Shockley 得 I<sub>D</sub> 的二次式。",
        qs=[
            dict(n="2.1", q="利用數學方法建立 I<sub>D</sub> 的二次方程式，選出符合電路特性的 I<sub>DQ</sub>。", opts=["1.25 mA", "2.60 mA", "5.33 mA", "10.90 mA"], ans=1),
            dict(n="2.2", q="與圖解法比較，何者正確？？", opts=["數學法一定較大", "圖解法一定較大", "兩者應近似相同", "兩者完全無關"], ans=2),
        ],
        steps=[
            dict(f=r"V_{GS}=-I_D R_S=-0.75 I_D"),
            dict(f=r"I_D=I_{DSS}\Big(1-\frac{V_{GS}}{V_P}\Big)^2=10\Big(1-\frac{-0.75I_D}{-4}\Big)^2=10(1-0.1875I_D)^2"),
            dict(f=r"0.3516I_D^2-4.75I_D+10=0\ \Rightarrow\ I_D=2.60\ \text{mA}\ (\text{或 }10.9\ \text{mA 不合})\ \,,\ V_{GSQ}=-1.95\ \text{V}"),
            dict(t="數學解與圖解（轉移特性曲線與偏壓線交點）本質上是同一點 → 兩者近似相同。"),
        ],
    ),
    dict(
        id="h4-3", hw=4, no="3", topic="JFET 自偏壓（FIG. 7.86）", tag="FET 直流",
        prompt="依附圖所示電路及參數，回答下列問題。",
        fig="h4_3",
        tip="V<sub>S</sub> = I<sub>D</sub>R<sub>S</sub>、V<sub>G</sub> = 0（R<sub>G</sub> 無電流）→ V<sub>GS</sub> = −I<sub>D</sub>R<sub>S</sub>。",
        qs=[
            dict(n="3.1", q="求 (V<sub>GSQ</sub>, I<sub>DQ</sub>)？", opts=["−1.6 V, 1.0 mA", "−2.8 V, 1.7 mA", "−3.2 V, 2.0 mA", "−6.0 V, 6.0 mA"], ans=1),
            dict(n="3.2", q="求 (V<sub>DS</sub>, V<sub>D</sub>, V<sub>G</sub>, V<sub>S</sub>)？", opts=["8.19, 12, 0, 3.81 V", "2.77, 8.19, 0, 5.41 V", "5.54, 8.26, 0, 2.72 V", "5.54, 8.26, 2.72, 0 V"], ans=2),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.6I_D\ ;\quad I_D=6\Big(1-\frac{V_{GS}}{6}\Big)^2=6(1-0.2667I_D)^2"),
            dict(f=r"0.4267I_D^2-4.2I_D+6=0\ \Rightarrow\ I_{DQ}\simeq1.7\ \text{mA},\quad V_{GSQ}\simeq-2.8\ \text{V}"),
            dict(f=r"V_D=12-I_D R_D=12-(1.7\text{m})(2.2\text{k})=8.26\ \text{V},\qquad V_G=0\ \text{V}"),
            dict(f=r"V_S=I_D R_S=(1.7\text{m})(1.6\text{k})=2.72\ \text{V},\qquad V_{DS}=8.26-2.72=5.54\ \text{V}"),
        ],
    ),
    dict(
        id="h4-4", hw=4, no="4", topic="JFET 分壓器偏壓", tag="FET 直流",
        prompt="依附圖所示電路及參數，回答下列問題。",
        fig="h4_4",
        tip="V<sub>G</sub> = V<sub>DD</sub>R<sub>2</sub>/(R<sub>1</sub>+R<sub>2</sub>)，V<sub>GS</sub> = V<sub>G</sub> − I<sub>D</sub>R<sub>S</sub>（I<sub>G</sub>=0）。",
        qs=[
            dict(n="4.1", q="求 V<sub>G</sub>。", opts=["1.10 V", "2.16 V", "3.50 V", "17.84 V"], ans=1),
            dict(n="4.2", q="求 (I<sub>DQ</sub>, V<sub>GSQ</sub>)", opts=["2.2 mA, −2.2 V", "1.5 mA, −3.3 V", "5.00 mA, −3.3 V", "3.3 mA, −1.5 V"], ans=3),
            dict(n="4.3", q="求 (V<sub>D</sub>, V<sub>S</sub>)。", opts=["12.74 V, 3.63 V", "9.07 V, 2.16 V", "16.36 V, 7.29 V", "20 V, 3.31 V"], ans=0),
            dict(n="4.4", q="求 V<sub>DSQ</sub>。", opts=["3.64 V", "7.29 V", "9.11 V", "12.71 V"], ans=2),
        ],
        steps=[
            dict(f=r"V_G=V_{DD}\frac{R_2}{R_1+R_2}=20\frac{110\text{k}}{910\text{k}+110\text{k}}=2.16\ \text{V}"),
            dict(f=r"V_{GS}=V_G-I_D R_S=2.16-1.1I_D\ ;\quad I_D=10\Big(1-\frac{V_{GS}}{-3.5}\Big)^2"),
            dict(f=r"\text{解得 }I_{DQ}=3.3\ \text{mA},\quad V_{GSQ}=-1.5\ \text{V}"),
            dict(f=r"V_D=20-(3.3\text{m})(2.2\text{k})=12.74\ \text{V},\qquad V_S=(3.3\text{m})(1.1\text{k})=3.63\ \text{V}"),
            dict(f=r"V_{DS}=12.74-3.63=9.11\ \text{V}"),
        ],
    ),
    dict(
        id="h4-5", hw=4, no="5", topic="JFET 源極接 −4 V", tag="FET 直流",
        prompt="針對附圖電路，回答下列問題。",
        fig="h4_5",
        tip="閘極接地（V<sub>G</sub>=0），源極經 R<sub>S</sub> 接 −4 V：V<sub>S</sub> = I<sub>D</sub>R<sub>S</sub> − 4。",
        qs=[
            dict(n="5.1", q="求 (I<sub>DQ</sub>, V<sub>GSQ</sub>)。", opts=["2.7 mA, −2 V", "2.7 mA, 1.97 V", "2 mA, −2.7 V", "6.0 mA, 0 V"], ans=0),
            dict(n="5.2", q="求 (V<sub>DS</sub>, V<sub>S</sub>)。", opts=["10.03 V, −1.97 V", "12.07 V, 1.97 V", "8.12 V, 1.94 V", "8.07 V, −4.00 V"], ans=2),
        ],
        steps=[
            dict(f=r"V_G=0,\quad V_S=I_D R_S-4=2.2I_D-4\ \Rightarrow\ V_{GS}=4-2.2I_D"),
            dict(f=r"I_D=6\Big(1+\frac{V_{GS}}{6}\Big)^2\ \Rightarrow\ I_{DQ}\simeq2.7\ \text{mA},\quad V_{GSQ}\simeq-2\ \text{V}"),
            dict(f=r"V_D=16-(2.7\text{m})(2.2\text{k})=10.06\ \text{V},\qquad V_S=(2.7\text{m})(2.2\text{k})-4=1.94\ \text{V}"),
            dict(f=r"V_{DS}=10.06-1.94=8.12\ \text{V}"),
        ],
    ),
    dict(
        id="h4-6", hw=4, no="6", topic="JFET 共源極放大器（r<sub>d</sub> = 40 kΩ）", tag="FET 小訊號",
        prompt="針對附圖電路，回答下列問題。I<sub>DSS</sub> = 10 mA，V<sub>P</sub> = −4 V，r<sub>d</sub> = 40 kΩ。",
        fig="h4_6",
        tip="V<sub>GS</sub> 由閘極偏壓直接給定 −1.5 V，不必解直流；g<sub>m</sub> 用 Shockley 微分式。",
        qs=[
            dict(n="6.1", q="求輸入阻抗 Z<sub>i</sub>？", opts=["1 MΩ", "40 kΩ", "1.8 kΩ", "1 kΩ"], ans=0),
            dict(n="6.2", q="求輸出阻抗 Z<sub>o</sub>？", opts=["40 kΩ", "1.80 kΩ", "1.72 kΩ", "41.80 kΩ"], ans=2),
            dict(n="6.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["+5.38", "−5.38", "−3.13", "+1.72"], ans=1),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.5\ \text{V},\quad g_m=\frac{2I_{DSS}}{|V_P|}\Big(1-\frac{V_{GS}}{V_P}\Big)=\frac{20\text{m}}{4}\Big(1-\frac{1.5}{4}\Big)=3.125\ \text{mS}"),
            dict(f=r"Z_i=R_G=1\ \text{M}\Omega"),
            dict(f=r"Z_o=R_D\parallel r_d=1.8\text{k}\parallel40\text{k}=1.72\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(R_D\parallel r_d)=-(3.125\ \text{mS})(1.72\ \text{k}\Omega)=-5.38"),
        ],
    ),
    dict(
        id="h4-7", hw=4, no="7", topic="JFET 自偏壓放大器（y 參數）", tag="FET 小訊號",
        prompt="針對附圖電路，回答下列問題。y<sub>fs</sub> = 3000 µS，y<sub>os</sub> = 50 µS。",
        fig="h4_7",
        tip="直接給 y 參數：g<sub>m</sub> = y<sub>fs</sub>、r<sub>d</sub> = 1/y<sub>os</sub>；R<sub>S</sub> 被 20 µF 旁路 → 小訊號無射極電阻。",
        qs=[
            dict(n="7.1", q="求輸入阻抗 Z<sub>i</sub>？", opts=["1 MΩ", "20 kΩ", "3.3 kΩ", "10 MΩ"], ans=3),
            dict(n="7.2", q="求輸出阻抗 Z<sub>o</sub>？", opts=["2.83 kΩ", "3.30 kΩ", "20 kΩ", "23.30 kΩ"], ans=0),
            dict(n="7.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["+8.50", "−9.90", "−8.50", "−2.83"], ans=2),
        ],
        steps=[
            dict(f=r"g_m=y_{fs}=3000\ \mu\text{S}=3\ \text{mS},\qquad r_d=\frac{1}{y_{os}}=\frac{1}{50\ \mu\text{S}}=20\ \text{k}\Omega"),
            dict(f=r"Z_i=R_G=10\ \text{M}\Omega"),
            dict(f=r"Z_o=r_d\parallel R_D=20\text{k}\parallel3.3\text{k}=2.83\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(r_d\parallel R_D)=-(3\ \text{mS})(2.83\ \text{k}\Omega)=-8.49\simeq-8.50"),
        ],
    ),
    dict(
        id="h4-8", hw=4, no="8", topic="移除 C<sub>S</sub>（源極退化）", tag="FET 小訊號",
        prompt="針對附圖電路，回答下列問題。移除 C<sub>S</sub>，V<sub>i</sub> = 20 mV。",
        fig="h4_8",
        tip="C<sub>S</sub> 移除後 R<sub>S</sub> 未被旁路：Z<sub>o</sub> = R<sub>D</sub>∥[r<sub>d</sub>+(1+g<sub>m</sub>r<sub>d</sub>)R<sub>S</sub>]，A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)/(1+g<sub>m</sub>R<sub>S</sub>)。",
        qs=[
            dict(n="8.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["82 MΩ", "11 MΩ", "9.70 MΩ", "93 MΩ"], ans=2),
            dict(n="8.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["100 kΩ", "4.61 kΩ", "0.61 kΩ", "102 kΩ"], ans=1),
            dict(n="8.3", q="輸出電壓 V<sub>o</sub> 為何？", opts=["+50.4 mV", "−211.9 mV", "−20.0 mV", "−50.4 mV"], ans=3),
        ],
        notes=["8.2 答案卷標 (B) 4.61 kΩ（有 △ 記號）；解析影片實算 Z<sub>o</sub> = R<sub>D</sub>∥[r<sub>d</sub>+(1+g<sub>m</sub>r<sub>d</sub>)R<sub>S</sub>] = 2k∥430k ≈ 1.99 kΩ。考場以老師給的 (B) 為準，但要知道公式。"],
        steps=[
            dict(f=r"V_G=20\frac{11\text{M}}{82\text{M}+11\text{M}}=2.366\ \text{V},\qquad V_{GS}=2.366-0.61I_D"),
            dict(f=r"I_D=12\Big(1-\frac{V_{GS}}{-3}\Big)^2\ \Rightarrow\ I_{DQ}\simeq5.47\ \text{mA},\quad V_{GSQ}\simeq-0.97\ \text{V}"),
            dict(f=r"g_{m0}=\frac{2I_{DSS}}{|V_P|}=\frac{24}{3}=8\ \text{mS},\qquad g_m=g_{m0}\Big(1-\frac{V_{GSQ}}{V_P}\Big)=8(1-0.323)=5.4\ \text{mS}"),
            dict(f=r"Z_i=R_1\parallel R_2=82\text{M}\parallel11\text{M}=9.70\ \text{M}\Omega"),
            dict(f=r"Z_o=R_D\parallel\big[r_d+(1+g_m r_d)R_S\big]=2\text{k}\parallel430\text{k}\simeq1.99\ \text{k}\Omega\ (\text{見提醒})"),
            dict(f=r"A_v=\frac{-g_m(R_D\parallel r_d)}{1+g_m R_S}=\frac{-(5.4\text{m})(1.96\text{k})}{1+(5.4\text{m})(610)}=-\frac{10.6}{4.3}\simeq-2.5,\qquad V_o=A_vV_i\simeq-50\ \text{mV}\ \Rightarrow\ (D)"),
        ],
    ),
    dict(
        id="h4-9", hw=4, no="9", topic="保留 C<sub>S</sub>、r<sub>d</sub> 改 20 kΩ", tag="FET 小訊號",
        prompt="承上題保留 C<sub>S</sub>，r<sub>d</sub> 改為 20 kΩ，V<sub>i</sub> = 20 mV。",
        fig="h4_9",
        tip="C<sub>S</sub> 保留 → R<sub>S</sub> 被旁路，Z<sub>o</sub> = R<sub>D</sub>∥r<sub>d</sub>、A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)。",
        qs=[
            dict(n="9.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["9.70 MΩ", "20 kΩ", "11 MΩ", "82 MΩ"], ans=0),
            dict(n="9.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["20 kΩ", "2 kΩ", "1.82 kΩ", "22 kΩ"], ans=2),
            dict(n="9.3", q="輸出電壓 V<sub>o</sub> 為何？", opts=["−196.5 mV", "−198.8 mV", "−211.9 mV", "−108.1 mV"], ans=1),
            dict(n="9.4", q="與上題相比，何者正確？", opts=["Z<sub>i</sub>、Z<sub>o</sub> 皆增加", "Z<sub>i</sub> 降低、增益絕對值增加", "Z<sub>i</sub>、Z<sub>o</sub> 皆不變", "Z<sub>i</sub> 不變、Z<sub>o</sub> 與增益絕對值皆降低"], ans=3),
        ],
        notes=["9.3 解析影片算 V<sub>o</sub> = −196.5 mV（(A)），答案卷標 (B) −198.8 mV，兩者差約 1 %（g<sub>m</sub> 取整）。"],
        steps=[
            dict(f=r"Z_i=R_1\parallel R_2=82\text{M}\parallel11\text{M}=9.70\ \text{M}\Omega\ \ (\text{與 }r_d\text{ 無關，不變})"),
            dict(f=r"Z_o=R_D\parallel r_d=2\text{k}\parallel20\text{k}=1.82\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(R_D\parallel r_d)=-(5.4\text{m})(1.82\text{k})\simeq-9.8\ \Rightarrow\ V_o\simeq-196\ \text{mV}"),
            dict(t="與第 8 題比較：r<sub>d</sub> 變小、且 C<sub>S</sub> 把 R<sub>S</sub> 旁路 → Z<sub>i</sub> 不變、Z<sub>o</sub> 下降、|A<sub>v</sub>| 上升。"),
        ],
    ),
    dict(
        id="h4-10", hw=4, no="10", topic="JFET 共閘極放大器（CG）", tag="FET 小訊號",
        prompt="依下圖所示電路及參數，回答下列問題。V<sub>i</sub> = 0.1 mV。",
        fig="h4_10",
        tip="閘極接地、訊號從源極進 → 共閘極：Z<sub>i</sub> = R<sub>S</sub>∥(r<sub>d</sub>+R<sub>D</sub>)/(1+g<sub>m</sub>r<sub>d</sub>)。",
        qs=[
            dict(n="10.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["1.50 kΩ", "371 Ω", "10 MΩ", "3.30 kΩ"], ans=1),
            dict(n="10.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["40 kΩ", "3.30 kΩ", "512.9 Ω", "3.05 kΩ"], ans=3),
            dict(n="10.3", q="輸出電壓 V<sub>o</sub> 為何？", opts=["+0.670 mV", "−0.670 mV", "+0.100 mV", "−0.305 mV"], ans=0),
        ],
        steps=[
            dict(f=r"V_{GS}=-I_D R_S=-1.5I_D\ ;\quad I_D=8\Big(1-\frac{V_{GS}}{-2.8}\Big)^2\ \Rightarrow\ I_{DQ}\simeq1.16\ \text{mA},\ V_{GSQ}\simeq-1.74\ \text{V}"),
            dict(f=r"g_m=\frac{2I_{DSS}}{|V_P|}\Big(1-\frac{V_{GSQ}}{V_P}\Big)=\frac{16}{2.8}\Big(1-\frac{1.74}{2.8}\Big)\simeq2.17\ \text{mS}"),
            dict(f=r"Z_i=R_S\parallel\frac{r_d+R_D}{1+g_m r_d}=1.5\text{k}\parallel\frac{40\text{k}+3.3\text{k}}{1+(2.17\text{m})(40\text{k})}=1.5\text{k}\parallel495\ \Omega=371\ \Omega"),
            dict(f=r"Z_o=R_D\parallel r_d=3.3\text{k}\parallel40\text{k}=3.05\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{1+g_m r_d}{1+r_d/R_D}=\frac{1+86.9}{1+12.1}=6.7\ \Rightarrow\ V_o=A_v V_i=(6.7)(0.1\ \text{mV})=+0.67\ \text{mV}"),
        ],
    ),
]

PROBLEMS = HW3 + HW4

REMINDERS = [
    ("配分", "作業三、作業四各 10 大題；作業四每小題 3.5 分。"),
    ("計算過程", "每題都要附計算過程，無過程 0 分；要求畫圖就要畫。"),
    ("單位與有效位數", "過程代入值與答案都要標單位；有效位數照題目要求，不要亂四捨五入。"),
    ("ro 題", "題目給 r<sub>o</sub> 就要用 Z<sub>b</sub> = βr<sub>e</sub> + [(β+1)+R<sub>C</sub>/r<sub>o</sub>]·R<sub>E</sub>/[1+(R<sub>C</sub>+R<sub>E</sub>)/r<sub>o</sub>]。"),
    ("r<sub>e</sub> 常數", "常溫下 V<sub>T</sub> = 26 mV，r<sub>e</sub> = 26 mV / I<sub>E</sub>（mA 制）。"),
    ("兩題有小爭議", "作業四 8.2 與 9.3 的答案卷與解析影片算法不同，已標在題目裡。"),
]

FORMULAS = [
    dict(t="BJT 直流偏壓", en="DC BIAS", items=[
        ("V<sub>BE</sub>", "0.7 V（矽、主動區）", r"V_{BE}=0.7\ \text{V}"),
        ("β、α", "I<sub>C</sub> = βI<sub>B</sub>、I<sub>E</sub> = (β+1)I<sub>B</sub>", r"I_C=\beta I_B,\quad I_E=(\beta+1)I_B"),
        ("固定偏壓", "I<sub>B</sub> = (V<sub>CC</sub>−V<sub>BE</sub>)/R<sub>B</sub>", r"I_B=\frac{V_{CC}-V_{BE}}{R_B}"),
        ("射極偏壓", "分母加 (β+1)R<sub>E</sub>", r"I_B=\frac{V_{CC}-V_{BE}}{R_B+(\beta+1)R_E}"),
        ("集極回授", "分母加 β(R<sub>C</sub>+R<sub>E</sub>)", r"I_B=\frac{V_{CC}-V_{BE}}{R_B+\beta(R_C+R_E)}"),
        ("電壓回授", "R<sub>B</sub> 用串聯總值；分母 β(R<sub>C</sub>+R<sub>E</sub>)", r"I_B=\frac{V_{CC}-V_{BE}}{R_B+\beta(R_C+R_E)}"),
        ("V<sub>CE</sub>", "V<sub>CE</sub> = V<sub>CC</sub> − I<sub>C</sub>(R<sub>C</sub>+R<sub>E</sub>)", r"V_{CE}=V_{CC}-I_C(R_C+R_E)"),
    ]),
    dict(t="BJT 小訊號", en="AC MODEL", items=[
        ("r<sub>e</sub>", "26 mV / I<sub>E</sub>", r"r_e=\frac{26\ \text{mV}}{I_E}"),
        ("CE（無旁路）", "Z<sub>b</sub> = βr<sub>e</sub> + (β+1)R<sub>E</sub>", r"Z_b=\beta r_e+(\beta+1)R_E"),
        ("Z<sub>i</sub>、Z<sub>o</sub>", "Z<sub>i</sub> = R<sub>B</sub>∥Z<sub>b</sub>，Z<sub>o</sub> = R<sub>C</sub>", r"Z_i=R_B\parallel Z_b,\quad Z_o=R_C"),
        ("A<sub>v</sub>（CE）", "−βR<sub>C</sub>/Z<sub>b</sub>", r"A_v=-\frac{\beta R_C}{Z_b}"),
        ("含 r<sub>o</sub> 的 Z<sub>b</sub>", "看課本這個式子就對了", r"Z_b=\beta r_e+\Big[(\beta+1)+\frac{R_C}{r_o}\Big]\frac{R_E}{1+(R_C+R_E)/r_o}"),
        ("含 r<sub>o</sub> 的 A<sub>v</sub>", "分母再乘 [1+(R_C+R_E)/r<sub>o</sub>]", r"A_v=\frac{-\beta R_C/Z_b}{1+(R_C+R_E)/r_o}"),
        ("CC（射極隨耦）", "A<sub>v</sub> = R<sub>E</sub>/(R<sub>E</sub>+r<sub>e</sub>)，Z<sub>o</sub> = R<sub>E</sub>∥r<sub>e</sub>", r"A_v=\frac{R_E}{R_E+r_e}"),
    ]),
    dict(t="JFET / FET 直流", en="FET DC", items=[
        ("Shockley", "I<sub>D</sub> = I<sub>DSS</sub>(1 − V<sub>GS</sub>/V<sub>P</sub>)²", r"I_D=I_{DSS}\Big(1-\frac{V_{GS}}{V_P}\Big)^2"),
        ("反推 V<sub>GS</sub>", "已知 I<sub>D</sub> 時用", r"V_{GS}=V_P\Big(1-\sqrt{I_D/I_{DSS}}\Big)"),
        ("自偏壓", "V<sub>GS</sub> = −I<sub>D</sub>R<sub>S</sub>", r"V_{GS}=-I_D R_S"),
        ("分壓偏壓", "V<sub>G</sub> = V<sub>DD</sub>R<sub>2</sub>/(R<sub>1</sub>+R<sub>2</sub>)", r"V_G=V_{DD}\frac{R_2}{R_1+R_2}"),
        ("源極電壓", "V<sub>S</sub> = I<sub>D</sub>R<sub>S</sub>、V<sub>DS</sub> = V<sub>D</sub>−V<sub>S</sub>", r"V_{DS}=V_{DD}-I_D(R_D+R_S)"),
        ("V<sub>GS</sub> = V<sub>P</sub>", "夾止：I<sub>D</sub> = 0", r"I_D=0"),
    ]),
    dict(t="FET 小訊號", en="FET AC", items=[
        ("g<sub>m0</sub>", "2I<sub>DSS</sub>/|V<sub>P</sub>|", r"g_{m0}=\frac{2I_{DSS}}{|V_P|}"),
        ("g<sub>m</sub>", "g<sub>m0</sub>(1 − V<sub>GS</sub>/V<sub>P</sub>)", r"g_m=g_{m0}\Big(1-\frac{V_{GS}}{V_P}\Big)=\frac{2I_{DSS}}{|V_P|}\Big(1-\frac{V_{GS}}{V_P}\Big)"),
        ("y 參數", "g<sub>m</sub> = y<sub>fs</sub>、r<sub>d</sub> = 1/y<sub>os</sub>", r"r_d=\frac{1}{y_{os}}"),
        ("CS（R<sub>S</sub> 旁路）", "Z<sub>i</sub> = R<sub>G</sub>、Z<sub>o</sub> = R<sub>D</sub>∥r<sub>d</sub>", r"A_v=-g_m(R_D\parallel r_d)"),
        ("CS（R<sub>S</sub> 未旁路）", "源極退化", r"Z_o=R_D\parallel\big[r_d+(1+g_m r_d)R_S\big]"),
        ("CD / CG", "共閘極：訊號從源極進", r"Z_i=R_S\parallel\frac{r_d+R_D}{1+g_m r_d},\quad A_v=\frac{1+g_m r_d}{1+r_d/R_D}"),
    ]),
]

SCOPE = [
    ("作業一", "CH2 二極體應用：1, 7, 11, 21, 25, 27, 29, 31, 35, 39（課本題，iLearn 只公告題號；尚未收錄，需要課本這幾頁照片就補上）", "二極體：理想模型 V<sub>D</sub>=0；常壓降模型 V<sub>D</sub>=0.7 V；V<sub>Z</sub> 稽納；半波／全波整流 V<sub>dc</sub>=0.318V<sub>m</sub>（半波）、0.636V<sub>m</sub>（全波）；濾波漣波 V<sub>r</sub>≈V<sub>m</sub>/(fR<sub>L</sub>C)；倍壓電路；截波器（biased clipper）；箝位器（clipper 要畫波形）。"),
    ("作業二", "CH3 P9、P21；CH4 P3、P7、P13、P19；CH5 P5、P9、P11、P13（共 10 題，已完整收錄於下方）", "BJT 特性曲線（β、α、I<sub>CEO</sub>）、四種偏壓設計題、小訊號 Z<sub>i</sub>/Z<sub>o</sub>/A<sub>v</sub>（含 r<sub>o</sub> 與 CB 模型）。"),
    ("作業三", "BJT 偏壓與小訊號 10 大題（已完整解析於本網站）", "集極回授、電壓回授、射極穩定、CC 射極隨耦、含 r<sub>o</sub> 的 Z<sub>b</sub> 公式；JFET 固定偏壓與 CS 放大。"),
    ("作業四", "FET 偏壓與小訊號 10 大題（已完整解析於本網站）", "JFET 自偏壓／分壓偏壓、y 參數、源極退化、共閘極。"),
]

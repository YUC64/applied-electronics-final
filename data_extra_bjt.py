# -*- coding: utf-8 -*-
"""加練（BJT）：對齊第三次作業（BJT 偏壓與小訊號）自編 6 題，數值重新配過。"""
EXTRA_BJT = [
    dict(
        id="bx-1", hw=5, no="1", topic="集極回授偏壓（DC）", tag="BJT 偏壓",
        prompt="附圖集極回授電路：V<sub>CC</sub> = 24 V、R<sub>C</sub> = 4.7 kΩ、R<sub>B</sub> = 680 kΩ、R<sub>E</sub> = 0.68 kΩ、β = 150。",
        fig="bx_1",
        tip="R<sub>B</sub> 從集極回授：分母要用 R<sub>B</sub> + β(R<sub>C</sub> + R<sub>E</sub>)。",
        qs=[
            dict(n="1.1", q="基極電流 I<sub>B</sub> 為何？", opts=["12.50 µA", "15.67 µA", "18.90 µA", "21.30 µA"], ans=1),
            dict(n="1.2", q="集極電流 I<sub>C</sub> 為何？", opts=["1.85 mA", "2.35 mA", "2.75 mA", "3.20 mA"], ans=1),
            dict(n="1.3", q="集極電壓 V<sub>C</sub> 為何？", opts=["9.50 V", "12.95 V", "15.20 V", "18.00 V"], ans=1),
        ],
        steps=[
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B+\beta(R_C+R_E)}=\frac{24-0.7}{680\text{k}+150(4.7\text{k}+0.68\text{k})}=\frac{23.3}{1487\text{k}}=15.67\ \mu\text{A}"),
            dict(f=r"I_C=\beta I_B=150(15.67\ \mu\text{A})=2.35\ \text{mA}"),
            dict(f=r"V_C=V_{CC}-I_C R_C=24-(2.35\text{m})(4.7\text{k})=12.95\ \text{V}"),
        ],
    ),
    dict(
        id="bx-2", hw=5, no="2", topic="分壓器偏壓（DC）", tag="BJT 偏壓",
        prompt="附圖分壓器偏壓電路：V<sub>CC</sub> = 18 V、R<sub>1</sub> = 47 kΩ、R<sub>2</sub> = 10 kΩ、R<sub>C</sub> = 2.2 kΩ、R<sub>E</sub> = 1.2 kΩ、β = 120。",
        fig="bx_2",
        tip="近似分析：先算 V<sub>B</sub>（把 βR<sub>E</sub> ≫ R<sub>2</sub> 的前提記住），再 V<sub>E</sub> → I<sub>E</sub> → V<sub>C</sub>。注意 βR<sub>E</sub> = 144 kΩ 只比 R<sub>2</sub> 大 14 倍，實務上會用精確式；本題照課程的近似法。",
        qs=[
            dict(n="2.1", q="基極電壓 V<sub>B</sub> 為何？", opts=["2.10 V", "3.16 V", "4.20 V", "5.00 V"], ans=1),
            dict(n="2.2", q="射極電流 I<sub>E</sub> 為何？", opts=["1.37 mA", "2.05 mA", "2.46 mA", "3.07 mA"], ans=1),
            dict(n="2.3", q="集射極電壓 V<sub>CE</sub> 為何？", opts=["8.90 V", "11.07 V", "13.53 V", "15.20 V"], ans=1),
        ],
        steps=[
            dict(f=r"V_B=V_{CC}\frac{R_2}{R_1+R_2}=18\frac{10\text{k}}{47\text{k}+10\text{k}}=3.16\ \text{V}"),
            dict(f=r"V_E=V_B-V_{BE}=3.16-0.7=2.46\ \text{V},\qquad I_E=\frac{V_E}{R_E}=\frac{2.46}{1.2\text{k}}=2.05\ \text{mA}"),
            dict(f=r"I_C\simeq I_E=2.05\ \text{mA},\qquad V_C=18-(2.05\text{m})(2.2\text{k})=13.5\ \text{V}"),
            dict(f=r"V_{CE}=V_C-V_E=13.5-2.46=11.07\ \text{V}"),
        ],
    ),
    dict(
        id="bx-3", hw=5, no="3", topic="射極穩定偏壓的小訊號（含 r<sub>o</sub>）", tag="BJT 小訊號",
        prompt="附圖射極穩定放大電路：V<sub>CC</sub> = 24 V、R<sub>B</sub> = 470 kΩ、R<sub>C</sub> = 2.7 kΩ、R<sub>E</sub> = 1.5 kΩ、β = 150、r<sub>o</sub> = 50 kΩ，R<sub>E</sub> 未旁路。",
        fig="bx_3",
        tip="題目給 r<sub>o</sub> 就用課程那組公式：Z<sub>b</sub> = βr<sub>e</sub> + [(β+1)+R<sub>C</sub>/r<sub>o</sub>]·R<sub>E</sub> / [1+(R<sub>C</sub>+R<sub>E</sub>)/r<sub>o</sub>]。",
        qs=[
            dict(n="3.1", q="小訊號射極電阻 r<sub>e</sub> 為何？", opts=["3.85 Ω", "5.15 Ω", "6.70 Ω", "8.20 Ω"], ans=1),
            dict(n="3.2", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["118.4 kΩ", "145.0 kΩ", "209.8 kΩ", "470 kΩ"], ans=1),
            dict(n="3.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["−1.18", "−1.78", "−2.05", "+1.78"], ans=1),
        ],
        steps=[
            dict(f=r"I_B=\frac{24-0.7}{470\text{k}+151(1.5\text{k})}=33.45\ \mu\text{A},\qquad I_E=151(33.45\ \mu\text{A})=5.05\ \text{mA}"),
            dict(f=r"r_e=\frac{26\ \text{mV}}{5.05\ \text{mA}}=5.15\ \Omega,\qquad \beta r_e=772.5\ \Omega"),
            dict(f=r"Z_b=\beta r_e+\Big[(\beta+1)+\frac{R_C}{r_o}\Big]\frac{R_E}{1+(R_C+R_E)/r_o}=772.5+\frac{151.05}{1.084}(1.5\text{k})=209.8\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=470\text{k}\parallel209.8\text{k}=145.0\ \text{k}\Omega,\qquad Z_o=R_C=2.7\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{-\beta R_C/Z_b}{1+(R_C+R_E)/r_o}=\frac{-(150)(2.7\text{k})/209.8\text{k}}{1.084}=-1.78"),
        ],
    ),
    dict(
        id="bx-4", hw=5, no="4", topic="射極隨耦器（CC，含 r<sub>o</sub>）", tag="BJT 小訊號",
        prompt="附圖射極隨耦器：V<sub>CC</sub> = 15 V、R<sub>B</sub> = 220 kΩ、R<sub>E</sub> = 3.3 kΩ、β = 100、r<sub>o</sub> = 40 kΩ。",
        fig="bx_4",
        tip="CC：Z<sub>i</sub> = R<sub>B</sub>∥[βr<sub>e</sub>+(β+1)(R<sub>E</sub>∥r<sub>o</sub>)]、Z<sub>o</sub> = R<sub>E</sub>∥r<sub>e</sub>、A<sub>v</sub> = (β+1)(R<sub>E</sub>∥r<sub>o</sub>)/Z<sub>b</sub>。",
        qs=[
            dict(n="4.1", q="輸入阻抗 Z<sub>i</sub> 為何？", opts=["96.4 kΩ", "128.5 kΩ", "220 kΩ", "308.9 kΩ"], ans=1),
            dict(n="4.2", q="輸出阻抗 Z<sub>o</sub> 為何？", opts=["9.9 Ω", "24.8 Ω", "50 Ω", "3.3 kΩ"], ans=0),
            dict(n="4.3", q="電壓增益 A<sub>v</sub> 為何？", opts=["0.985", "0.997", "1.012", "1.640"], ans=1),
        ],
        steps=[
            dict(f=r"I_B=\frac{15-0.7}{220\text{k}+101(3.3\text{k})}=25.84\ \mu\text{A},\qquad I_E=101(25.84\ \mu\text{A})=2.61\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{2.61\ \text{mA}}=9.96\ \Omega"),
            dict(f=r"R_E'=R_E\parallel r_o=3.3\text{k}\parallel40\text{k}=3.048\ \text{k}\Omega,\qquad Z_b=\beta r_e+(\beta+1)R_E'=996+307.9\text{k}=308.9\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=220\text{k}\parallel308.9\text{k}=128.5\ \text{k}\Omega,\qquad Z_o=R_E\parallel r_e=3.3\text{k}\parallel9.96\ \Omega=9.9\ \Omega"),
            dict(f=r"A_v=\frac{(\beta+1)R_E'}{Z_b}=\frac{(101)(3.048\text{k})}{308.9\text{k}}=0.997"),
        ],
    ),
    dict(
        id="bx-5", hw=5, no="5", topic="射極穩定偏壓的小訊號（r<sub>o</sub> = 25 kΩ）", tag="BJT 小訊號",
        prompt="附圖射極穩定放大電路：V<sub>CC</sub> = 22 V、R<sub>B</sub> = 390 kΩ、R<sub>C</sub> = 2.2 kΩ、R<sub>E</sub> = 1.5 kΩ、β = 120、r<sub>o</sub> = 25 kΩ。",
        fig="bx_5",
        tip="和作業三第 5 題同型，只是把 r<sub>o</sub> 由 100 kΩ 換成 25 kΩ：先算直流與 r<sub>e</sub>，再套含 r<sub>o</sub> 的 Z<sub>b</sub>。",
        qs=[
            dict(n="5.1", q="r<sub>e</sub> 為何？", opts=["4.20 Ω", "5.77 Ω", "7.15 Ω", "9.10 Ω"], ans=1),
            dict(n="5.2", q="Z<sub>i</sub> 為何？", opts=["89.6 kΩ", "112.9 kΩ", "158.9 kΩ", "390 kΩ"], ans=1),
            dict(n="5.3", q="A<sub>v</sub> 為何？", opts=["−1.45", "−1.78", "−2.05", "−3.10"], ans=0),
        ],
        steps=[
            dict(f=r"I_B=\frac{22-0.7}{390\text{k}+121(1.5\text{k})}=37.27\ \mu\text{A},\qquad I_E=121(37.27\ \mu\text{A})=4.51\ \text{mA},\qquad r_e=\frac{26\ \text{mV}}{4.51\ \text{mA}}=5.77\ \Omega"),
            dict(f=r"Z_b=\beta r_e+\Big[(\beta+1)+\frac{R_C}{r_o}\Big]\frac{R_E}{1+(R_C+R_E)/r_o}=692.4+\frac{121.09}{1.148}(1.5\text{k})=158.9\ \text{k}\Omega"),
            dict(f=r"Z_i=R_B\parallel Z_b=390\text{k}\parallel158.9\text{k}=112.9\ \text{k}\Omega,\qquad Z_o=R_C=2.2\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{-\beta R_C/Z_b}{1+(R_C+R_E)/r_o}=\frac{-(120)(2.2\text{k})/158.9\text{k}}{1.148}=-1.45"),
        ],
    ),
    dict(
        id="bx-6", hw=5, no="6", topic="工作區判斷：主動區還是飽和區？", tag="BJT 觀念",
        prompt="附圖固定偏壓電路：V<sub>CC</sub> = 12 V、R<sub>B</sub> = 240 kΩ、R<sub>C</sub> = 4.7 kΩ、β = 100、V<sub>CE(sat)</sub> ≈ 0.2 V。",
        fig="bx_6",
        tip="先假設主動區算 I<sub>C</sub> = βI<sub>B</sub>，再檢查 V<sub>CE</sub>；或比較 I<sub>B</sub> 與 I<sub>B(sat)</sub> = I<sub>C(sat)</sub>/β。",
        qs=[
            dict(n="6.1", q="基極電流 I<sub>B</sub> 為何？", opts=["25.5 µA", "47.1 µA", "50.0 µA", "100 µA"], ans=1),
            dict(n="6.2", q="若假設主動區，I<sub>C</sub> = βI<sub>B</sub> 為何？", opts=["2.55 mA", "3.20 mA", "4.71 mA", "5.00 mA"], ans=2),
            dict(n="6.3", q="電晶體實際工作區？", opts=["主動區", "飽和區", "截止區", "反向主動區"], ans=1),
        ],
        steps=[
            dict(f=r"I_B=\frac{V_{CC}-V_{BE}}{R_B}=\frac{12-0.7}{240\text{k}}=47.1\ \mu\text{A}"),
            dict(f=r"\text{假設主動區：}I_C=\beta I_B=100(47.1\ \mu\text{A})=4.71\ \text{mA}\ \Rightarrow\ V_{CE}=12-(4.71\text{m})(4.7\text{k})=-10.1\ \text{V}\ (\text{不可能})"),
            dict(f=r"\text{飽和電流：}I_{C(sat)}=\frac{V_{CC}-V_{CE(sat)}}{R_C}\simeq\frac{12}{4.7\text{k}}=2.55\ \text{mA},\qquad I_{B(sat)}=\frac{I_{C(sat)}}{\beta}=25.5\ \mu\text{A}"),
            dict(t="I<sub>B</sub> = 47.1 µA &gt; I<sub>B(sat)</sub> = 25.5 µA → 電晶體在<b>飽和區</b>：I<sub>C</sub> ≈ 2.55 mA、V<sub>CE</sub> ≈ 0.2 V。"),
        ],
    ),
]

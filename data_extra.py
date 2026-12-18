# -*- coding: utf-8 -*-
"""加練題庫：依 115-1 教學大綱 W12–W15（FET 概述、FET 直流與交流分析）自編 10 題。

數值全部重新配過（不是課本原題），題型對齊作業四與作業三第 9、10 題。
"""
EXTRA = [
    dict(
        id="ex-1", hw=5, no="1", topic="JFET 固定偏壓：Q 點與 g<sub>m</sub>", tag="FET 直流",
        prompt="附圖 JFET 固定偏壓電路：I<sub>DSS</sub> = 9 mA、V<sub>P</sub> = −3 V，閘極偏壓為 1.5 V（V<sub>GS</sub> = −1.5 V）。",
        fig="ex_1",
        tip="固定偏壓的 V<sub>GS</sub> 由閘極電源直接決定，不必解二次式，直接代 Shockley。",
        qs=[
            dict(n="1.1", q="汲極電流 I<sub>D</sub> 為何？", opts=["1.50 mA", "2.25 mA", "3.38 mA", "4.50 mA"], ans=1),
            dict(n="1.2", q="汲極電壓 V<sub>D</sub> 為何？", opts=["15.05 V", "17.30 V", "13.20 V", "20.0 V"], ans=0),
            dict(n="1.3", q="小訊號 g<sub>m</sub> 為何？", opts=["1.5 mS", "2.25 mS", "3.0 mS", "6.0 mS"], ans=2),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.5\ \text{V}\ \Rightarrow\ I_D=I_{DSS}\Big(1-\frac{V_{GS}}{V_P}\Big)^2=9\Big(1-\frac{-1.5}{-3}\Big)^2=9(0.5)^2=2.25\ \text{mA}"),
            dict(f=r"V_D=V_{DD}-I_D R_D=20-(2.25\text{m})(2.2\text{k})=15.05\ \text{V}"),
            dict(f=r"g_{m0}=\frac{2I_{DSS}}{|V_P|}=\frac{18}{3}=6\ \text{mS},\qquad g_m=g_{m0}\Big(1-\frac{V_{GS}}{V_P}\Big)=6(1-0.5)=3\ \text{mS}"),
        ],
    ),
    dict(
        id="ex-2", hw=5, no="2", topic="JFET 自偏壓：解二次式求 Q 點", tag="FET 直流",
        prompt="附圖自偏壓電路：V<sub>DD</sub> = 24 V、R<sub>D</sub> = 2.4 kΩ、R<sub>S</sub> = 1.2 kΩ、R<sub>G</sub> = 1 MΩ、I<sub>DSS</sub> = 8 mA、V<sub>P</sub> = −4 V。",
        fig="ex_2",
        tip="自偏壓 V<sub>GS</sub> = −I<sub>D</sub>R<sub>S</sub>，二次式有兩根，取讓 V<sub>GS</sub> 落在 0 與 V<sub>P</sub> 之間的那個。",
        qs=[
            dict(n="2.1", q="I<sub>DQ</sub> 為何？", opts=["0.88 mA", "1.77 mA", "3.54 mA", "6.29 mA"], ans=1),
            dict(n="2.2", q="V<sub>GSQ</sub> 為何？", opts=["−1.06 V", "−2.12 V", "−3.00 V", "−4.00 V"], ans=1),
            dict(n="2.3", q="V<sub>DS</sub> 為何？", opts=["19.76 V", "2.12 V", "17.64 V", "21.88 V"], ans=2),
        ],
        steps=[
            dict(f=r"V_{GS}=-I_D R_S=-1.2I_D"),
            dict(f=r"I_D=8\Big(1-\frac{-1.2I_D}{-4}\Big)^2=8(1-0.3I_D)^2\ \Rightarrow\ 0.72I_D^2-5.8I_D+8=0"),
            dict(f=r"I_{DQ}=1.77\ \text{mA}\ (\text{另一根 }6.29\ \text{mA 會使 }V_{GS}<-4\ \text{V 不合}),\qquad V_{GSQ}=-1.2(1.77)=-2.12\ \text{V}"),
            dict(f=r"V_D=24-(1.77\text{m})(2.4\text{k})=19.76\ \text{V},\quad V_S=1.77\text{m}\times1.2\text{k}=2.12\ \text{V},\quad V_{DS}=17.64\ \text{V}"),
            dict(t="飽和區檢查：V<sub>DS</sub> = 17.64 V &gt; V<sub>GS</sub> − V<sub>P</sub> = −2.12 + 4 = 1.88 V ✓（主動區，Shockley 適用）。"),
        ],
    ),
    dict(
        id="ex-3", hw=5, no="3", topic="JFET 分壓器偏壓：求 V<sub>G</sub>、Q 點", tag="FET 直流",
        prompt="附圖分壓器偏壓電路：V<sub>DD</sub> = 18 V、R<sub>1</sub> = 6.8 MΩ、R<sub>2</sub> = 1 MΩ、R<sub>D</sub> = 2.7 kΩ、R<sub>S</sub> = 2.2 kΩ、I<sub>DSS</sub> = 6 mA、V<sub>P</sub> = −5 V。",
        fig="ex_3",
        tip="第一步永遠是 V<sub>G</sub> = V<sub>DD</sub>R<sub>2</sub>/(R<sub>1</sub>+R<sub>2</sub>)（I<sub>G</sub> = 0），再和 Shockley 聯立。",
        qs=[
            dict(n="3.1", q="閘極電壓 V<sub>G</sub> 為何？", opts=["1.32 V", "2.31 V", "3.16 V", "4.80 V"], ans=1),
            dict(n="3.2", q="I<sub>DQ</sub> 為何？", opts=["1.20 mA", "2.01 mA", "3.02 mA", "4.10 mA"], ans=1),
            dict(n="3.3", q="V<sub>DS</sub> 為何？", opts=["12.58 V", "4.42 V", "8.16 V", "14.35 V"], ans=2),
        ],
        steps=[
            dict(f=r"V_G=V_{DD}\frac{R_2}{R_1+R_2}=18\frac{1\text{M}}{6.8\text{M}+1\text{M}}=2.31\ \text{V}"),
            dict(f=r"V_{GS}=V_G-I_D R_S=2.31-2.2I_D\ ;\qquad I_D=6\Big(1-\frac{V_{GS}}{-5}\Big)^2"),
            dict(f=r"\text{聯立解得 }I_{DQ}\simeq2.01\ \text{mA},\quad V_{GSQ}\simeq-2.11\ \text{V}"),
            dict(f=r"V_D=18-(2.01\text{m})(2.7\text{k})=12.58\ \text{V},\quad V_S=(2.01\text{m})(2.2\text{k})=4.42\ \text{V},\quad V_{DS}=8.16\ \text{V}"),
        ],
    ),
    dict(
        id="ex-4", hw=5, no="4", topic="由 I<sub>D</sub> 反推 V<sub>GS</sub>、g<sub>m</sub>", tag="FET 公式",
        prompt="某 JFET：I<sub>DSS</sub> = 16 mA、V<sub>P</sub> = −4 V。若工作點 I<sub>D</sub> = 4 mA，求下列各值。",
        fig=None,
        tip="反推用 V<sub>GS</sub> = V<sub>P</sub>(1 − √(I<sub>D</sub>/I<sub>DSS</sub>))；g<sub>m</sub> 也可直接用 g<sub>m</sub> = 2√(I<sub>DSS</sub>I<sub>D</sub>)/|V<sub>P</sub>|。",
        qs=[
            dict(n="4.1", q="V<sub>GS</sub> 為何？", opts=["−1.0 V", "−2.0 V", "−2.8 V", "−4.0 V"], ans=1),
            dict(n="4.2", q="g<sub>m0</sub> 為何？", opts=["2 mS", "4 mS", "8 mS", "16 mS"], ans=2),
            dict(n="4.3", q="工作點的 g<sub>m</sub> 為何？", opts=["2 mS", "4 mS", "8 mS", "16 mS"], ans=1),
        ],
        steps=[
            dict(f=r"\frac{I_D}{I_{DSS}}=\frac{4}{16}=0.25\ \Rightarrow\ V_{GS}=V_P\Big(1-\sqrt{0.25}\Big)=(-4)(1-0.5)=-2\ \text{V}"),
            dict(f=r"g_{m0}=\frac{2I_{DSS}}{|V_P|}=\frac{32}{4}=8\ \text{mS}"),
            dict(f=r"g_m=g_{m0}\Big(1-\frac{V_{GS}}{V_P}\Big)=8\Big(1-\frac{-2}{-4}\Big)=4\ \text{mS}\quad(\text{也可用 }g_m=\frac{2\sqrt{I_{DSS}I_D}}{|V_P|}=\frac{2\sqrt{64}}{4}=4\ \text{mS})"),
        ],
    ),
    dict(
        id="ex-5", hw=5, no="5", topic="固定偏壓 CS 放大器（含 r<sub>d</sub>）", tag="FET 小訊號",
        prompt="附圖固定偏壓 CS 放大器：V<sub>DD</sub> = 18 V、R<sub>D</sub> = 3.3 kΩ、R<sub>G</sub> = 1 MΩ，閘極偏壓 2 V（V<sub>GS</sub> = −2 V）；I<sub>DSS</sub> = 8 mA、V<sub>P</sub> = −4 V、r<sub>d</sub> = 50 kΩ。",
        fig="ex_5",
        tip="固定偏壓 CS：Z<sub>i</sub> = R<sub>G</sub>、Z<sub>o</sub> = R<sub>D</sub>∥r<sub>d</sub>、A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)。",
        qs=[
            dict(n="5.1", q="g<sub>m</sub> 為何？", opts=["1 mS", "2 mS", "4 mS", "8 mS"], ans=1),
            dict(n="5.2", q="Z<sub>o</sub> 為何？", opts=["3.30 kΩ", "3.10 kΩ", "2.85 kΩ", "1.65 kΩ"], ans=1),
            dict(n="5.3", q="A<sub>v</sub> 為何？", opts=["−3.10", "−6.19", "+6.19", "−8.00"], ans=1),
        ],
        steps=[
            dict(f=r"g_{m0}=\frac{2(8\text{m})}{4}=4\ \text{mS},\qquad g_m=4\Big(1-\frac{-2}{-4}\Big)=4(0.5)=2\ \text{mS}"),
            dict(f=r"Z_i=R_G=1\ \text{M}\Omega"),
            dict(f=r"Z_o=R_D\parallel r_d=3.3\text{k}\parallel50\text{k}=3.10\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(R_D\parallel r_d)=-(2\ \text{mS})(3.10\ \text{k}\Omega)=-6.19"),
        ],
    ),
    dict(
        id="ex-6", hw=5, no="6", topic="自偏 CS 放大器（C<sub>S</sub> 有旁路）", tag="FET 小訊號",
        prompt="附圖自偏 CS 放大器：V<sub>DD</sub> = 16 V、R<sub>D</sub> = 2.4 kΩ、R<sub>S</sub> = 1.5 kΩ、R<sub>G</sub> = 1 MΩ、I<sub>DSS</sub> = 9 mA、V<sub>P</sub> = −3 V、r<sub>d</sub> = 40 kΩ，C<sub>S</sub> 存在。",
        fig="ex_6",
        tip="有 C<sub>S</sub>：R<sub>S</sub> 只影響直流 Q 點，交流被旁路掉 → A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)。",
        qs=[
            dict(n="6.1", q="I<sub>DQ</sub> 為何？", opts=["0.63 mA", "1.25 mA", "2.50 mA", "3.19 mA"], ans=1),
            dict(n="6.2", q="Z<sub>o</sub> 為何？", opts=["2.40 kΩ", "2.26 kΩ", "1.50 kΩ", "2.95 kΩ"], ans=1),
            dict(n="6.3", q="A<sub>v</sub> 為何？", opts=["−2.24", "−5.07", "+5.07", "−9.60"], ans=1),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.5I_D\ ;\quad I_D=9\Big(1-\frac{V_{GS}}{-3}\Big)^2=9(1-0.5I_D)^2\ \Rightarrow\ 2.25I_D^2-10I_D+9=0"),
            dict(f=r"I_{DQ}=1.25\ \text{mA},\quad V_{GSQ}=-1.88\ \text{V},\quad g_{m0}=\frac{18}{3}=6\ \text{mS},\quad g_m=6\Big(1-\frac{1.88}{3}\Big)=2.24\ \text{mS}"),
            dict(f=r"Z_i=R_G=1\ \text{M}\Omega,\qquad Z_o=R_D\parallel r_d=2.4\text{k}\parallel40\text{k}=2.26\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m(R_D\parallel r_d)=-(2.24\ \text{mS})(2.26\ \text{k}\Omega)=-5.07"),
        ],
    ),
    dict(
        id="ex-7", hw=5, no="7", topic="自偏 CS 放大器（移除 C<sub>S</sub>）", tag="FET 小訊號",
        prompt="同前一題的電路與參數，但把 C<sub>S</sub> 移除（R<sub>S</sub> 不再被旁路）。g<sub>m</sub> = 2.24 mS、r<sub>d</sub> = 40 kΩ。",
        fig="ex_7",
        tip="移除 C<sub>S</sub> → 源極退化：Z<sub>o</sub> = R<sub>D</sub>∥[r<sub>d</sub>+(1+g<sub>m</sub>r<sub>d</sub>)R<sub>S</sub>]、A<sub>v</sub> = −g<sub>m</sub>(R<sub>D</sub>∥r<sub>d</sub>)/(1+g<sub>m</sub>R<sub>S</sub>)。",
        qs=[
            dict(n="7.1", q="Z<sub>o</sub> 為何？", opts=["2.26 kΩ", "2.37 kΩ", "3.59 kΩ", "40 kΩ"], ans=1),
            dict(n="7.2", q="A<sub>v</sub> 為何？", opts=["−1.16", "−2.24", "−5.07", "+1.16"], ans=0),
            dict(n="7.3", q="Z<sub>i</sub> 與有 C<sub>S</sub> 時相比？", opts=["不變（仍為 R<sub>G</sub>）", "增加", "減少", "變成 0"], ans=0),
        ],
        steps=[
            dict(f=r"r_d+(1+g_m r_d)R_S=40\text{k}+\big(1+(2.24\text{m})(40\text{k})\big)(1.5\text{k})=40\text{k}+135.9\text{k}=175.9\ \text{k}\Omega"),
            dict(f=r"Z_o=R_D\parallel175.9\text{k}=2.4\text{k}\parallel175.9\text{k}=2.37\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{-g_m(R_D\parallel r_d)}{1+g_m R_S}=\frac{-(2.24\text{m})(2.26\text{k})}{1+(2.24\text{m})(1.5\text{k})}=\frac{-5.07}{4.36}=-1.16"),
            dict(t="Z<sub>i</sub>：JFET 閘極輸入看進去幾乎開路，Z<sub>i</sub> = R<sub>G</sub> = 1 MΩ，與 R<sub>S</sub> 有沒有旁路無關 → 不變。"),
        ],
    ),
    dict(
        id="ex-8", hw=5, no="8", topic="分壓偏壓 CS 放大器", tag="FET 小訊號",
        prompt="附圖分壓偏壓 CS 放大器（C<sub>S</sub> 旁路 R<sub>S</sub>）：V<sub>DD</sub> = 24 V、R<sub>1</sub> = 10 MΩ、R<sub>2</sub> = 1 MΩ、R<sub>D</sub> = 3.3 kΩ、R<sub>S</sub> = 2.2 kΩ、I<sub>DSS</sub> = 10 mA、V<sub>P</sub> = −4 V、r<sub>d</sub> = 25 kΩ。",
        fig="ex_8",
        tip="C<sub>S</sub> 旁路 → 交流只看 R<sub>D</sub>∥r<sub>d</sub>；Z<sub>i</sub> = R<sub>1</sub>∥R<sub>2</sub>。",
        qs=[
            dict(n="8.1", q="V<sub>G</sub> 為何？", opts=["1.09 V", "2.18 V", "3.27 V", "4.36 V"], ans=1),
            dict(n="8.2", q="g<sub>m</sub> 為何？", opts=["1.12 mS", "2.24 mS", "2.50 mS", "5.00 mS"], ans=1),
            dict(n="8.3", q="A<sub>v</sub> 為何？", opts=["−3.25", "−6.51", "+6.51", "−9.80"], ans=1),
        ],
        steps=[
            dict(f=r"V_G=24\frac{1\text{M}}{10\text{M}+1\text{M}}=2.18\ \text{V},\qquad V_{GS}=2.18-2.2I_D"),
            dict(f=r"I_D=10\Big(1-\frac{V_{GS}}{-4}\Big)^2\ \Rightarrow\ I_{DQ}\simeq2.00\ \text{mA},\quad V_{GSQ}\simeq-2.21\ \text{V}"),
            dict(f=r"g_{m0}=\frac{20}{4}=5\ \text{mS},\qquad g_m=5\Big(1-\frac{2.21}{4}\Big)=2.24\ \text{mS}"),
            dict(f=r"Z_i=R_1\parallel R_2=10\text{M}\parallel1\text{M}=0.909\ \text{M}\Omega,\qquad Z_o=R_D\parallel r_d=3.3\text{k}\parallel25\text{k}=2.92\ \text{k}\Omega"),
            dict(f=r"A_v=-g_m Z_o=-(2.24\ \text{mS})(2.92\ \text{k}\Omega)=-6.53"),
        ],
    ),
    dict(
        id="ex-9", hw=5, no="9", topic="共閘極（CG）放大器", tag="FET 小訊號",
        prompt="附圖共閘極放大器：V<sub>DD</sub> = 12 V、R<sub>D</sub> = 2.7 kΩ、R<sub>S</sub> = 1.2 kΩ、I<sub>DSS</sub> = 9 mA、V<sub>P</sub> = −3 V、r<sub>d</sub> = 30 kΩ，V<sub>i</sub> = 5 mV。",
        fig="ex_9",
        tip="共閘極：閘極接地、輸入從源極進；Z<sub>i</sub> = R<sub>S</sub>∥(r<sub>d</sub>+R<sub>D</sub>)/(1+g<sub>m</sub>r<sub>d</sub>)，A<sub>v</sub> = (1+g<sub>m</sub>r<sub>d</sub>)/(1+r<sub>d</sub>/R<sub>D</sub>)。",
        qs=[
            dict(n="9.1", q="Z<sub>i</sub> 為何？", opts=["190 Ω", "323 Ω", "441 Ω", "1.2 kΩ"], ans=1),
            dict(n="9.2", q="Z<sub>o</sub> 為何？", opts=["2.70 kΩ", "2.48 kΩ", "1.66 kΩ", "30 kΩ"], ans=1),
            dict(n="9.3", q="輸出電壓 V<sub>o</sub> 為何？", opts=["+30.6 mV", "−30.6 mV", "+6.1 mV", "+61 mV"], ans=0),
        ],
        steps=[
            dict(f=r"V_{GS}=-1.2I_D\ ;\quad I_D=9\Big(1-\frac{V_{GS}}{-3}\Big)^2=9(1-0.4I_D)^2\ \Rightarrow\ 1.44I_D^2-8.2I_D+9=0"),
            dict(f=r"I_{DQ}\simeq1.49\ \text{mA},\quad V_{GSQ}=-1.78\ \text{V},\quad g_m=6\Big(1-\frac{1.78}{3}\Big)=2.44\ \text{mS}"),
            dict(f=r"Z_i=R_S\parallel\frac{r_d+R_D}{1+g_m r_d}=1.2\text{k}\parallel\frac{30\text{k}+2.7\text{k}}{1+(2.44\text{m})(30\text{k})}=1.2\text{k}\parallel441\ \Omega=323\ \Omega"),
            dict(f=r"Z_o=R_D\parallel r_d=2.7\text{k}\parallel30\text{k}=2.48\ \text{k}\Omega"),
            dict(f=r"A_v=\frac{1+g_m r_d}{1+r_d/R_D}=\frac{1+73.2}{1+30/2.7}=\frac{74.2}{12.1}=6.12\ \Rightarrow\ V_o=A_vV_i=(6.12)(5\ \text{mV})=+30.6\ \text{mV}"),
        ],
    ),
    dict(
        id="ex-10", hw=5, no="10", topic="轉移特性四個關鍵點", tag="FET 觀念",
        prompt="JFET：I<sub>DSS</sub> = 12 mA、V<sub>P</sub> = −8 V。轉移特性 I<sub>D</sub> = I<sub>DSS</sub>(1 − V<sub>GS</sub>/V<sub>P</sub>)² 上的關鍵點要能直接寫出來。",
        fig=None,
        tip="背四個點：(0, I<sub>DSS</sub>)、（V<sub>P</sub>/2, I<sub>DSS</sub>/4）、（V<sub>P</sub>, 0），再加原點左邊的 V<sub>GS</sub> &gt; 0 會失真。",
        qs=[
            dict(n="10.1", q="V<sub>GS</sub> = V<sub>P</sub>/2 時，I<sub>D</sub> 為何？", opts=["1.5 mA", "3 mA", "6 mA", "12 mA"], ans=1),
            dict(n="10.2", q="V<sub>GS</sub> = −2 V 時，I<sub>D</sub> 為何？", opts=["3 mA", "4.5 mA", "6.75 mA", "9 mA"], ans=2),
            dict(n="10.3", q="I<sub>D</sub> = I<sub>DSS</sub>/4 時，V<sub>GS</sub> 為何？", opts=["−2 V", "−4 V", "−6 V", "−8 V"], ans=1),
        ],
        steps=[
            dict(f=r"V_{GS}=V_P/2\ \Rightarrow\ I_D=I_{DSS}(1-0.5)^2=\frac{I_{DSS}}{4}=\frac{12}{4}=3\ \text{mA}"),
            dict(f=r"V_{GS}=-2\ \text{V}\ \Rightarrow\ I_D=12\Big(1-\frac{-2}{-8}\Big)^2=12(0.75)^2=6.75\ \text{mA}"),
            dict(f=r"I_D=\frac{I_{DSS}}{4}\ \Rightarrow\ V_{GS}=V_P\Big(1-\sqrt{0.25}\Big)=\frac{V_P}{2}=-4\ \text{V}"),
        ],
    ),
]

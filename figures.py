# -*- coding: utf-8 -*-
"""Hand-built SVG schematics for the 應用電子學(一) final-exam study site.

Palette tuned for the dark "midnight / gold-leaf" theme.
"""
import re

INK = "#e9e0c9"
MUT = "#9c937c"
ACC = "#dcb66c"
ACC2 = "#e2855a"
BG = "#17150f"

DEFS = (
    "<defs>"
    '<marker id="ar" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto-start-reverse">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{INK}"/></marker>'
    '<marker id="arr" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto-start-reverse">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC}"/></marker>'
    '<marker id="arw" viewBox="0 0 10 10" refX="8.6" refY="5" markerWidth="5.2" markerHeight="5.2" orient="auto-start-reverse">'
    f'<path d="M0,0 L10,5 L0,10 z" fill="{ACC2}"/></marker>'
    "</defs>"
)


def svg(w, h, inner):
    return (f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="circuit">'
            + DEFS + inner + "</svg>")


def W(*pts, w=1.9, color=INK):
    d = " ".join(f"{p[0]:.1f},{p[1]:.1f}" for p in pts)
    return f'<polyline points="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def L(x1, y1, x2, y2, w=1.85, color=INK, dash=None):
    da = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"{da}/>'


def _rich(s, size):
    """<sub>/<sup> -> tspans (raw HTML tags inside <svg> break the parser)."""
    def sub(m):
        return (f'<tspan dy="{size*0.30:.1f}" font-size="{size*0.72:.1f}">{m.group(1)}</tspan>'
                f'<tspan dy="{-size*0.30:.1f}">')
    def sup(m):
        return (f'<tspan dy="{-size*0.34:.1f}" font-size="{size*0.72:.1f}">{m.group(1)}</tspan>'
                f'<tspan dy="{size*0.34:.1f}">')
    s = re.sub(r"<sub>(.*?)</sub>", sub, s)
    s = re.sub(r"<sup>(.*?)</sup>", sup, s)
    return s


def T(x, y, s, size=11.4, anchor="start", color=INK, weight=400, style="normal"):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" '
            f'font-weight="{weight}" font-style="{style}" '
            f'font-family="Inter,Segoe UI,Noto Sans TC,sans-serif">{_rich(s, size)}</text>')


def res_v(x, y1, y2, label=None, lx=None, anchor="start", color=INK, size=11.0, lab_dy=0):
    n, amp = 6, 4.4
    a, b = y1 + min(9, (y2 - y1) * 0.16), y2 - min(9, (y2 - y1) * 0.16)
    pts = [(x, y1), (x, a)]
    seg = (b - a) / n
    for i in range(1, n):
        pts.append((x + (amp if i % 2 else -amp), a + seg * i))
    pts.append((x, b))
    pts.append((x, y2))
    out = W(*pts, color=color)
    if label:
        out += T(lx if lx is not None else x + 9, (y1 + y2) / 2 + 4 + lab_dy, label, size, anchor, color)
    return out


def res_h(y, x1, x2, label=None, ly=None, anchor="middle", color=INK, size=11.0):
    n, amp = 6, 4.4
    a, b = x1 + min(9, (x2 - x1) * 0.16), x2 - min(9, (x2 - x1) * 0.16)
    pts = [(x1, y), (a, y)]
    seg = (b - a) / n
    for i in range(1, n):
        pts.append((a + seg * i, y + (amp if i % 2 else -amp)))
    pts.append((b, y))
    pts.append((x2, y))
    out = W(*pts, color=color)
    if label:
        out += T((x1 + x2) / 2, (ly if ly is not None else y - 10), label, size, anchor, color)
    return out


def cap_v(x, y, gap=7, pl=18, label=None, lx=None, anchor="start", color=INK, size=10, lab_dy=0):
    out = L(x - pl / 2, y, x + pl / 2, y, 3.0, color)
    out += L(x - pl / 2, y + gap, x + pl / 2, y + gap, 3.0, color)
    if label:
        out += T(lx if lx is not None else x + 13, y + gap / 2 + 4 + lab_dy, label, size, anchor, color)
    return out


def cap_h(x, y, gap=7, pl=18, label=None, ly=None, anchor="middle", color=INK, size=10):
    out = L(x, y - pl / 2, x, y + pl / 2, 3.0, color)
    out += L(x + gap, y - pl / 2, x + gap, y + pl / 2, 3.0, color)
    if label:
        out += T(x + gap / 2, (ly if ly is not None else y - 14), label, size, anchor, color)
    return out


def gnd(x, y, color=INK, up=False):
    if not up:
        out = L(x - 11, y, x + 11, y, 1.8, color)
        out += L(x - 7, y + 5, x + 7, y + 5, 1.8, color)
        out += L(x - 3, y + 10, x + 3, y + 10, 1.8, color)
    else:
        out = L(x - 11, y, x + 11, y, 1.8, color)
        out += L(x - 7, y - 5, x + 7, y - 5, 1.8, color)
        out += L(x - 3, y - 10, x + 3, y - 10, 1.8, color)
    return out


def node(x, y, color=INK, r=2.8):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>'


def term(x, y, label=None, lx=None, ly=None, anchor="middle", color=INK, size=11.0):
    out = f'<circle cx="{x}" cy="{y}" r="3.2" fill="{BG}" stroke="{color}" stroke-width="1.7"/>'
    if label:
        out += T(lx if lx is not None else x, ly if ly is not None else y - 11, label, size, anchor, color)
    return out


def arrow(x1, y1, x2, y2, color=INK, w=1.5, mk="ar"):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" '
            f'marker-end="url(#{mk})" stroke-linecap="round"/>')


def badge(x, y, lines, size=10.0, color=INK, fill="#211f16", stroke="#4a4433", anchor="start"):
    wmax = max(len(re.sub(r"<[^>]+>", "", s)) for s in lines)
    w = max(58, wmax * 5.5 + 16)
    h = 15 * len(lines) + 9
    out = (f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.0f}" height="{h:.0f}" rx="4" fill="{fill}" '
           f'stroke="{stroke}" stroke-width="1"/>')
    cx = x + w / 2 if anchor == "middle" else x + 8
    an = anchor if anchor == "middle" else "start"
    for i, s in enumerate(lines):
        out += T(cx, y + 15 + i * 15, s, size, an, color)
    return out


def batt_v(x, y, label=None, lx=None, ly=None, anchor="start", color=INK):
    """Vertical DC source: long plate at y, short plate at y+7. Returns (svg, y_end)."""
    out = L(x - 10, y, x + 10, y, 2.4, color)
    out += L(x - 5.5, y + 7, x + 5.5, y + 7, 4.0, color)
    if label:
        out += T(lx if lx is not None else x + 16, ly if ly is not None else y + 6, label, 10, anchor, color)
    return out, y + 7


def npn(cx, cy, r=19):
    bar_x = cx - 7
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.4" opacity="0.55"/>'
    out += L(bar_x, cy - 13, bar_x, cy + 13, 3.0)
    out += L(cx - 34, cy, bar_x, cy, 1.9)
    out += L(bar_x, cy - 8, cx + 11, cy - 18, 1.9)
    out += L(cx + 11, cy - 18, cx + 11, cy - 30, 1.9)
    out += L(bar_x, cy + 8, cx + 11, cy + 18, 1.9)
    out += L(cx + 11, cy + 18, cx + 11, cy + 30, 1.9)
    out += (f'<line x1="{bar_x + 3.5}" y1="{cy + 9.5}" x2="{cx + 8}" y2="{cy + 17}" stroke="{INK}" '
            f'stroke-width="1.4" marker-end="url(#ar)" stroke-linecap="round"/>')
    return out, (cx - 34, cy), (cx + 11, cy - 30), (cx + 11, cy + 30)


def jfet(cx, cy, r=24, gate_dy=9):
    """n-channel JFET: drain up, source down, gate entering from the left."""
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{INK}" stroke-width="1.4" opacity="0.5"/>'
    out += L(cx, cy - 19, cx, cy + 19, 3.0)
    out += L(cx, cy - 19, cx, cy - 34, 1.7)
    out += L(cx, cy + 19, cx, cy + 34, 1.7)
    out += L(cx - 30, cy + gate_dy, cx - 6, cy + gate_dy, 1.7)
    out += (f'<line x1="{cx - 13}" y1="{cy + gate_dy}" x2="{cx - 3.5}" y2="{cy + gate_dy}" stroke="{INK}" '
            f'stroke-width="1.5" marker-end="url(#ar)" stroke-linecap="round"/>')
    return out, (cx - 30, cy + gate_dy), (cx, cy - 34), (cx, cy + 34)


def ac_in(y, term_x=22, cap_x=40, base_x=100):
    out = term(term_x, y, "V<sub>i</sub>", term_x, y - 11)
    out += W((term_x, y), (cap_x, y))
    out += cap_h(cap_x, y)
    out += W((cap_x + 7, y), (base_x, y), (base_x, y))
    out += arrow(term_x + 6, y + 16, term_x + 40, y + 16, ACC, 1.3, "arr")
    out += T(term_x + 2, y + 32, "I<sub>i</sub>", 9.6, "start", ACC)
    out += arrow(term_x + 4, y + 52, term_x + 40, y + 52, ACC, 1.3, "arr")
    out += T(term_x + 2, y + 68, "Z<sub>i</sub>", 9.6, "start", ACC)
    return out


# ------------------------------------------------------------------ HW3 · 1  collector feedback
def fig_h3_1():
    out = ""
    cx, cy = 180, 190
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(191, 26, "16 V", 191, 15)
    out += W((191, 26), (191, 32))
    out += res_v(191, 32, 112, "3.6 kΩ", 200, "start")
    out += W((191, 112), (191, c[1]))
    out += node(191, 128)
    out += T(206, 132, "V<sub>C</sub>", 10.5, "start", ACC)
    # feedback resistor from the collector node back to the base
    out += W((191, 128), (191, 128))
    out += res_h(128, 191, 118, None)
    out += W((191, 128), (191, 128))
    # re-draw: horizontal resistor between x=186 and x=96 sitting on y=128
    out = out.replace(res_h(128, 191, 118, None), res_h(128, 186, 100, "470 kΩ", 120))
    out += W((100, 128), (56, 128), (56, 190), (b[0], 190))
    out += arrow(64, 190, 96, 190, ACC, 1.4, "arr")
    out += T(80, 180, "I<sub>B</sub>", 9.8, "middle", ACC)
    out += W(e, (e[0], 222))
    out += res_v(191, 222, 302, "0.51 kΩ", 200, "start")
    out += gnd(191, 312)
    out += arrow(176, 138, 176, 164, INK, 1.3)
    out += T(170, 156, "I<sub>C</sub>", 9.8, "end")
    out += badge(214, 196, ["β = 120"])
    return svg(300, 336, out)


# ------------------------------------------------------------------ HW3 · 2  collector-feedback divider
def fig_h3_2():
    out = ""
    cx, cy = 196, 200
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(207, 26, "30 V", 207, 15)
    out += W((207, 26), (207, 32))
    out += res_v(207, 32, 116, "6.2 kΩ", 216, "start")
    out += W((207, 116), (207, c[1]))
    out += node(207, 142)
    out += T(214, 168, "V<sub>C</sub>", 10.5, "start", ACC)
    out += W((207, 142), (250, 142))
    out += cap_h(250, 142, 7, 18, "10 µF", 132)
    out += W((257, 142), (322, 142))
    out += term(322, 142, "V<sub>o</sub>", 328, 131, "end")
    # 220 k + 470 k feedback chain to the base
    out += res_h(142, 196, 140, "220 kΩ", 133)
    out += node(132, 142)
    out += res_h(142, 132, 62, "470 kΩ", 133)
    out += W((62, 142), (62, 200), (b[0], 200))
    out += node(62, 200)
    # 5 uF from the junction to ground
    out += W((132, 142), (132, 156))
    out += cap_v(132, 156, 7, 18)
    out += W((132, 163), (132, 178))
    out += gnd(132, 178)
    out += T(146, 172, "5 µF", 9.6, "start", MUT)
    # input coupling
    out += term(24, 200, "V<sub>i</sub>", 24, 188)
    out += W((24, 200), (76, 200))
    out += cap_h(76, 200, 7, 18, "10 µF", 190)
    out += W((83, 200), (b[0], 200))
    out += W(e, (e[0], 240))
    out += node(207, 240)
    out += T(215, 260, "V<sub>E</sub>", 10.5, "start", ACC)
    out += res_v(207, 240, 316, "1.5 kΩ", 216, "start")
    out += gnd(207, 326)
    out += W((207, 240), (258, 240))
    out += cap_v(258, 240, 7, 18)
    out += T(270, 260, "5 µF", 9.6, "start", MUT)
    out += W((258, 247), (258, 286))
    out += gnd(258, 286)
    out += badge(44, 288, ["β = 100"])
    return svg(344, 344, out)


# ------------------------------------------------------------------ HW3 · 3  VB given
def fig_h3_3():
    out = ""
    cx, cy = 186, 196
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(197, 26, "18 V", 197, 15)
    out += W((197, 26), (197, 32))
    out += res_v(197, 32, 112, "2.2 kΩ", 206, "start")
    out += W((197, 112), (197, c[1]))
    out += node(197, 130)
    out += T(208, 122, "V<sub>C</sub>", 10.5, "start", ACC)
    out += res_h(130, 192, 104, "330 kΩ", 121)
    out += W((104, 130), (60, 130), (60, 196), (b[0], 196))
    out += arrow(68, 196, 100, 196, ACC, 1.4, "arr")
    out += T(84, 186, "I<sub>B</sub>", 9.8, "middle", ACC)
    out += T(56, 222, "V<sub>B</sub> = 4 V", 10.2, "start", ACC2)
    out += W(e, (e[0], 228))
    out += node(197, 228)
    out += T(188, 226, "V<sub>E</sub>", 10.2, "end", ACC)
    out += res_v(197, 228, 302, "1.2 kΩ", 206, "start")
    out += gnd(197, 312)
    out += arrow(182, 140, 182, 166, INK, 1.3)
    out += T(176, 156, "I<sub>C</sub>", 9.6, "end")
    return svg(300, 332, out)


# ------------------------------------------------------------------ HW3 · 4  emitter to -6 V, collector grounded
def fig_h3_4():
    out = ""
    cx, cy = 176, 190
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(76, 26, "6 V", 76, 15)
    out += W((76, 26), (76, 32))
    out += res_v(76, 32, 140, "330 kΩ", 85, "start")
    out += W((76, 140), (76, cy), (b[0], cy))
    out += W((c[0], c[1]), (c[0], 84))
    out += gnd(c[0], 84, INK, up=True)
    out += W(e, (e[0], 232))
    out += node(190, 232)
    out += T(200, 230, "V<sub>E</sub>", 10.5, "start", ACC)
    out += arrow(168, 250, 168, 282, ACC2, 1.4, "arw")
    out += T(160, 272, "I<sub>E</sub>", 9.8, "end", ACC2)
    out += res_v(190, 232, 300, "1.2 kΩ", 199, "start")
    out += W((190, 300), (190, 312))
    out += term(190, 312, "−6 V", 190, 328)
    out += badge(212, 182, ["β = 120"])
    return svg(300, 340, out)


def _ce_amp(vcc, rb, rc, re_, beta, ro=None, out_from="collector", cap_label="", re_split=None,
            ce_bypass=False, extra=None, hmode=False):
    """Generic common-emitter stage with Vi coupling cap; optional collector output tap."""
    raise NotImplementedError


# ------------------------------------------------------------------ HW3 · 5  emitter-stabilized + ro
def fig_h3_5():
    out = ""
    cx, cy = 190, 200
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(201, 24, "20 V", 201, 14)
    out += W((86, 24), (201, 24))
    out += node(201, 24)
    out += res_v(201, 24, 112, "2.2 kΩ", 210, "start")
    out += res_v(86, 24, 112, "390 kΩ", 77, "end")
    out += W((201, 112), (201, c[1]))
    out += W((86, 112), (86, 200))
    # input
    out += ac_in(200, 22, 44, 86)
    out += W((86, 200), (b[0], 200))
    out += node(86, 200)
    # output tap
    out += node(201, 146)
    out += W((201, 146), (244, 146))
    out += cap_h(244, 146, 7, 18)
    out += W((251, 146), (326, 146))
    out += term(326, 146, "V<sub>o</sub>", 332, 135, "end")
    out += arrow(316, 168, 280, 168, ACC, 1.3, "arr")
    out += T(318, 186, "Z<sub>o</sub>", 9.6, "start", ACC)
    # emitter
    out += W(e, (201, 232))
    out += res_v(201, 232, 322, "1.2 kΩ", 210, "start")
    out += gnd(201, 332)
    out += badge(240, 196, ["β = 140", "r<sub>o</sub> = 100 kΩ"])
    return svg(348, 350, out)


# ------------------------------------------------------------------ HW3 · 6  emitter-stabilized, split RE + CE
def fig_h3_6():
    out = ""
    cx, cy = 190, 186
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(201, 22, "22 V", 201, 12)
    out += W((86, 22), (201, 22))
    out += node(201, 22)
    out += res_v(201, 22, 108, "5.6 kΩ", 210, "start")
    out += res_v(86, 22, 108, "330 kΩ", 77, "end")
    out += W((201, 108), (201, c[1]))
    out += W((86, 108), (86, 186))
    out += ac_in(186, 22, 44, 86)
    out += W((86, 186), (b[0], 186))
    out += node(86, 186)
    out += node(201, 136)
    out += W((201, 136), (244, 136))
    out += cap_h(244, 136, 7, 18)
    out += W((251, 136), (326, 136))
    out += term(326, 136, "V<sub>o</sub>", 332, 125, "end")
    out += W(e, (201, 216))
    out += res_v(201, 216, 286, "1.2 kΩ", 210, "start")
    out += node(201, 292)
    out += res_v(201, 296, 356, "0.47 kΩ", 210, "start")
    out += gnd(201, 366)
    out += W((201, 292), (252, 292))
    out += cap_v(252, 292, 7, 18)
    out += T(266, 302, "C<sub>E</sub>", 9.6, "start", MUT)
    out += W((252, 299), (252, 340))
    out += gnd(252, 340)
    out += badge(240, 186, ["β = 80", "r<sub>o</sub> = 40 kΩ"])
    return svg(348, 384, out)


# ------------------------------------------------------------------ HW3 · 7  emitter follower
def fig_h3_7():
    out = ""
    cx, cy = 176, 180
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(187, 22, "16 V", 187, 12)
    out += W((92, 22), (187, 22))
    out += node(187, 22)
    out += res_v(92, 22, 112, "270 kΩ", 83, "end")
    out += W((187, 22), (187, c[1]))
    out += W((92, 112), (92, 180))
    out += ac_in(180, 22, 42, 92)
    out += W((92, 180), (b[0], 180))
    out += node(92, 180)
    out += W(e, (187, 218))
    out += node(187, 218)
    out += res_v(187, 218, 302, "2.7 kΩ", 196, "start")
    out += gnd(187, 312)
    out += W((187, 218), (270, 218))
    out += cap_h(270, 218, 7, 18)
    out += W((277, 218), (322, 218))
    out += term(322, 218, "V<sub>o</sub>", 328, 207, "end")
    out += arrow(316, 240, 276, 240, ACC, 1.3, "arr")
    out += T(318, 258, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += badge(232, 262, ["β = 110", "r<sub>o</sub> = 50 kΩ"])
    return svg(340, 336, out)


# ------------------------------------------------------------------ HW3 · 8  emitter follower, -8 V rail
def fig_h3_8():
    out = ""
    cx, cy = 176, 170
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(187, 22, "12 V", 187, 12)
    out += W((187, 22), (187, c[1]))
    out += res_v(96, 170, 262, "390 kΩ", 104, "start")
    out += W((96, 170), (b[0], 170))
    out += node(96, 170)
    out += W((96, 262), (96, 272))
    out += gnd(96, 272)
    out += ac_in(170, 20, 40, 96)
    out += W(e, (187, 214))
    out += node(187, 214)
    out += arrow(166, 224, 166, 254, ACC2, 1.4, "arw")
    out += T(158, 244, "I<sub>o</sub>", 9.6, "end", ACC2)
    out += res_v(187, 214, 306, "5.6 kΩ", 196, "start")
    out += W((187, 306), (187, 322))
    out += term(187, 322, "−8 V", 187, 337)
    out += W((187, 214), (250, 214))
    out += cap_h(250, 214, 7, 18)
    out += W((257, 214), (330, 214))
    out += term(330, 214, "V<sub>o</sub>", 336, 203, "end")
    out += arrow(322, 238, 282, 238, ACC, 1.3, "arr")
    out += T(324, 256, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += badge(226, 108, ["β = 120", "r<sub>o</sub> = 40 kΩ"])
    return svg(344, 350, out)


# ------------------------------------------------------------------ JFET fixed-bias CS amp (HW3·10 / HW4·6)
def fig_fixed_cs(vdd, rd, rg, vgg, badge_lines, cap_in_label="", src_label=None):
    out = ""
    cx, cy = 180, 176
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(180, 22, vdd, 180, 12)
    out += res_v(180, 22, 100, rd, 189, "start")
    out += W((180, 100), (180, d[1]))
    out += node(180, 112)
    out += W((180, 112), (244, 112))
    out += cap_h(244, 112, 7, 18)
    out += W((251, 112), (326, 112))
    out += term(326, 112, "V<sub>o</sub>", 332, 101, "end")
    out += arrow(318, 132, 280, 132, ACC, 1.3, "arr")
    out += T(320, 148, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(s, (180, 214))
    out += gnd(180, 214)
    # gate network
    out += W(g, (64, g[1]))
    out += node(64, g[1])
    out += ac_in(g[1], 18, 34, 64)
    out += res_v(64, g[1], g[1] + 62, rg, 73, "start")
    out += W((64, g[1] + 62), (64, g[1] + 76))
    by, _ = batt_v(64, g[1] + 76, vgg, 76, g[1] + 84)
    out += by
    out += T(56, g[1] + 72, "−", 11, "end")
    out += T(56, g[1] + 92, "+", 11, "end")
    out += W((64, g[1] + 83), (64, g[1] + 96))
    out += gnd(64, g[1] + 96)
    out += badge(216, 176, badge_lines)
    return svg(344, 306, out)


def fig_h3_10():
    return fig_fixed_cs("18 V", "1.8 kΩ", "1 MΩ", "1.5 V",
                        ["I<sub>DSS</sub> = 12 mA", "V<sub>P</sub> = −6 V", "y<sub>os</sub> = 40 µS"])


def fig_h4_6():
    return fig_fixed_cs("18 V", "1.8 kΩ", "1 MΩ", "1.5 V",
                        ["I<sub>DSS</sub> = 10 mA", "V<sub>P</sub> = −4 V", "r<sub>d</sub> = 40 kΩ"])


# ------------------------------------------------------------------ HW3 · 9  JFET fixed bias, VD measured
def fig_h3_9():
    out = ""
    cx, cy = 152, 156
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(152, 22, "14 V", 152, 12)
    out += res_v(152, 22, 84, "1.6 kΩ", 161, "start")
    out += W((152, 84), (152, d[1]))
    out += node(152, 98)
    out += W((152, 98), (196, 98))
    out += term(196, 98, "V<sub>D</sub> = 9 V", 200, 86, "middle")
    out += arrow(132, 42, 132, 74, ACC2, 1.4, "arw")
    out += T(124, 60, "I<sub>D</sub>", 9.8, "end", ACC2)
    out += W(s, (152, 244))
    out += gnd(152, 244)
    # gate: resistor to VGG battery (value unknown -> we solve for it)
    out += W(g, (44, g[1]))
    out += res_v(44, g[1], g[1] + 74, None)
    out += W((44, g[1] + 74), (44, g[1] + 86))
    by, _ = batt_v(44, g[1] + 86, "V<sub>GG</sub>", 62, g[1] + 94)
    out += by
    out += W((44, g[1] + 93), (44, g[1] + 108))
    out += gnd(44, g[1] + 108)
    out += badge(198, 128, ["I<sub>DSS</sub> = 8 mA", "V<sub>P</sub> = −4 V"])
    return svg(310, 330, out)


# ------------------------------------------------------------------ HW4 · 1  JFET with VGG = 4 V (gate negative)
def fig_h4_1():
    out = ""
    cx, cy = 166, 160
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(166, 22, "18 V", 166, 12)
    out += res_v(166, 22, 84, "2 kΩ", 175, "start")
    out += W((166, 84), (166, d[1]))
    out += node(166, 98)
    out += W((166, 98), (212, 98))
    out += term(212, 98, "V<sub>D</sub>", 218, 86, "middle")
    out += W(s, (166, 244))
    out += gnd(166, 244)
    out += W(g, (58, g[1]))
    out += res_v(58, g[1], g[1] + 74, "2 MΩ", 49, "end")
    out += W((58, g[1] + 74), (58, g[1] + 86))
    by, _ = batt_v(58, g[1] + 86, "4 V", 74, g[1] + 94)
    out += by
    out += T(48, g[1] + 84, "−", 11, "end")
    out += T(48, g[1] + 104, "+", 11, "end")
    out += W((58, g[1] + 93), (58, g[1] + 108))
    out += gnd(58, g[1] + 108)
    out += badge(190, 138, ["I<sub>DSS</sub> = 8 mA", "V<sub>P</sub> = −4 V"])
    return svg(310, 320, out)


# ------------------------------------------------------------------ HW4 · 2 / 3  self-bias
def fig_self_bias(vdd, rd, rs, rg, badge_lines, canvas_w=304):
    out = ""
    cx, cy = 176, 166
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(176, 22, vdd, 176, 12)
    out += res_v(176, 22, 86, rd, 185, "start")
    out += arrow(158, 44, 158, 76, ACC2, 1.4, "arw")
    out += T(150, 62, "I<sub>DQ</sub>", 9.8, "end", ACC2)
    out += W((176, 86), (176, d[1]))
    out += W(s, (176, 210))
    out += res_v(176, 210, 292, rs, 185, "start")
    out += gnd(176, 292)
    out += W(g, (66, g[1]))
    out += res_v(66, g[1], g[1] + 92, rg, 57, "end")
    out += gnd(66, g[1] + 92)
    out += T(112, g[1] + 26, "V<sub>GSQ</sub>", 9.6, "end", MUT)
    out += badge(206, 124, badge_lines)
    return svg(canvas_w, 330, out)


def fig_h4_2():
    return fig_self_bias("18 V", "1.5 kΩ", "750 Ω", "1 MΩ", ["I<sub>DSS</sub> = 10 mA", "V<sub>P</sub> = −4 V"])


def fig_h4_3():
    return fig_self_bias("12 V", "2.2 kΩ", "1.6 kΩ", "1 MΩ", ["I<sub>DSS</sub> = 6 mA", "V<sub>P</sub> = −6 V"])


# ------------------------------------------------------------------ HW4 · 4  voltage divider
def fig_h4_4():
    out = ""
    cx, cy = 206, 186
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(206, 22, "20 V", 206, 12)
    out += W((98, 22), (206, 22))
    out += node(206, 22)
    out += res_v(206, 22, 106, "2.2 kΩ", 215, "start")
    out += res_v(98, 22, 106, "910 kΩ", 89, "end")
    out += arrow(188, 44, 188, 76, ACC2, 1.4, "arw")
    out += T(180, 62, "I<sub>DQ</sub>", 9.8, "end", ACC2)
    out += W((206, 106), (206, d[1]))
    out += W((98, 106), (98, 195))
    out += node(98, 195)
    out += W((98, 195), g)
    out += T(90, 187, "V<sub>G</sub>", 10, "end", ACC)
    out += res_v(98, 195, 288, "110 kΩ", 89, "end")
    out += gnd(98, 300)
    out += W(s, (206, 222))
    out += res_v(206, 222, 304, "1.1 kΩ", 215, "start")
    out += gnd(206, 304)
    out += badge(234, 152, ["I<sub>DSS</sub> = 10 mA", "V<sub>P</sub> = −3.5 V"])
    return svg(330, 344, out)


# ------------------------------------------------------------------ HW4 · 5  RS returned to -4 V
def fig_h4_5():
    out = ""
    cx, cy = 172, 162
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(172, 22, "16 V", 172, 12)
    out += res_v(172, 22, 86, "2.2 kΩ", 181, "start")
    out += arrow(154, 44, 154, 76, ACC2, 1.4, "arw")
    out += T(146, 62, "I<sub>DQ</sub>", 9.8, "end", ACC2)
    out += W((172, 86), (172, d[1]))
    out += W(s, (172, 206))
    out += res_v(172, 206, 300, "2.2 kΩ", 181, "start")
    out += W((172, 300), (172, 314))
    out += term(172, 314, "−4 V", 172, 328)
    out += W(g, (58, g[1]))
    out += gnd(58, g[1])
    out += T(110, g[1] + 26, "V<sub>GSQ</sub>", 9.6, "end", MUT)
    out += badge(202, 120, ["I<sub>DSS</sub> = 6 mA", "V<sub>P</sub> = −6 V"])
    return svg(300, 340, out)


# ------------------------------------------------------------------ HW4 · 7  CS with bypassed RS
def fig_h4_7():
    out = ""
    cx, cy = 180, 168
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(180, 22, "+12 V", 180, 12)
    out += res_v(180, 22, 88, "3.3 kΩ", 189, "start")
    out += W((180, 88), (180, d[1]))
    out += node(180, 112)
    out += W((180, 112), (246, 112))
    out += cap_h(246, 112, 7, 18)
    out += W((253, 112), (330, 112))
    out += term(330, 112, "V<sub>o</sub>", 336, 101, "end")
    out += arrow(322, 132, 284, 132, ACC, 1.3, "arr")
    out += T(324, 148, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(g, (76, g[1]))
    out += node(76, g[1])
    out += ac_in(g[1], 18, 38, 76)
    out += res_v(76, g[1], g[1] + 80, "10 MΩ", 67, "end")
    out += gnd(76, g[1] + 80)
    out += W(s, (180, 214))
    out += node(180, 214)
    out += res_v(180, 214, 288, "1.1 kΩ", 189, "start")
    out += gnd(180, 288)
    out += W((180, 214), (238, 214))
    out += cap_v(238, 214, 7, 18)
    out += T(250, 234, "20 µF", 9.6, "start", MUT)
    out += W((238, 221), (238, 262))
    out += gnd(238, 262)
    out += badge(246, 178, ["y<sub>fs</sub> = 3000 µS", "y<sub>os</sub> = 50 µS"])
    return svg(386, 318, out)


# ------------------------------------------------------------------ HW4 · 8 / 9  voltage divider + RS//CS
def fig_h4_8():
    out = ""
    cx, cy = 214, 186
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(214, 22, "+20 V", 214, 12)
    out += W((104, 22), (214, 22))
    out += node(214, 22)
    out += res_v(214, 22, 108, "2 kΩ", 223, "start")
    out += res_v(104, 22, 108, "82 MΩ", 95, "end")
    out += W((214, 108), (214, d[1]))
    out += node(214, 128)
    out += W((214, 128), (256, 128))
    out += cap_h(256, 128, 7, 18)
    out += W((263, 128), (338, 128))
    out += term(338, 128, "V<sub>o</sub>", 344, 117, "end")
    out += arrow(330, 150, 292, 150, ACC, 1.3, "arr")
    out += T(332, 166, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W((104, 108), (104, 195))
    out += node(104, 195)
    out += W((104, 195), g)
    out += ac_in(195, 20, 44, 104)
    out += res_v(104, 195, 300, "11 MΩ", 95, "end")
    out += gnd(104, 300)
    out += W(s, (214, 220))
    out += node(214, 220)
    out += res_v(214, 220, 292, "610 Ω", 223, "start")
    out += gnd(214, 292)
    out += W((214, 220), (262, 220))
    out += cap_v(262, 220, 7, 18)
    out += T(274, 240, "C<sub>S</sub>", 9.6, "start", MUT)
    out += W((262, 227), (262, 266))
    out += gnd(262, 266)
    out += badge(262, 36, ["I<sub>DSS</sub> = 12 mA", "V<sub>P</sub> = −3 V", "r<sub>d</sub> = 100 kΩ"])
    return svg(372, 336, out)


# ------------------------------------------------------------------ HW4 · 10  common-gate
def fig_h4_10():
    out = ""
    cx, cy = 190, 152
    o, g, d, s = jfet(cx, cy)
    out += o
    out += term(190, 22, "+15 V", 190, 12)
    out += res_v(190, 22, 82, "3.3 kΩ", 199, "start")
    out += W((190, 82), (190, d[1]))
    out += node(190, 100)
    out += W((190, 100), (240, 100))
    out += cap_h(240, 100, 7, 18)
    out += W((247, 100), (322, 100))
    out += term(322, 100, "V<sub>o</sub>", 328, 89, "end")
    out += arrow(314, 120, 274, 120, ACC, 1.3, "arr")
    out += T(316, 136, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(g, (110, g[1]), (110, g[1] + 8))
    out += gnd(110, g[1] + 8)
    out += W(s, (190, 210))
    out += node(190, 210)
    out += res_v(190, 210, 288, "1.5 kΩ", 199, "start")
    out += gnd(190, 288)
    out += term(20, 210, "V<sub>i</sub>", 20, 198)
    out += W((20, 210), (50, 210))
    out += cap_h(50, 210, 7, 18)
    out += W((57, 210), (190, 210))
    out += arrow(24, 226, 60, 226, ACC, 1.3, "arr")
    out += T(20, 242, "Z<sub>i</sub>", 9.6, "start", ACC)
    out += badge(230, 160, ["I<sub>DSS</sub> = 8 mA", "V<sub>P</sub> = −2.8 V", "r<sub>d</sub> = 40 kΩ"])
    return svg(344, 314, out)


# ====================================================================== 加練題用（可調參數版）
def fig_div_dc(vdd, r1, r2, rd, rs, badge_lines):
    """分壓器偏壓（僅直流）：VDD, R1, R2, RD, RS"""
    out = ""
    o, g, d, s_ = jfet(206, 186)
    out += o
    out += term(206, 22, vdd, 206, 12)
    out += W((98, 22), (206, 22))
    out += node(206, 22)
    out += res_v(206, 22, 106, rd, 215, "start")
    out += res_v(98, 22, 106, r1, 89, "end")
    out += arrow(188, 44, 188, 76, ACC2, 1.4, "arw")
    out += T(180, 62, "I<sub>DQ</sub>", 9.8, "end", ACC2)
    out += W((206, 106), (206, d[1]))
    out += W((98, 106), (98, 180))
    out += node(98, 180)
    out += W((98, 180), (g[0], 180), g)
    out += T(90, 172, "V<sub>G</sub>", 10, "end", ACC)
    out += res_v(98, 180, 288, r2, 89, "end")
    out += gnd(98, 300)
    out += W(s_, (206, 222))
    out += res_v(206, 222, 304, rs, 215, "start")
    out += gnd(206, 304)
    out += badge(234, 152, badge_lines)
    return svg(334, 330, out)


def fig_cs_bypass(vdd, rd, rg, rs, badge_lines, cs="20 µF", show_cs=True, vout_label="V<sub>o</sub>"):
    """自偏壓 CS 放大器：VDD, RD, RG, RS（可選 C_S 旁路）"""
    out = ""
    o, g, d, s_ = jfet(180, 168)
    out += o
    out += term(180, 22, vdd, 180, 12)
    out += res_v(180, 22, 88, rd, 189, "start")
    out += W((180, 88), (180, d[1]))
    out += node(180, 112)
    out += W((180, 112), (246, 112))
    out += cap_h(246, 112, 7, 18)
    out += W((253, 112), (330, 112))
    out += term(330, 112, vout_label, 336, 101, "end")
    out += arrow(322, 132, 284, 132, ACC, 1.3, "arr")
    out += T(324, 148, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(g, (76, g[1]))
    out += node(76, g[1])
    out += ac_in(g[1], 18, 38, 76)
    out += res_v(76, g[1], g[1] + 80, rg, 67, "end")
    out += gnd(76, g[1] + 80)
    out += W(s_, (180, 214))
    out += node(180, 214)
    out += res_v(180, 214, 288, rs, 189, "start")
    out += gnd(180, 288)
    if show_cs:
        out += W((180, 214), (238, 214))
        out += cap_v(238, 214, 7, 18)
        out += T(250, 222, cs, 9.6, "start", MUT)
        out += W((238, 221), (238, 262))
        out += gnd(238, 262)
    out += badge(212, 262 if not show_cs else 262, badge_lines)
    return svg(344, 318, out)


def fig_cs_div(vdd, r1, r2, rd, rs, badge_lines, cs=True):
    """分壓偏壓 CS 放大器：VDD, R1, R2, RD, RS（可選 C_S）"""
    out = ""
    o, g, d, s_ = jfet(214, 186)
    out += o
    out += term(214, 22, vdd, 214, 12)
    out += W((104, 22), (214, 22))
    out += node(214, 22)
    out += res_v(214, 22, 108, rd, 223, "start")
    out += res_v(104, 22, 108, r1, 95, "end")
    out += W((214, 108), (214, d[1]))
    out += node(214, 128)
    out += W((214, 128), (256, 128))
    out += cap_h(256, 128, 7, 18)
    out += W((263, 128), (338, 128))
    out += term(338, 128, "V<sub>o</sub>", 344, 117, "end")
    out += arrow(330, 150, 292, 150, ACC, 1.3, "arr")
    out += T(332, 166, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W((104, 108), (104, 195))
    out += node(104, 195)
    out += W((104, 195), g)
    out += ac_in(195, 20, 44, 104)
    out += res_v(104, 195, 300, r2, 95, "end")
    out += gnd(104, 300)
    out += W(s_, (214, 220))
    out += node(214, 220)
    out += res_v(214, 220, 292, rs, 223, "start")
    out += gnd(214, 292)
    if cs:
        out += W((214, 220), (262, 220))
        out += cap_v(262, 220, 7, 18)
        out += T(274, 228, "C<sub>S</sub>", 9.6, "start", MUT)
        out += W((262, 227), (262, 266))
        out += gnd(262, 266)
    out += badge(262, 36, badge_lines)
    return svg(372, 336, out)


def fig_cg(vdd, rd, rs, badge_lines, vi_label="V<sub>i</sub>"):
    """共閘極放大器：VDD, RD, RS"""
    out = ""
    o, g, d, s_ = jfet(190, 152)
    out += o
    out += term(190, 22, vdd, 190, 12)
    out += res_v(190, 22, 82, rd, 199, "start")
    out += W((190, 82), (190, d[1]))
    out += node(190, 100)
    out += W((190, 100), (240, 100))
    out += cap_h(240, 100, 7, 18)
    out += W((247, 100), (322, 100))
    out += term(322, 100, "V<sub>o</sub>", 328, 89, "end")
    out += arrow(314, 120, 274, 120, ACC, 1.3, "arr")
    out += T(316, 136, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(g, (110, g[1]), (110, g[1] + 8))
    out += gnd(110, g[1] + 8)
    out += W(s_, (190, 210))
    out += node(190, 210)
    out += res_v(190, 210, 288, rs, 199, "start")
    out += gnd(190, 288)
    out += term(20, 210, vi_label, 20, 198)
    out += W((20, 210), (50, 210))
    out += cap_h(50, 210, 7, 18)
    out += W((57, 210), (190, 210))
    out += arrow(24, 226, 60, 226, ACC, 1.3, "arr")
    out += T(20, 242, "Z<sub>i</sub>", 9.6, "start", ACC)
    out += badge(230, 160, badge_lines)
    return svg(348, 314, out)

# ====================================================================== 加練（BJT）用（可調參數版）
def fig_bjt_feedback(vcc, rc, rb, re, badge_lines):
    """集極回授偏壓（DC）"""
    out = ""
    o, b, c, e = npn(180, 190)
    out += o
    out += term(191, 26, vcc, 191, 15)
    out += res_v(191, 26, 112, rc, 200, "start")
    out += W((191, 112), (191, c[1]))
    out += node(191, 128)
    out += T(206, 132, "V<sub>C</sub>", 10.5, "start", ACC)
    out += res_h(128, 186, 100, rb, 120)
    out += W((100, 128), (56, 128), (56, 190), (b[0], 190))
    out += arrow(64, 190, 96, 190, ACC, 1.4, "arr")
    out += T(80, 180, "I<sub>B</sub>", 9.8, "middle", ACC)
    out += W(e, (e[0], 222))
    out += res_v(191, 222, 302, re, 200, "start")
    out += gnd(191, 312)
    out += badge(214, 196, badge_lines)
    return svg(300, 336, out)


def fig_bjt_divider(vcc, r1, r2, rc, re, badge_lines):
    """分壓器偏壓（DC）"""
    out = ""
    cx, cy = 186, 194
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(197, 24, vcc, 197, 14)
    out += W((100, 24), (197, 24))
    out += node(197, 24)
    out += res_v(197, 24, 114, rc, 206, "start")
    out += res_v(100, 24, 114, r1, 91, "end")
    out += W((197, 114), (197, c[1]))
    out += W((100, 114), (100, 194))
    out += node(100, 194)
    out += W((100, 194), (b[0], 194))
    out += T(90, 186, "V<sub>B</sub>", 10, "end", ACC)
    out += res_v(100, 194, 304, r2, 91, "end")
    out += gnd(100, 304)
    out += arrow(181, 122, 181, 148, INK, 1.3)
    out += T(175, 138, "I<sub>C</sub>", 9.6, "end")
    out += W(e, (e[0], 224))
    out += res_v(197, 224, 304, re, 206, "start")
    out += gnd(197, 304)
    out += badge(218, 176, badge_lines)
    return svg(330, 330, out)


def fig_ce_amp(vcc, rb, rc, re, badge_lines, bypass=False, show_re=True):
    """射極穩定 CE 放大器（可選 C_E 旁路）"""
    out = ""
    cx, cy = 190, 186
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(201, 22, vcc, 201, 12)
    out += W((86, 22), (201, 22))
    out += node(201, 22)
    out += res_v(201, 22, 112, rc, 210, "start")
    out += res_v(86, 22, 112, rb, 77, "end")
    out += W((201, 112), (201, c[1]))
    out += W((86, 112), (86, 186))
    out += ac_in(186, 22, 44, 86)
    out += W((86, 186), (b[0], 186))
    out += node(86, 186)
    out += node(201, 138)
    out += W((201, 138), (246, 138))
    out += cap_h(246, 138, 7, 18)
    out += W((253, 138), (330, 138))
    out += term(330, 138, "V<sub>o</sub>", 336, 127, "end")
    out += arrow(322, 160, 284, 160, ACC, 1.3, "arr")
    out += T(324, 176, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += W(e, (201, 218))
    out += node(201, 218)
    out += res_v(201, 218, 300, re, 210, "start")
    out += gnd(201, 300)
    if bypass:
        out += W((201, 218), (256, 218))
        out += cap_v(256, 218, 7, 18)
        out += T(268, 226, "C<sub>E</sub>", 9.6, "start", MUT)
        out += W((256, 225), (256, 262))
        out += gnd(256, 262)
    out += badge(242, 150, badge_lines)
    return svg(352, 326, out)


def fig_cc_amp(vcc, rb, re, badge_lines):
    """射極隨耦器（CC）"""
    out = ""
    cx, cy = 176, 182
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(187, 22, vcc, 187, 12)
    out += W((92, 22), (187, 22))
    out += node(187, 22)
    out += res_v(92, 22, 118, rb, 83, "end")
    out += W((187, 22), (187, c[1]))
    out += W((92, 118), (92, 182))
    out += ac_in(182, 22, 42, 92)
    out += W((92, 182), (b[0], 182))
    out += node(92, 182)
    out += W(e, (187, 220))
    out += node(187, 220)
    out += res_v(187, 220, 302, re, 196, "start")
    out += gnd(187, 302)
    out += W((187, 220), (268, 220))
    out += cap_h(268, 220, 7, 18)
    out += W((275, 220), (330, 220))
    out += term(330, 220, "V<sub>o</sub>", 336, 209, "end")
    out += arrow(322, 242, 282, 242, ACC, 1.3, "arr")
    out += T(324, 258, "Z<sub>o</sub>", 9.6, "start", ACC)
    out += badge(214, 150, badge_lines)
    return svg(350, 320, out)


def fig_bjt_fixed(vcc, rb, rc, badge_lines):
    """固定偏壓 CE（無 R_E）"""
    out = ""
    cx, cy = 176, 182
    o, b, c, e = npn(cx, cy)
    out += o
    out += term(187, 22, vcc, 187, 12)
    out += W((90, 22), (187, 22))
    out += node(187, 22)
    out += res_v(187, 22, 116, rc, 196, "start")
    out += res_v(90, 22, 116, rb, 81, "end")
    out += W((187, 116), (187, c[1]))
    out += W((90, 116), (90, cy), (b[0], cy))
    out += W(e, (e[0], 252))
    out += gnd(e[0], 252)
    out += badge(212, 160, badge_lines)
    return svg(300, 300, out)





FIGS = {
    "h3_1": fig_h3_1, "h3_2": fig_h3_2, "h3_3": fig_h3_3, "h3_4": fig_h3_4, "h3_5": fig_h3_5,
    "h3_6": fig_h3_6, "h3_7": fig_h3_7, "h3_8": fig_h3_8, "h3_9": fig_h3_9, "h3_10": fig_h3_10,
    "h4_1": fig_h4_1, "h4_2": fig_h4_2, "h4_3": fig_h4_3, "h4_4": fig_h4_4, "h4_5": fig_h4_5,
    "h4_6": fig_h4_6, "h4_7": fig_h4_7, "h4_8": fig_h4_8, "h4_9": fig_h4_8, "h4_10": fig_h4_10,
}

EXTRA_FIGS = {
    "ex_1": lambda: fig_fixed_cs("20 V", "2.2 kΩ", "2 MΩ", "1.5 V",
                                 ["I<sub>DSS</sub> = 9 mA", "V<sub>P</sub> = −3 V"]),
    "ex_2": lambda: fig_self_bias("24 V", "2.4 kΩ", "1.2 kΩ", "1 MΩ",
                                  ["I<sub>DSS</sub> = 8 mA", "V<sub>P</sub> = −4 V"]),
    "ex_3": lambda: fig_div_dc("18 V", "6.8 MΩ", "1 MΩ", "2.7 kΩ", "2.2 kΩ",
                               ["I<sub>DSS</sub> = 6 mA", "V<sub>P</sub> = −5 V"]),
    "ex_5": lambda: fig_fixed_cs("18 V", "3.3 kΩ", "1 MΩ", "2 V",
                                 ["I<sub>DSS</sub> = 8 mA", "V<sub>P</sub> = −4 V", "r<sub>d</sub> = 50 kΩ"]),
    "ex_6": lambda: fig_cs_bypass("16 V", "2.4 kΩ", "1 MΩ", "1.5 kΩ",
                                  ["I<sub>DSS</sub> = 9 mA", "V<sub>P</sub> = −3 V", "r<sub>d</sub> = 40 kΩ"]),
    "ex_7": lambda: fig_cs_bypass("16 V", "2.4 kΩ", "1 MΩ", "1.5 kΩ",
                                  ["I<sub>DSS</sub> = 9 mA", "V<sub>P</sub> = −3 V", "r<sub>d</sub> = 40 kΩ"],
                                  show_cs=False),
    "ex_8": lambda: fig_cs_div("24 V", "10 MΩ", "1 MΩ", "3.3 kΩ", "2.2 kΩ",
                               ["I<sub>DSS</sub> = 10 mA", "V<sub>P</sub> = −4 V", "r<sub>d</sub> = 25 kΩ"]),
    "ex_9": lambda: fig_cg("12 V", "2.7 kΩ", "1.2 kΩ",
                           ["I<sub>DSS</sub> = 9 mA", "V<sub>P</sub> = −3 V", "r<sub>d</sub> = 30 kΩ"]),
}
FIGS.update(EXTRA_FIGS)


EXTRA_FIGS.update({
    "bx_1": lambda: fig_bjt_feedback("24 V", "4.7 kΩ", "680 kΩ", "0.68 kΩ", ["β = 150"]),
    "bx_2": lambda: fig_bjt_divider("18 V", "47 kΩ", "10 kΩ", "2.2 kΩ", "1.2 kΩ", ["β = 120"]),
    "bx_3": lambda: fig_ce_amp("24 V", "470 kΩ", "2.7 kΩ", "1.5 kΩ", ["β = 150", "r<sub>o</sub> = 50 kΩ"]),
    "bx_4": lambda: fig_cc_amp("15 V", "220 kΩ", "3.3 kΩ", ["β = 100", "r<sub>o</sub> = 40 kΩ"]),
    "bx_5": lambda: fig_ce_amp("22 V", "390 kΩ", "2.2 kΩ", "1.5 kΩ", ["β = 120", "r<sub>o</sub> = 25 kΩ"]),
    "bx_6": lambda: fig_bjt_fixed("12 V", "240 kΩ", "4.7 kΩ", ["β = 100"]),
})
FIGS.update(EXTRA_FIGS)

if __name__ == "__main__":
    import os
    cells = []
    for k, f in FIGS.items():
        cells.append(f'<div class="c"><div class="n">{k}</div>{f()}</div>')
    html = ('<!doctype html><meta charset="utf-8"><style>body{background:#101208;margin:0;font-family:monospace}'
            '.c{display:inline-block;width:470px;margin:8px;border:1px solid #3a3524;vertical-align:top;background:#14160d}'
            '.c svg{width:460px !important;height:auto !important;max-width:none !important;display:block;margin:0 auto}'
            '.n{color:#c9a961;font-size:12px;padding:3px 6px;border-bottom:1px solid #2a2718}</style><body>'
            + "".join(cells) + "</body>")
    open(os.path.join(os.path.dirname(__file__), "figs", "review.html"), "w", encoding="utf-8").write(html)
    print("wrote figs/review.html")

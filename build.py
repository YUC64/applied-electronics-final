# -*- coding: utf-8 -*-
"""Build index.html for the 應用電子學(一) final-exam study site."""
import html
import json
import os
import re
import sys

import data
import data_extra
import data_extra_bjt
import figures as F

HERE = os.path.dirname(os.path.abspath(__file__))

# 作業三／四 原題電路圖（直接由老師 PDF 擷取，標籤與代號原樣保留）
PDF_FIG = {
    "h3-1": "figs/pdf/h3-1.png", "h3-2": "figs/pdf/h3-2.png", "h3-3": "figs/pdf/h3-3.png",
    "h3-4": "figs/pdf/h3-4.png", "h3-5": "figs/pdf/h3-5.png", "h3-6": "figs/pdf/h3-6.png",
    "h3-7": "figs/pdf/h3-7.png", "h3-8": "figs/pdf/h3-8.png", "h3-9": "figs/pdf/h3-9.png",
    "h3-10": "figs/pdf/h3-10.png",
    "h4-1": "figs/pdf/h4-1.png", "h4-2": "figs/pdf/h4-2.png", "h4-3": "figs/pdf/h4-3.png",
    "h4-4": "figs/pdf/h4-4.png", "h4-5": "figs/pdf/h4-5.png", "h4-6": "figs/pdf/h4-6.png",
    "h4-7": "figs/pdf/h4-7.png", "h4-8": "figs/pdf/h4-8.png", "h4-9": "figs/pdf/h4-8.png",
    "h4-10": "figs/pdf/h4-10.png",
}


# 淺色版：SVG 圖是深色底畫的（INK=#e9e0c9 等），改色票對應成淺底深線
SVG_LIGHT = {
    "#e9e0c9": "#1f2a2e",  # 主線／文字
    "#9c937c": "#5f6a70",  # 次文字
    "#dcb66c": "#9d7420",  # 標籤金
    "#e2855a": "#b9592b",  # 第二強調
    "#17150f": "#ffffff",  # 元件端點底色
    "#211f16": "#f4f1e7",  # 標註框底
    "#4a4433": "#c3b79c",  # 標註框線
}


def lighten(svg):
    for k, v in SVG_LIGHT.items():
        svg = svg.replace(k, v)
    return svg


def fig_inner(p, uid=True):
    """回傳題目圖的 HTML：作業題用 PDF 原圖，其餘用 SVG（淺色配色）。"""
    pid = p.get("id", "")
    if pid in PDF_FIG:
        alt = re.sub(r"<[^>]+>", "", p.get("topic", "電路圖"))
        return f'<img src="{PDF_FIG[pid]}" alt="{alt} 電路圖" loading="lazy">'
    svg = p["svg"] if p.get("svg") else (F.FIGS[p["fig"]]() if p.get("fig") else "")
    return lighten(uid_svg(svg) if uid else svg)

CSS = r"""
:root{
  --bg:#fbf9f4; --card:#ffffff; --card2:#ffffff; --ink:#1b2226; --ink2:#39434a; --mut:#6d767d;
  --acc:#0e5c54; --acc2:#12786d; --gold:#a17d2f; --gold2:#8a6a22; --copper:#b8612f; --verm:#b5432e;
  --line:rgba(27,34,38,.13); --line2:rgba(14,92,84,.34);
  --shadow:0 1px 2px rgba(28,40,48,.05), 0 10px 26px -20px rgba(28,40,48,.45);
  --serif:"Noto Serif TC","Songti TC",Georgia,"PMingLiU",serif;
  --sans:"Inter","Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:
  radial-gradient(1100px 520px at 82% -10%, #eff6f3 0%, rgba(239,246,243,0) 62%),
  radial-gradient(760px 420px at -8% 26%, #fbf2e2 0%, rgba(251,242,226,0) 60%),
  var(--bg);
  color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.78;letter-spacing:.01em;
  overflow-x:hidden;-webkit-font-smoothing:antialiased}
a{color:var(--acc2);text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:0 26px}

/* ---------- opening ---------- */
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes lineIn{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}

/* ---------- topbar ---------- */
.top{position:sticky;top:0;z-index:40;backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);
  background:linear-gradient(180deg,rgba(255,255,255,.92),rgba(255,255,255,.78));border-bottom:1px solid var(--line)}
.top-in{max-width:1080px;margin:0 auto;padding:12px 26px;display:flex;align-items:center;gap:18px}
.brand{font-family:var(--serif);font-size:15px;letter-spacing:.16em;color:var(--ink);white-space:nowrap}
.brand i{color:var(--acc);font-style:normal}
.nav{display:flex;gap:18px;margin-left:auto;font-size:13px;letter-spacing:.06em}
.nav a{color:var(--ink2);padding:2px 0;border-bottom:1px solid transparent}
.nav a:hover{color:var(--acc);border-color:var(--line2)}
.prog{display:flex;align-items:center;gap:8px;font-family:var(--mono);font-size:12px;color:var(--mut);
  padding-left:18px;border-left:1px solid var(--line);white-space:nowrap}
.prog b{color:var(--acc);font-weight:600}
.pbar{position:absolute;left:0;bottom:-1px;height:2px;background:linear-gradient(90deg,var(--acc),var(--acc2) 55%,var(--gold));width:0;transition:width .5s ease;border-radius:0 2px 2px 0}
@media(max-width:760px){.nav{display:none}.top-in{padding:10px 18px}}

/* ---------- hero ---------- */
.hero{position:relative;padding:88px 26px 66px;text-align:center;overflow:hidden}
.hero .kicker{font-family:var(--mono);font-size:11.5px;letter-spacing:.34em;color:var(--acc);
  text-transform:uppercase;animation:fade .9s .1s both}
.hero h1{font-family:var(--serif);font-weight:600;font-size:clamp(2.5rem,7.4vw,4.6rem);line-height:1.12;
  margin:26px 0 6px;letter-spacing:.08em;animation:rise 1.05s .22s cubic-bezier(.2,.7,.2,1) both}
.hero h1 em{font-style:normal;color:var(--acc);position:relative}
.hero h2{font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,2.4vw,1.5rem);letter-spacing:.3em;
  color:var(--ink2);margin:14px 0 0;animation:rise 1.05s .42s cubic-bezier(.2,.7,.2,1) both}
.hero .rule{width:min(420px,62%);height:1px;margin:34px auto 26px;transform-origin:center;
  background:linear-gradient(90deg,transparent,var(--gold) 18%,#c9a961 50%,var(--gold) 82%,transparent);
  animation:lineIn 1.1s .5s cubic-bezier(.7,0,.2,1) both}
.hero .lede{max-width:600px;margin:0 auto;color:var(--mut);font-size:14.5px;animation:fade 1s .8s both}
.hero .metas{margin-top:30px;display:flex;justify-content:center;gap:26px;flex-wrap:wrap;
  font-family:var(--mono);font-size:12px;color:var(--ink2);animation:fade 1s 1s both}
.hero .metas span b{color:var(--acc);font-weight:600;font-size:15px;margin-right:4px}
.seal{position:absolute;right:max(6vw,26px);top:74px;width:64px;height:64px;border:2px solid var(--verm);
  color:var(--verm);font-family:var(--serif);font-size:20px;line-height:1.15;display:grid;place-items:center;
  letter-spacing:.04em;transform:rotate(7deg);opacity:.86;border-radius:4px;text-align:center;padding:4px;background:rgba(255,255,255,.55)}
.seal::after{content:"";position:absolute;inset:4px;border:1px solid rgba(181,67,46,.45);border-radius:2px}
@media(max-width:760px){.seal{width:52px;height:52px;font-size:16px;right:14px;top:26px}.hero{padding:64px 18px 54px}}

/* ---------- section headers ---------- */
section{padding:62px 0 10px}
.shead{display:flex;align-items:baseline;gap:16px;border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:30px}
.shead .no{font-family:var(--mono);font-size:11px;color:var(--acc);letter-spacing:.2em}
.shead h2{font-family:var(--serif);font-weight:500;font-size:clamp(1.3rem,2.6vw,1.7rem);letter-spacing:.12em;margin:0;color:var(--ink)}
.shead .en{margin-left:auto;font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;color:var(--mut)}

/* ---------- cheat sheet ---------- */
.cheat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.card{background:var(--card);border:1px solid var(--line);border-radius:6px;padding:22px 24px;box-shadow:var(--shadow)}
.card h3{font-family:var(--serif);font-weight:600;font-size:1.05rem;letter-spacing:.08em;margin:0 0 4px;display:flex;align-items:baseline;gap:10px;color:var(--ink)}
.card h3::before{content:"";width:7px;height:7px;border-radius:2px;background:var(--acc);display:inline-block;transform:translateY(-1px)}
.card h3 small{font-family:var(--mono);font-size:9.5px;letter-spacing:.2em;color:var(--mut)}
.frow{border-top:1px solid var(--line);padding:12px 0 4px}
.frow .fname{font-size:12.5px;color:var(--acc);letter-spacing:.05em;margin-bottom:2px;font-weight:500}
.frow .fx{font-size:14px;color:var(--ink);overflow-x:auto;overflow-y:hidden;padding:2px 0 4px}
.frow .fx .katex-display{margin:.25em 0}
@media(max-width:820px){.cheat{grid-template-columns:1fr}}

/* ---------- scope + reminders ---------- */
.scope{display:grid;grid-template-columns:1.15fr .85fr;gap:22px}
.table{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card);border:1px solid var(--line);border-radius:6px;overflow:hidden;box-shadow:var(--shadow)}
.table th,.table td{text-align:left;padding:10px 12px;border-bottom:1px solid var(--line);vertical-align:top}
.table tr:last-child td{border-bottom:0}
.table th{font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;color:var(--acc);font-weight:500;background:#f4f8f7}
.table td:first-child{font-family:var(--serif);white-space:nowrap;color:var(--acc)}
.rem{list-style:none;margin:0;padding:0}
.rem li{position:relative;padding:9px 0 9px 16px;font-size:13.5px;color:var(--ink2);border-bottom:1px solid var(--line)}
.rem li:last-child{border-bottom:0}
.rem li::before{content:"";position:absolute;left:0;top:18px;width:5px;height:5px;background:var(--acc);transform:rotate(45deg)}
.rem li b{color:var(--acc);font-weight:600;margin-right:8px;font-family:var(--serif)}
@media(max-width:820px){.scope{grid-template-columns:1fr}}

/* ---------- problem cards ---------- */
.prob{background:var(--card);border:1px solid var(--line);border-radius:6px;
  padding:26px 28px 22px;margin:0 0 22px;scroll-margin-top:78px;position:relative;transition:border-color .3s,box-shadow .3s;box-shadow:var(--shadow)}
.prob:hover{border-color:rgba(14,92,84,.32)}
.prob.done{border-color:rgba(14,92,84,.5);background:linear-gradient(180deg,#fff,#f6fbf9)}
.prob.done::after{content:"已會";position:absolute;left:30px;bottom:14px;font-family:var(--serif);font-size:12px;
  color:var(--verm);border:1.5px solid var(--verm);padding:1px 7px;transform:rotate(6deg);border-radius:3px;opacity:.85}
.prob-h{display:flex;align-items:baseline;gap:16px;padding-bottom:14px;border-bottom:1px solid var(--line)}
.pno{font-family:var(--serif);font-size:30px;line-height:1;color:var(--acc);min-width:46px;font-weight:500}
.prob-h h3{font-family:var(--serif);font-weight:600;font-size:17px;letter-spacing:.05em;margin:0 0 4px;color:var(--ink)}
.prob-h p{margin:0;color:var(--mut);font-size:13px}
.chip{margin-left:auto;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--acc);
  border:1px solid var(--line2);border-radius:999px;padding:2px 10px;white-space:nowrap;align-self:flex-start;background:#f4f8f7}
.prob-body{display:grid;grid-template-columns:358px minmax(0,1fr);gap:28px;padding:20px 0 6px;align-items:start}
.prob-body.solo{grid-template-columns:minmax(0,1fr)}
@media(max-width:820px){.prob-body{grid-template-columns:1fr;gap:14px}.prob{padding:20px 16px 18px}.chip{margin-left:0}}
.fig{margin:0;display:flex;justify-content:center;background:linear-gradient(180deg,#f7f9f8,#eef2f0);border:1px solid var(--line);
  border-radius:5px;padding:8px 4px}
.fig svg{width:100%;height:auto;max-width:340px;display:block}
.fig img{width:100%;height:auto;max-width:340px;display:block}
.fig.paper{background:#fff;border-color:rgba(27,34,38,.16);padding:10px 8px}
.fig.paper img{border-radius:2px}
.qlist{list-style:none;margin:0;padding:0;counter-reset:none}
.qlist>li{padding:10px 0 12px;border-bottom:1px dashed var(--line)}
.qlist>li:last-child{border-bottom:0}
.qn{font-family:var(--mono);font-size:12px;color:var(--acc);margin-right:8px}
.qt{font-size:15px}
.opts{display:flex;flex-wrap:wrap;gap:6px 18px;list-style:none;margin:8px 0 0 34px;padding:0;font-size:13.5px;color:var(--ink2)}
.opts li{position:relative;padding-left:2px}
.opts li.ok{color:var(--acc);font-weight:600}
.opts li.ok::after{content:"✓";margin-left:6px;font-size:11px;color:var(--acc)}
.note{margin:14px 0 0;padding:10px 14px;border-left:3px solid var(--copper);background:#fdf5eb;border-radius:0 4px 4px 0;
  font-size:13px;color:#5a4028}
.sol{margin-top:16px;border-top:1px solid var(--line);padding-top:14px}
.sol summary{cursor:pointer;list-style:none;font-family:var(--serif);font-size:14px;letter-spacing:.14em;
  color:var(--acc);display:inline-flex;align-items:center;gap:10px;user-select:none;font-weight:600}
.sol summary::-webkit-details-marker{display:none}
.sol summary::before{content:"";width:7px;height:7px;border-right:1.5px solid var(--acc);border-bottom:1.5px solid var(--acc);
  transform:rotate(-45deg);transition:transform .25s}
.sol[open] summary::before{transform:rotate(45deg)}
.steps{list-style:none;margin:14px 0 0;padding:0 0 0 14px;border-left:2px solid rgba(14,92,84,.2)}
.steps li{padding:6px 0 8px;font-size:13.5px;color:var(--ink2)}
.steps li .f{color:var(--ink);overflow-x:auto;overflow-y:hidden;padding:2px 0}
.steps li .f .katex-display{margin:.3em 0}
.tip{margin:12px 0 0;font-size:12.5px;color:var(--mut)}
.tip b{color:var(--acc);font-weight:600;font-family:var(--serif);margin-right:6px}
.prob-foot{display:flex;align-items:center;gap:14px;margin-top:14px}
.know{margin-left:auto;background:#fff;border:1px solid var(--line2);color:var(--ink2);font:inherit;font-size:12px;
  letter-spacing:.1em;padding:5px 14px;border-radius:999px;cursor:pointer;transition:all .2s}
.know:hover{border-color:var(--acc);color:var(--acc)}
.prob.done .know{background:#e8f5f2;border-color:var(--acc);color:var(--acc)}

/* ---------- quiz ---------- */
.quiz{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--acc);border-radius:6px;padding:30px 30px 26px;box-shadow:var(--shadow)}
.qz-top{display:flex;align-items:baseline;gap:18px;font-family:var(--mono);font-size:12px;color:var(--mut);letter-spacing:.1em}
.qz-top .tm{margin-left:auto;color:var(--acc)}
.qz-body{margin-top:20px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:24px;align-items:start}
@media(max-width:820px){.qz-body{grid-template-columns:1fr}}
.qz-q{font-family:var(--serif);font-size:19px;line-height:1.6;letter-spacing:.02em;margin:0 0 16px;color:var(--ink)}
.qz-opts{display:grid;gap:9px}
.qz-opt{display:flex;gap:12px;align-items:baseline;text-align:left;background:#fff;
  border:1px solid var(--line);border-radius:5px;padding:11px 16px;color:var(--ink);font:inherit;font-size:14.5px;cursor:pointer;transition:all .18s}
.qz-opt:hover:not(:disabled){border-color:var(--acc);background:#f1f9f7}
.qz-opt:disabled{cursor:default}
.qz-opt .lt{font-family:var(--mono);font-size:11px;color:var(--acc);width:14px}
.qz-opt.right{border-color:var(--acc);background:#e6f5f1;color:#0b4b44}
.qz-opt.wrong{border-color:var(--verm);background:#fdece8;color:#98301f}
.qz-fb{margin-top:16px;font-size:13.5px;min-height:24px;color:var(--mut)}
.qz-fb b{color:var(--acc);font-weight:600}
.qz-actions{margin-top:14px;display:flex;gap:12px;justify-content:flex-end}
.btn{background:#fff;border:1px solid var(--line2);color:var(--acc);font:inherit;font-size:13px;letter-spacing:.14em;
  padding:9px 22px;border-radius:999px;cursor:pointer;transition:all .2s}
.btn:hover{border-color:var(--acc);background:#f1f9f7}
.btn.solid{border-color:var(--acc);background:var(--acc);color:#fff}
.btn.solid:hover{background:#0b4b44}
.qz-intro{display:flex;gap:30px;align-items:center;flex-wrap:wrap}
.qz-intro h3{font-family:var(--serif);font-weight:600;font-size:22px;letter-spacing:.1em;margin:0 0 8px;color:var(--ink)}
.qz-intro p{margin:0;color:var(--mut);font-size:13.5px;max-width:520px}
.qz-res{display:flex;gap:34px;align-items:center;flex-wrap:wrap}
.score{font-family:var(--serif);font-size:56px;color:var(--acc);line-height:1}
.score small{font-size:15px;color:var(--mut);font-family:var(--mono);letter-spacing:.1em}
.wrongs{margin:18px 0 0;padding:0;list-style:none;font-size:13.5px}
.wrongs li{padding:7px 0;border-bottom:1px solid var(--line)}
.wrongs a{color:var(--acc)}

@media(max-width:760px){
  .hero{padding-top:104px}
  .seal{top:20px;right:14px;width:50px;height:50px;font-size:15px}
  .hero .kicker{font-size:10px;letter-spacing:.2em}
  .prob-h{flex-wrap:wrap;gap:8px 12px}
  .prob-h .chip{margin-left:0;order:3}
  .pno{font-size:24px;min-width:36px}
  .prob.done::after{left:16px;bottom:12px}
  .steps li .f{font-size:11.8px}
  .fx{font-size:12px}
  .qz-top{flex-wrap:wrap;gap:4px 14px}
  .shead{flex-wrap:wrap;gap:6px 12px}
  .shead .en{display:none}
  .qz{padding:22px 16px 20px}
  .qz-q{font-size:17px}
  .opts{margin-left:0}
  .steps{padding-left:10px}
}
@media print{body{background:#fff;color:#000}.top,.hero,.quiz,.know{display:none}.prob,.card,.table{box-shadow:none;border-color:#ccc}}

/* ---------- footer ---------- */
footer{margin-top:70px;border-top:1px solid var(--line);padding:34px 0 60px;color:var(--mut);font-size:12.5px}
footer .src{display:grid;gap:6px}
footer b{color:var(--ink2);font-weight:500}
.katex{font-size:1.04em}
.fig{cursor:zoom-in}
.lb{position:fixed;inset:0;z-index:90;display:none;align-items:center;justify-content:center;padding:20px;cursor:zoom-out;
  background:rgba(18,24,26,.86);backdrop-filter:blur(6px)}
.lb.on{display:flex}
.lb-in{width:min(94vw,820px);max-height:92vh}
.lb-in svg{width:100%;height:auto;max-height:90vh;display:block}
.lb-in img{max-width:100%;max-height:88vh;width:auto;height:auto;display:block;margin:0 auto;background:#fff;border-radius:4px;box-shadow:0 14px 44px rgba(0,0,0,.5)}
.subh{font-family:var(--serif);font-weight:600;font-size:15px;letter-spacing:.14em;color:var(--acc);margin:34px 0 16px;padding-left:12px;border-left:3px solid var(--gold)}
.prob-h .en-q{margin:6px 0 0;font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:12.5px;
  color:var(--mut);line-height:1.6;max-width:62ch}
.ansbox{margin:14px 0 0;padding:12px 16px;border:1px solid rgba(14,92,84,.28);border-left:3px solid var(--acc);border-radius:0 4px 4px 0;
  background:#f3faf8;display:flex;gap:14px;align-items:baseline}
.ansbox .ah{font-family:var(--serif);font-size:11.5px;letter-spacing:.2em;color:var(--acc);white-space:nowrap;font-weight:600}
.ansbox .av{font-size:13.5px;color:var(--ink);line-height:1.7}
.eql{display:inline-block;font-family:var(--serif);font-size:14px;color:var(--ink);letter-spacing:.02em;
  line-height:1.9;padding:1px 0}
.fig figcaption{margin:8px 0 0;font-size:11px;color:var(--mut);line-height:1.6;text-align:center}
.fig{flex-direction:column;align-items:center}
.fig.wide svg{max-width:560px}
.fig.wide{margin-bottom:16px;padding:14px 10px}

"""

JS = r"""
(function(){
  // ---- KaTeX ----
  function typeset(el){ if(window.renderMathInElement){ renderMathInElement(el||document.body,{
      delimiters:[{left:"\\[",right:"\\]",display:true},{left:"\\(",right:"\\)",display:false}],
      throwOnError:false, strict:"ignore"}); } }
  window.__typeset = typeset;

  // ---- progress ----
  var KEY="ae1-final-progress-v1";
  var done=new Set(JSON.parse(localStorage.getItem(KEY)||"[]"));
  function paint(){
    document.querySelectorAll(".prob").forEach(function(p){
      var on=done.has(p.dataset.id);
      p.classList.toggle("done",on);
      var b=p.querySelector(".know"); if(b) b.textContent=on?"已標記・我會了":"標記：我會了";
    });
    var n=done.size;
    document.getElementById("pcount").textContent=n;
    document.getElementById("pbar").style.width=(n/(window.__TOTAL||20)*100)+"%";
  }
  document.addEventListener("click",function(e){
    var b=e.target.closest(".know"); if(!b) return;
    var id=b.closest(".prob").dataset.id;
    if(done.has(id)) done.delete(id); else done.add(id);
    localStorage.setItem(KEY,JSON.stringify(Array.from(done)));
    paint();
  });
  paint();

  // ---- figure lightbox ----
  var lb = document.createElement("div");
  lb.className = "lb"; lb.innerHTML = '<div class="lb-in"></div>';
  document.body.appendChild(lb);
  document.querySelectorAll(".fig").forEach(function(f){ f.title = "點一下放大"; });
  document.addEventListener("click", function(e){
    var inLb = e.target.closest(".lb");
    if(inLb){ lb.classList.remove("on"); lb.querySelector(".lb-in").innerHTML = ""; return; }
    var f = e.target.closest(".fig");
    if(f){ var sv = f.querySelector("svg"), im = f.querySelector("img");
      if(sv){ lb.querySelector(".lb-in").innerHTML = sv.outerHTML; lb.classList.add("on"); }
      else if(im){ lb.querySelector(".lb-in").innerHTML = im.outerHTML; lb.classList.add("on"); } }
  });
  document.addEventListener("keydown", function(e){ if(e.key === "Escape"){ lb.classList.remove("on"); } });

  // ---- quiz ----
  var bank=window.__BANK||[];
  var qz=document.getElementById("quiz");
  var state=null, timer=null;
  function shuffle(a){a=a.slice();for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=a[i];a[i]=a[j];a[j]=t;}return a;}
  function figFor(pid){var t=document.getElementById("fig-"+pid);return t?t.innerHTML:"";}
  function fmt(s){return s;}
  function renderIntro(){
    clearInterval(timer);
    qz.innerHTML='<div class="qz-intro"><div><h3>隨機 10 題 · 15 分鐘</h3>'+
      '<p>從作業三、作業四共 67 小題抽 10 題。作答後馬上對答案，結束會列出答錯的題目連結。</p></div>'+
      '<button class="btn solid" id="qstart">開始模考</button></div>';
    document.getElementById("qstart").onclick=start;
  }
  function start(){
    state={qs:shuffle(bank).slice(0,10),i:0,right:0,wrong:[],left:900};
    renderQ(); tick();
    clearInterval(timer); timer=setInterval(function(){
      state.left--; var m=document.getElementById("qtm"); if(m) m.textContent=pad(Math.floor(state.left/60))+":"+pad(state.left%60);
      if(state.left<=0){ clearInterval(timer); finish(); }
    },1000);
  }
  function pad(n){return (n<10?"0":"")+n;}
  function renderQ(){
    var q=state.qs[state.i];
    var opts=q.opts.map(function(o,k){
      return '<button class="qz-opt" data-k="'+k+'"><span class="lt">'+("ABCD")[k]+'</span><span>'+o+'</span></button>';
    }).join("");
    var left=state.left;
    qz.innerHTML='<div class="qz-top"><span>第 '+(state.i+1)+' / 10 題</span><span>'+q.hwlabel+' · '+q.topic+'</span>'+
      '<span class="tm" id="qtm">'+pad(Math.floor(left/60))+':'+pad(left%60)+'</span></div>'+
      '<div class="qz-body"><figure class="fig">'+figFor(q.pid)+'</figure>'+
      '<div><p class="qz-q">'+(q.qn?q.qn+"　":"")+q.q+'</p><div class="qz-opts">'+opts+'</div>'+
      '<div class="qz-fb" id="qfb"></div><div class="qz-actions"><button class="btn solid" id="qnext" style="display:none">下一題</button></div></div></div>';
    typeset(qz);
    qz.querySelectorAll(".qz-opt").forEach(function(b){
      b.onclick=function(){
        var k=+b.dataset.k, ok=(k===q.ans);
        qz.querySelectorAll(".qz-opt").forEach(function(x){
          var kk=+x.dataset.k; x.disabled=true;
          if(kk===q.ans) x.classList.add("right");
          else if(kk===k) x.classList.add("wrong");
        });
        if(ok){ state.right++; document.getElementById("qfb").innerHTML='<b>正確。</b>答對 '+state.right+' / '+(state.i+1); }
        else { state.wrong.push(q); document.getElementById("qfb").innerHTML='<b>答錯。</b>正確答案是 '+("ABCD")[q.ans]+' — 回去看 <a href="#'+q.pid+'">'+q.hwlabel+' 第 '+q.pno+' 題</a>'; typeset(document.getElementById("qfb")); }
        var n=document.getElementById("qnext"); n.style.display="inline-block";
        n.textContent=(state.i===9)?"看成績":"下一題";
        n.onclick=function(){ state.i++; if(state.i>=10) finish(); else renderQ(); };
      };
    });
  }
  function finish(){
    clearInterval(timer);
    var pct=Math.round(state.right/10*100);
    var wl=state.wrong.map(function(q){return '<li>'+q.hwlabel+' 第 '+q.pno+' 題・'+q.qn+' <a href="#'+q.pid+'">回去看這題 →</a></li>';}).join("");
    qz.innerHTML='<div class="qz-res"><div class="score">'+state.right+'<small> / 10</small></div>'+
      '<div><h3 style="font-family:var(--serif);font-weight:500;margin:0 0 6px">'+(pct>=90?"穩了，去睡覺。":pct>=70?"可以，再掃一次錯題。":pct>=50?"錯題先弄懂公式，再考一次。":"先回去把作業三、四的計算過程看一遍。")+'</h3>'+
      '<p style="margin:0;color:var(--mut);font-size:13.5px">得分 '+pct+' 分。</p></div></div>'+
      (wl?'<ul class="wrongs">'+wl+'</ul>':'')+
      '<div class="qz-actions"><button class="btn solid" id="qagain">再考一次</button></div>';
    document.getElementById("qagain").onclick=start;
  }
  renderIntro();

  // ---- nav active ----
  var links={}; document.querySelectorAll(".nav a").forEach(function(a){links[a.getAttribute("href").slice(1)]=a;});
  function setActive(id){
    Object.keys(links).forEach(function(k){links[k].style.color="";links[k].style.borderColor="";});
    if(links[id]){links[id].style.color="var(--gold2)";links[id].style.borderColor="var(--line2)";}
  }
  if("IntersectionObserver" in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)setActive(e.target.id);});},
      {rootMargin:"-45% 0px -50% 0px"});
    document.querySelectorAll("section[id]").forEach(function(s){io.observe(s);});
  }

  // ---- first typeset ----
  typeset(document.body);
})();
"""


SUB_RE = re.compile(r"(?<![A-Za-z<])([A-Za-z])_([A-Za-z0-9]+)")


def subs(s):
    return SUB_RE.sub(lambda m: f'{m.group(1)}<sub>{m.group(2)}</sub>', s)



# ---------------------------------------------------------------- 作業二（Ch3/Ch4/Ch5）移植
CMAP = {"#232a31": F.INK, "#79838d": F.MUT, "#2b6b7f": F.ACC, "#fff": F.BG,
        "#f5f7f8": "#211f16", "#e0e5e8": "#4a4433"}


def recolor(svg):
    for k, v in CMAP.items():
        svg = svg.replace(k, v)
    return svg


def load_hw2():
    import importlib.util
    vend = os.path.join(HERE, "vendor")
    old_dir = os.path.join(os.path.dirname(HERE), "electronics-hw2")
    use_vendor = os.path.exists(os.path.join(vend, "hw2_problems.py"))
    base = vend if use_vendor else old_dir
    scratch = os.path.join(os.environ.get("LOCALAPPDATA", HERE), "hermes", "cache", "scratch")
    os.makedirs(scratch, exist_ok=True)
    cwd = os.getcwd()
    os.chdir(scratch)
    prev_fig = sys.modules.get("figures_hw2")
    try:
        fspec = importlib.util.spec_from_file_location("figures_hw2", os.path.join(base, "figures_hw2.py" if use_vendor else "figures.py"))
        old_fig = importlib.util.module_from_spec(fspec)
        sys.modules["figures_hw2"] = old_fig
        fspec.loader.exec_module(old_fig)
        if use_vendor:
            pspec = importlib.util.spec_from_file_location("hw2_problems", os.path.join(base, "hw2_problems.py"))
            pmod = importlib.util.module_from_spec(pspec)
            pspec.loader.exec_module(pmod)
            out = [("3", pmod.CH3), ("4", pmod.CH4), ("5", pmod.CH5)]
        else:
            prev_fig_orig = sys.modules.get("figures")
            sys.modules["figures"] = old_fig
            try:
                spec = importlib.util.spec_from_file_location("old_site", os.path.join(base, "build_site.py"))
                mod = importlib.util.module_from_spec(spec)
                spec.loader.exec_module(mod)
            finally:
                if prev_fig_orig is not None:
                    sys.modules["figures"] = prev_fig_orig
                else:
                    sys.modules.pop("figures", None)
            out = [("3", mod.CH3), ("4", mod.CH4), ("5", mod.CH5)]
        return out
    finally:
        if prev_fig is None:
            sys.modules.pop("figures_hw2", None)
        os.chdir(cwd)


def hw2_problems():
    out = []
    for ch, lst in load_hw2():
        for op in lst:
            steps = []
            for st in op["steps"]:
                if st.get("t"):
                    steps.append(dict(t=st["t"]))
                for line in st.get("e", []):
                    steps.append(dict(t=f'<span class="eql">{line}</span>'))
            svg, cap = op["fig"] if op.get("fig") else (None, None)
            out.append(dict(
                id="hw2-" + op["id"], hw=2, no=op["num"], topic=op["title"],
                tag=f'Ch{ch}', prompt=op["zh"], en=op.get("en", ""),
                svg=recolor(svg) if svg else None, figcap=cap,
                qs=[], ans=op.get("ans"), note=op.get("note"), steps=steps,
                tip=None,
            ))
    return out




_UID = [0]


def uid_svg(svg):
    """每張內嵌 SVG 的 marker id 唯一化（避免多張圖共用 id 在某些瀏覽器解析失敗）。"""
    if not svg:
        return svg
    _UID[0] += 1
    k = _UID[0]
    ids = set(re.findall(r'id="([^"]+)"', svg))
    for name in sorted(ids, key=len, reverse=True):
        svg = svg.replace(f'id="{name}"', f'id="u{k}{name}"').replace(f'url(#{name})', f'url(#u{k}{name})')
    return svg


def esc(s):
    return html.escape(s, quote=False)


def prob_html(p):
    qs = []
    for q in p["qs"]:
        opts = "".join(
            f'<li class="{"ok" if i == q["ans"] else ""}">({"ABCD"[i]}) {o}</li>'
            for i, o in enumerate(q["opts"])
        )
        qs.append(f'<li><span class="qn">{q["n"]}</span><span class="qt">{q["q"]}</span><ul class="opts">{opts}</ul></li>')
    notes = "".join(f'<p class="note">⚠ {n}</p>' for n in p.get("notes", []))
    steps = []
    for st in p["steps"]:
        if st.get("f"):
            steps.append(f'<li><div class="f">\\[ {st["f"]} \\]</div></li>')
        else:
            steps.append(f'<li>{st["t"]}</li>')
    fig = fig_inner(p)
    is_paper = p.get("id") in PDF_FIG
    cap = f'<figcaption>{p.get("figcap") or ""}</figcaption>' if p.get("figcap") else ""
    no = str(p["no"])
    no_label = f"{int(no):02d}" if no.isdigit() else no
    hw = {2: "二", 3: "三", 4: "四"}.get(p["hw"], str(p["hw"]))
    hw_word = "加練" if p["hw"] == 5 else f"作業{hw}"
    en = f'<p class="en-q">{p["en"]}</p>' if p.get("en") else ""
    ans = f'<div class="ansbox"><span class="ah">答案</span><div class="av">{p["ans"]}</div></div>' if p.get("ans") else ""
    right = (f'<ol class="qlist">{"".join(qs)}</ol>' if qs else "") + ans
    if fig and p["hw"] == 2:
        body = f'<div class="prob-body solo"><figure class="fig wide">{fig}{cap}</figure><div>{right}</div></div>'
    elif fig:
        body = f'<div class="prob-body"><figure class="fig{" paper" if is_paper else ""}">{fig}{cap}</figure><div>{right}</div></div>'
    else:
        body = f'<div class="prob-body solo"><div>{right}</div></div>'
    tip = f'<p class="tip"><b>重點</b>{subs(p["tip"])}</p>' if p.get("tip") else ""
    foot = '<div class="prob-foot"><button class="know">標記：我會了</button></div>' if p["hw"] != 2 else "" 
    return (
        f'<article class="prob" id="{p["id"]}" data-id="{p["id"]}">'
        f'<div class="prob-h"><span class="pno">{no_label}</span>'
        f'<div><h3>{p["topic"]}</h3><p>{p["prompt"]}</p>{en}</div>'
        f'<span class="chip">{hw_word} · {p["tag"]}</span></div>'
        + body + notes + tip +
        f'<details class="sol"><summary>計算過程（老師解析）</summary><ol class="steps">{"".join(steps)}</ol></details>'
        + foot +
        f'</article>'
    )


def cheat_html():
    out = []
    for c in data.FORMULAS:
        rows = "".join(
            f'<div class="frow"><div class="fname">{name}</div><div class="fx">\\[ {f} \\]</div></div>'
            for name, desc, f in c["items"]
        )
        out.append(f'<div class="card"><h3>{c["t"]}<small>{c["en"]}</small></h3>{rows}</div>')
    return "".join(out)


def scope_html():
    rows = "".join(f'<tr><td>{a}</td><td>{subs(b)}<br><span style="color:var(--mut)">{subs(c)}</span></td></tr>' for a, b, c in data.SCOPE)
    rem = "".join(f'<li><b>{k}</b>{subs(v)}</li>' for k, v in data.REMINDERS)
    return (f'<div class="scope"><div><table class="table"><thead><tr><th>作業</th><th>範圍 / 重點</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></div><div class="card" style="padding:8px 22px"><ul class="rem">{rem}</ul></div></div>')


def bank_json():
    items = []
    for p in data.PROBLEMS + data_extra.EXTRA + data_extra_bjt.EXTRA_BJT:
        for q in p["qs"]:
            items.append(dict(pid=p["id"], pno=p["no"],
                              hwlabel=("作業三" if p["hw"] == 3 else "作業四" if p["hw"] == 4 else "加練"),
                              topic=p["tag"], qn=q["n"], q=q["q"], opts=q["opts"], ans=q["ans"]))
    return json.dumps(items, ensure_ascii=False)


def build():
    hw2_list = hw2_problems()
    hw2 = "".join(prob_html(p) for p in hw2_list)
    hw3 = "".join(prob_html(p) for p in data.HW3)
    hw4 = "".join(prob_html(p) for p in data.HW4)
    extra_bjt = "".join(prob_html(p) for p in data_extra_bjt.EXTRA_BJT)
    extra = (f'<h3 class="subh">A · BJT 6 題（對齊作業三第 1–8 題）</h3>' + extra_bjt +
             f'<h3 class="subh">B · JFET 10 題（對齊作業三第 9–10 題、作業四）</h3>' +
             "".join(prob_html(p) for p in data_extra.EXTRA))
    total = len(data.PROBLEMS) + len(data_extra.EXTRA) + len(data_extra_bjt.EXTRA_BJT)
    templates = "".join(f'<template id="fig-{p["id"]}">{fig_inner(p)}</template>'
                        for p in data.PROBLEMS + data_extra.EXTRA + data_extra_bjt.EXTRA_BJT
                        if p.get("fig") or p["id"] in PDF_FIG)
    doc = f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="theme-color" content="#fbf9f4">
<title>應用電子學（一）· 期末考 · 作業三／四全解＋加練 16 題</title>
<meta name="description" content="逢甲光電二乙 115-1 應用電子學(一) 期末考複習：作業三、作業四 20 大題、67 小題，逐步計算過程、電路圖與模考。">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/katex/katex.min.css">
<style>{CSS}</style>
</head>
<body>

<div class="top"><div class="top-in">
  <span class="brand">應用電子學 <i>（一）</i></span>
  <nav class="nav">
    <a href="#cheat">速記</a><a href="#scope">範圍</a><a href="#hw3">作業三</a><a href="#hw4">作業四</a><a href="#extra">加練</a><a href="#quiz">模考</a>
  </nav>
  <span class="prog">會了 <b id="pcount">0</b>/{total}</span>
  <span class="pbar" id="pbar"></span>
</div></div>

<header class="hero">
  <div class="seal">期末<br>必勝</div>
  <div class="kicker">Feng Chia University · 115-1 · 光電二乙</div>
  <h1>應用電子學<em>（一）</em></h1>
  <h2>期末考 · 作業全解</h2>
  <div class="rule"></div>
  <p class="lede">期末考只考第三次作業與第四次作業：作業三（BJT 偏壓與小訊號、JFET）＋作業四（FET）共 20 大題、67 小題。
  站上把每一題拆開重解，再照同樣題型自編 16 題加練（BJT 6、JFET 10），最後做一份隨機模考。</p>
  <div class="metas">
    <span><b>20</b>大題</span><span><b>67</b>小題</span><span><b>16</b>題加練</span><span><b>10</b>題模考</span>
  </div>
</header>

<main class="wrap">

  <section id="cheat">
    <div class="shead"><span class="no">01</span><h2>考前速記</h2><span class="en">FORMULA SHEET</span></div>
    <div class="cheat">{cheat_html()}</div>
  </section>

  <section id="scope">
    <div class="shead"><span class="no">02</span><h2>期末範圍與提醒</h2><span class="en">SCOPE &amp; NOTES</span></div>
    {scope_html()}
  </section>

  <section id="hw3">
    <div class="shead"><span class="no">04</span><h2>作業三 · BJT 偏壓與小訊號</h2><span class="en">ASSIGNMENT III</span></div>
    {hw3}
  </section>

  <section id="hw4">
    <div class="shead"><span class="no">05</span><h2>作業四 · FET 偏壓與小訊號</h2><span class="en">ASSIGNMENT IV</span></div>
    {hw4}
  </section>

  <section id="extra">
    <div class="shead"><span class="no">06</span><h2>加練 · 期末範圍模擬 16 題（自編）</h2><span class="en">EXTRA DRILL</span></div>
    {extra}
  </section>

  <section id="quiz">
    <div class="shead"><span class="no">07</span><h2>隨機模考</h2><span class="en">MOCK EXAM</span></div>
    <div class="quiz" id="quiz"></div>
  </section>

  <section id="hw2">
    <div class="shead"><span class="no">08</span><h2>附錄 · 作業二（期中考範圍，非期末考）</h2><span class="en">APPENDIX</span></div>
    {hw2}
  </section>

</main>

<footer><div class="wrap">
  <div class="src">
    <div><b>範圍依據</b>　逢甲大學課程檢索系統 115-1「OPT2006 應用電子學(一)」光電二乙（2692，林昱志）教學大綱授課進度；115 學年度第 1 學期行事曆（W16 = 12/20–12/26）。</div>
    <div><b>資料來源</b>　逢甲大學 iLearn「1151 應用電子學(一)(光電二乙)[2692]」公告與檔案：CH2 作業、作業 II（Ch3 P9/P21、Ch4 P3/P7/P13/P19、Ch5 P5/P9/P11/P13）、第三次作業、第四次作業（含老師答案卷）、作業三&amp;四解析影片。作業二題目依 Boylestad《Electronic Devices and Circuit Theory》題號整理。</div>
    <div><b>提醒</b>　本站為個人複習整理，非校方官方解答；少數小題答案卷與解析算法有出入，已在題目下方標示。考試請以老師課堂說明為準。</div>
  </div>
</div></footer>

{templates}

<script src="assets/katex/katex.min.js"></script>
<script src="assets/katex/contrib/auto-render.min.js"></script>
<script>window.__BANK={bank_json()};window.__TOTAL={total};</script>
<script>{JS}</script>
</body>
</html>
"""
    out = os.path.join(HERE, "index.html")
    with open(out, "w", encoding="utf-8") as f:
        f.write(doc)
    print("wrote", out, len(doc), "chars")


if __name__ == "__main__":
    build()

# -*- coding: utf-8 -*-
"""Build index.html for the 應用電子學(一) final-exam study site."""
import html
import json
import os
import re

import data
import figures as F

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = r"""
:root{
  --bg:#0d0f0a; --card:#161910; --card2:#1c2015; --ink:#ece3cb; --ink2:#c9c0a8; --mut:#8f8a76;
  --gold:#c9a961; --gold2:#e6c88a; --copper:#e2855a; --verm:#b5432e;
  --line:rgba(201,169,97,.20); --line2:rgba(201,169,97,.38);
  --serif:"Noto Serif TC","Songti TC",Georgia,"PMingLiU",serif;
  --sans:"Inter","Noto Sans TC","Microsoft JhengHei",system-ui,sans-serif;
  --mono:"JetBrains Mono",ui-monospace,"Cascadia Mono",Consolas,monospace;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:
  radial-gradient(1100px 520px at 78% -8%, #1c2114 0%, rgba(28,33,20,0) 62%),
  radial-gradient(700px 380px at -10% 30%, #191d12 0%, rgba(25,29,18,0) 60%),
  var(--bg);
  color:var(--ink);font-family:var(--sans);font-size:16px;line-height:1.78;letter-spacing:.01em;
  overflow-x:hidden}
a{color:var(--gold2);text-decoration:none}
.wrap{max-width:1080px;margin:0 auto;padding:0 26px}

/* ---------- opening ---------- */
@keyframes rise{from{opacity:0;transform:translateY(16px)}to{opacity:1;transform:none}}
@keyframes lineIn{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes spinSlow{to{transform:rotate(360deg)}}

/* ---------- topbar ---------- */
.top{position:sticky;top:0;z-index:40;backdrop-filter:blur(10px);
  background:linear-gradient(180deg,rgba(13,15,10,.94),rgba(13,15,10,.78));border-bottom:1px solid var(--line)}
.top-in{max-width:1080px;margin:0 auto;padding:12px 26px;display:flex;align-items:center;gap:18px}
.brand{font-family:var(--serif);font-size:15px;letter-spacing:.16em;color:var(--ink);white-space:nowrap}
.brand i{color:var(--gold);font-style:normal}
.nav{display:flex;gap:18px;margin-left:auto;font-size:13px;letter-spacing:.06em}
.nav a{color:var(--ink2);padding:2px 0;border-bottom:1px solid transparent}
.nav a:hover{color:var(--gold2);border-color:var(--line2)}
.prog{display:flex;align-items:center;gap:8px;font-family:var(--mono);font-size:12px;color:var(--mut);
  padding-left:18px;border-left:1px solid var(--line);white-space:nowrap}
.prog b{color:var(--gold2);font-weight:600}
.pbar{position:absolute;left:0;bottom:-1px;height:1px;background:linear-gradient(90deg,var(--gold),var(--copper));width:0;transition:width .5s ease}
@media(max-width:760px){.nav{display:none}.top-in{padding:10px 18px}}

/* ---------- hero ---------- */
.hero{position:relative;padding:88px 26px 70px;text-align:center;overflow:hidden}
.hero .kicker{font-family:var(--mono);font-size:11.5px;letter-spacing:.34em;color:var(--gold);
  text-transform:uppercase;animation:fade .9s .1s both}
.hero h1{font-family:var(--serif);font-weight:600;font-size:clamp(2.5rem,7.4vw,4.6rem);line-height:1.12;
  margin:26px 0 6px;letter-spacing:.08em;animation:rise 1.05s .22s cubic-bezier(.2,.7,.2,1) both}
.hero h1 em{font-style:normal;color:var(--gold2);position:relative}
.hero h2{font-family:var(--serif);font-weight:400;font-size:clamp(1.05rem,2.4vw,1.5rem);letter-spacing:.3em;
  color:var(--ink2);margin:14px 0 0;animation:rise 1.05s .42s cubic-bezier(.2,.7,.2,1) both}
.hero .rule{width:min(420px,62%);height:1px;margin:34px auto 26px;transform-origin:center;
  background:linear-gradient(90deg,transparent,var(--gold) 20%,var(--gold2) 50%,var(--gold) 80%,transparent);
  animation:lineIn 1.1s .5s cubic-bezier(.7,0,.2,1) both}
.hero .lede{max-width:600px;margin:0 auto;color:var(--mut);font-size:14.5px;animation:fade 1s .8s both}
.hero .metas{margin-top:30px;display:flex;justify-content:center;gap:26px;flex-wrap:wrap;
  font-family:var(--mono);font-size:12px;color:var(--ink2);animation:fade 1s 1s both}
.hero .metas span b{color:var(--gold2);font-weight:600;font-size:15px;margin-right:4px}
.seal{position:absolute;right:max(6vw,26px);top:74px;width:64px;height:64px;border:2px solid var(--verm);
  color:var(--verm);font-family:var(--serif);font-size:20px;line-height:1.15;display:grid;place-items:center;
  letter-spacing:.04em;transform:rotate(7deg);opacity:.9;border-radius:4px;text-align:center;padding:4px}
.seal::after{content:"";position:absolute;inset:4px;border:1px solid rgba(181,67,46,.55);border-radius:2px}
@media(max-width:760px){.seal{width:52px;height:52px;font-size:16px;right:14px;top:26px}.hero{padding:64px 18px 54px}}

/* ---------- section headers ---------- */
section{padding:64px 0 10px}
.shead{display:flex;align-items:baseline;gap:16px;border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:30px}
.shead .no{font-family:var(--mono);font-size:11px;color:var(--gold);letter-spacing:.2em}
.shead h2{font-family:var(--serif);font-weight:500;font-size:clamp(1.3rem,2.6vw,1.7rem);letter-spacing:.12em;margin:0}
.shead .en{margin-left:auto;font-family:var(--mono);font-size:10.5px;letter-spacing:.22em;color:var(--mut)}

/* ---------- cheat sheet ---------- */
.cheat{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:20px}
.card{background:linear-gradient(180deg,var(--card2),var(--card));border:1px solid var(--line);border-radius:4px;padding:22px 24px}
.card h3{font-family:var(--serif);font-weight:500;font-size:1.05rem;letter-spacing:.08em;margin:0 0 4px;display:flex;align-items:baseline;gap:10px}
.card h3 small{font-family:var(--mono);font-size:9.5px;letter-spacing:.2em;color:var(--mut)}
.frow{border-top:1px solid rgba(201,169,97,.12);padding:12px 0 4px}
.frow .fname{font-size:12.5px;color:var(--gold2);letter-spacing:.05em;margin-bottom:2px}
.frow .fx{font-size:14px;color:var(--ink);overflow-x:auto;overflow-y:hidden;padding:2px 0 4px}
.frow .fx .katex-display{margin:.25em 0}
@media(max-width:820px){.cheat{grid-template-columns:1fr}}

/* ---------- scope + reminders ---------- */
.scope{display:grid;grid-template-columns:1.15fr .85fr;gap:22px}
.table{width:100%;border-collapse:collapse;font-size:13.5px}
.table th,.table td{text-align:left;padding:10px 12px;border-bottom:1px solid rgba(201,169,97,.12);vertical-align:top}
.table th{font-family:var(--mono);font-size:10.5px;letter-spacing:.16em;color:var(--gold);font-weight:500}
.table td:first-child{font-family:var(--serif);white-space:nowrap;color:var(--gold2)}
.rem{list-style:none;margin:0;padding:0}
.rem li{position:relative;padding:9px 0 9px 16px;font-size:13.5px;color:var(--ink2);border-bottom:1px solid rgba(201,169,97,.1)}
.rem li::before{content:"";position:absolute;left:0;top:18px;width:5px;height:5px;background:var(--gold);transform:rotate(45deg)}
.rem li b{color:var(--gold2);font-weight:500;margin-right:8px;font-family:var(--serif)}
@media(max-width:820px){.scope{grid-template-columns:1fr}}

/* ---------- problem cards ---------- */
.prob{background:linear-gradient(180deg,var(--card2),var(--card));border:1px solid var(--line);border-radius:4px;
  padding:26px 28px 22px;margin:0 0 22px;scroll-margin-top:78px;position:relative;transition:border-color .3s}
.prob:hover{border-color:var(--line2)}
.prob.done{border-color:rgba(201,169,97,.55)}
.prob.done::after{content:"已會";position:absolute;right:20px;top:22px;font-family:var(--serif);font-size:12px;
  color:var(--verm);border:1.5px solid var(--verm);padding:1px 7px;transform:rotate(6deg);border-radius:3px;opacity:.85}
.prob-h{display:flex;align-items:baseline;gap:16px;padding-bottom:14px;border-bottom:1px solid rgba(201,169,97,.14)}
.pno{font-family:var(--serif);font-size:30px;line-height:1;color:var(--gold);min-width:46px;font-weight:500}
.prob-h h3{font-family:var(--serif);font-weight:500;font-size:17px;letter-spacing:.05em;margin:0 0 4px}
.prob-h p{margin:0;color:var(--mut);font-size:13px}
.chip{margin-left:auto;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gold2);
  border:1px solid var(--line2);border-radius:999px;padding:2px 10px;white-space:nowrap;align-self:flex-start}
.prob-body{display:grid;grid-template-columns:302px minmax(0,1fr);gap:26px;padding:20px 0 6px;align-items:start}
@media(max-width:820px){.prob-body{grid-template-columns:1fr;gap:14px}.prob{padding:20px 16px 18px}.chip{margin-left:0}}
.fig{margin:0;display:flex;justify-content:center;background:
  radial-gradient(circle at 50% 40%,#1e2216 0%,#12150d 70%);border:1px solid rgba(201,169,97,.14);
  border-radius:3px;padding:8px 4px}
.fig svg{width:100%;height:auto;max-width:300px;display:block}
.qlist{list-style:none;margin:0;padding:0;counter-reset:none}
.qlist>li{padding:10px 0 12px;border-bottom:1px dashed rgba(201,169,97,.12)}
.qlist>li:last-child{border-bottom:0}
.qn{font-family:var(--mono);font-size:12px;color:var(--gold);margin-right:8px}
.qt{font-size:15px}
.opts{display:flex;flex-wrap:wrap;gap:6px 18px;list-style:none;margin:8px 0 0 34px;padding:0;font-size:13.5px;color:var(--ink2)}
.opts li{position:relative;padding-left:2px}
.opts li.ok{color:var(--gold2);font-weight:600}
.opts li.ok::after{content:"✓";margin-left:6px;font-size:11px;color:var(--gold)}
.note{margin:14px 0 0;padding:10px 14px;border-left:2px solid var(--copper);background:rgba(226,133,90,.07);
  font-size:13px;color:var(--ink2)}
.sol{margin-top:16px;border-top:1px solid rgba(201,169,97,.14);padding-top:14px}
.sol summary{cursor:pointer;list-style:none;font-family:var(--serif);font-size:14px;letter-spacing:.14em;
  color:var(--gold2);display:inline-flex;align-items:center;gap:10px;user-select:none}
.sol summary::-webkit-details-marker{display:none}
.sol summary::before{content:"";width:7px;height:7px;border-right:1.5px solid var(--gold);border-bottom:1.5px solid var(--gold);
  transform:rotate(-45deg);transition:transform .25s}
.sol[open] summary::before{transform:rotate(45deg)}
.steps{list-style:none;margin:14px 0 0;padding:0 0 0 14px;border-left:1px solid rgba(201,169,97,.18)}
.steps li{padding:6px 0 8px;font-size:13.5px;color:var(--ink2)}
.steps li .f{color:var(--ink);overflow-x:auto;overflow-y:hidden;padding:2px 0}
.steps li .f .katex-display{margin:.3em 0}
.tip{margin:12px 0 0;font-size:12.5px;color:var(--mut)}
.tip b{color:var(--gold);font-weight:500;font-family:var(--serif);margin-right:6px}
.prob-foot{display:flex;align-items:center;gap:14px;margin-top:14px}
.know{margin-left:auto;background:none;border:1px solid var(--line2);color:var(--ink2);font:inherit;font-size:12px;
  letter-spacing:.1em;padding:5px 14px;border-radius:999px;cursor:pointer;transition:all .2s}
.know:hover{border-color:var(--gold);color:var(--gold2)}
.prob.done .know{background:rgba(201,169,97,.12);border-color:var(--gold);color:var(--gold2)}

/* ---------- quiz ---------- */
.quiz{background:linear-gradient(180deg,#1b1f13,#12150d);border:1px solid var(--line2);border-radius:4px;padding:30px 30px 26px}
.qz-top{display:flex;align-items:baseline;gap:18px;font-family:var(--mono);font-size:12px;color:var(--mut);letter-spacing:.1em}
.qz-top .tm{margin-left:auto;color:var(--gold2)}
.qz-body{margin-top:20px;display:grid;grid-template-columns:250px minmax(0,1fr);gap:24px;align-items:start}
@media(max-width:820px){.qz-body{grid-template-columns:1fr}}
.qz-q{font-family:var(--serif);font-size:19px;line-height:1.6;letter-spacing:.02em;margin:0 0 16px}
.qz-opts{display:grid;gap:9px}
.qz-opt{display:flex;gap:12px;align-items:baseline;text-align:left;background:rgba(236,227,203,.03);
  border:1px solid var(--line);border-radius:3px;padding:11px 16px;color:var(--ink);font:inherit;font-size:14.5px;cursor:pointer;transition:all .18s}
.qz-opt:hover:not(:disabled){border-color:var(--gold);background:rgba(201,169,97,.07)}
.qz-opt:disabled{cursor:default}
.qz-opt .lt{font-family:var(--mono);font-size:11px;color:var(--gold);width:14px}
.qz-opt.right{border-color:var(--gold);background:rgba(201,169,97,.13);color:var(--gold2)}
.qz-opt.wrong{border-color:var(--verm);background:rgba(181,67,46,.12);color:#e6a596}
.qz-fb{margin-top:16px;font-size:13.5px;min-height:24px;color:var(--mut)}
.qz-fb b{color:var(--gold2);font-weight:500}
.qz-actions{margin-top:14px;display:flex;gap:12px;justify-content:flex-end}
.btn{background:none;border:1px solid var(--line2);color:var(--gold2);font:inherit;font-size:13px;letter-spacing:.14em;
  padding:9px 22px;border-radius:999px;cursor:pointer;transition:all .2s}
.btn:hover{border-color:var(--gold);background:rgba(201,169,97,.1)}
.btn.solid{border-color:var(--gold);background:rgba(201,169,97,.14)}
.qz-intro{display:flex;gap:30px;align-items:center;flex-wrap:wrap}
.qz-intro h3{font-family:var(--serif);font-weight:500;font-size:22px;letter-spacing:.1em;margin:0 0 8px}
.qz-intro p{margin:0;color:var(--mut);font-size:13.5px;max-width:520px}
.qz-res{display:flex;gap:34px;align-items:center;flex-wrap:wrap}
.score{font-family:var(--serif);font-size:56px;color:var(--gold2);line-height:1}
.score small{font-size:15px;color:var(--mut);font-family:var(--mono);letter-spacing:.1em}
.wrongs{margin:18px 0 0;padding:0;list-style:none;font-size:13.5px}
.wrongs li{padding:7px 0;border-bottom:1px solid rgba(201,169,97,.1)}
.wrongs a{color:var(--gold2)}

@media(max-width:760px){
  .hero{padding-top:104px}
  .seal{top:20px;right:14px;width:50px;height:50px;font-size:15px}
  .hero .kicker{font-size:10px;letter-spacing:.2em;padding:0 6px}
  .prob-h{flex-wrap:wrap;gap:8px 12px}
  .prob-h .chip{margin-left:0;order:3}
  .pno{font-size:24px;min-width:36px}
  .prob.done::after{top:16px;right:14px}
  .steps li .f{font-size:12.6px}
  .fx{font-size:12.6px}
  .qz-top{flex-wrap:wrap;gap:4px 14px}
  .shead{flex-wrap:wrap;gap:6px 12px}
  .shead .en{display:none}
  .qz{padding:22px 16px 20px}
  .qz-q{font-size:17px}
  .opts{margin-left:0}
  .steps{padding-left:10px}
}
@media print{body{background:#fff;color:#000}.top,.hero,.quiz,.know{display:none}}

/* ---------- footer ---------- */
footer{margin-top:70px;border-top:1px solid var(--line);padding:34px 0 60px;color:var(--mut);font-size:12.5px}
footer .src{display:grid;gap:6px}
footer b{color:var(--ink2);font-weight:500}
.katex{font-size:1.04em}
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
    document.getElementById("pbar").style.width=(n/20*100)+"%";
  }
  document.addEventListener("click",function(e){
    var b=e.target.closest(".know"); if(!b) return;
    var id=b.closest(".prob").dataset.id;
    if(done.has(id)) done.delete(id); else done.add(id);
    localStorage.setItem(KEY,JSON.stringify(Array.from(done)));
    paint();
  });
  paint();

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
    fig = F.FIGS[p["fig"]]()
    return (
        f'<article class="prob" id="{p["id"]}" data-id="{p["id"]}">'
        f'<div class="prob-h"><span class="pno">{int(p["no"]):02d}</span>'
        f'<div><h3>{p["topic"]}</h3><p>{p["prompt"]}</p></div>'
        f'<span class="chip">作業{"三" if p["hw"] == 3 else "四"} · {p["tag"]}</span></div>'
        f'<div class="prob-body"><figure class="fig">{fig}</figure>'
        f'<div><ol class="qlist">{"".join(qs)}</ol></div></div>'
        f'{notes}'
        f'<p class="tip"><b>重點</b>{subs(p["tip"])}</p>'
        f'<details class="sol"><summary>計算過程（老師解析）</summary><ol class="steps">{"".join(steps)}</ol></details>'
        f'<div class="prob-foot"><button class="know">標記：我會了</button></div>'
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
    for p in data.PROBLEMS:
        for q in p["qs"]:
            items.append(dict(pid=p["id"], pno=p["no"], hwlabel=("作業三" if p["hw"] == 3 else "作業四"),
                              topic=p["tag"], qn=q["n"], q=q["q"], opts=q["opts"], ans=q["ans"]))
    return json.dumps(items, ensure_ascii=False)


def build():
    hw3 = "".join(prob_html(p) for p in data.HW3)
    hw4 = "".join(prob_html(p) for p in data.HW4)
    templates = "".join(f'<template id="fig-{p["id"]}">{F.FIGS[p["fig"]]()}</template>' for p in data.PROBLEMS)
    doc = f"""<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>應用電子學（一）· 期末考 · 作業全解</title>
<meta name="description" content="逢甲光電二乙 115-1 應用電子學(一) 期末考複習：作業三、作業四 20 大題、67 小題，逐步計算過程、電路圖與模考。">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Serif+TC:wght@400;500;600&family=Inter:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/katex/katex.min.css">
<style>{CSS}</style>
</head>
<body>

<div class="top"><div class="top-in">
  <span class="brand">應用電子學 <i>（一）</i></span>
  <nav class="nav">
    <a href="#cheat">速記</a><a href="#scope">範圍</a><a href="#hw3">作業三</a><a href="#hw4">作業四</a><a href="#quiz">模考</a>
  </nav>
  <span class="prog">會了 <b id="pcount">0</b>/20</span>
  <span class="pbar" id="pbar"></span>
</div></div>

<header class="hero">
  <div class="seal">期末<br>必勝</div>
  <div class="kicker">Feng Chia University · 115-1 · 光電二乙</div>
  <h1>應用電子學<em>（一）</em></h1>
  <h2>期末考 · 作業全解</h2>
  <div class="rule"></div>
  <p class="lede">老師說期末大概率從作業出。這裡把第三次、第四次作業的每一大題、每一小題都拆開，
  電路圖重畫、計算過程照老師解析寫清楚，最後再做一份 10 題的隨機模考。</p>
  <div class="metas">
    <span><b>20</b>大題</span><span><b>67</b>小題</span><span><b>2</b>份作業</span><span><b>10</b>題模考</span>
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
    <div class="shead"><span class="no">03</span><h2>作業三 · BJT 偏壓與小訊號</h2><span class="en">ASSIGNMENT III</span></div>
    {hw3}
  </section>

  <section id="hw4">
    <div class="shead"><span class="no">04</span><h2>作業四 · FET 偏壓與小訊號</h2><span class="en">ASSIGNMENT IV</span></div>
    {hw4}
  </section>

  <section id="quiz">
    <div class="shead"><span class="no">05</span><h2>隨機模考</h2><span class="en">MOCK EXAM</span></div>
    <div class="quiz" id="quiz"></div>
  </section>

</main>

<footer><div class="wrap">
  <div class="src">
    <div><b>資料來源</b>　逢甲大學 iLearn「1151 應用電子學(一)(光電二乙)[2692]」公告與檔案：第三次作業、第四次作業（含老師答案卷）、作業三&amp;四解析影片。作業二全解另見 <a href="https://yuc64.github.io/electronics-assignment-2/">電子學作業 II 全解</a>。</div>
    <div><b>提醒</b>　本站為個人複習整理，非校方官方解答；少數小題答案卷與解析算法有出入，已在題目下方標示。考試請以老師課堂說明為準。</div>
  </div>
</div></footer>

{templates}

<script src="assets/katex/katex.min.js"></script>
<script src="assets/katex/contrib/auto-render.min.js"></script>
<script>window.__BANK={bank_json()};</script>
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

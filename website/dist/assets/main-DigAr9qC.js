(function(){const a=document.createElement("link").relList;if(a&&a.supports&&a.supports("modulepreload"))return;for(const s of document.querySelectorAll('link[rel="modulepreload"]'))e(s);new MutationObserver(s=>{for(const n of s)if(n.type==="childList")for(const c of n.addedNodes)c.tagName==="LINK"&&c.rel==="modulepreload"&&e(c)}).observe(document,{childList:!0,subtree:!0});function i(s){const n={};return s.integrity&&(n.integrity=s.integrity),s.referrerPolicy&&(n.referrerPolicy=s.referrerPolicy),s.crossOrigin==="use-credentials"?n.credentials="include":s.crossOrigin==="anonymous"?n.credentials="omit":n.credentials="same-origin",n}function e(s){if(s.ep)return;s.ep=!0;const n=i(s);fetch(s.href,n)}})();async function A(){const o=await fetch(new URL("data.json",document.baseURI),{cache:"no-store"});if(!o.ok)throw new Error(`HTTP ${o.status}`);const a=await o.json();if(a.schema!==1||!Array.isArray(a.claims))throw new Error("unexpected data shape");return a}function j(o,a,i,e){const s={schema:1,package_version:i.package_version,data_sha256:i.data_sha256,claim_ids:e,exported_at:new Date().toISOString(),...a},n=new Blob([JSON.stringify(s,null,1)],{type:"application/json"}),c=document.createElement("a");c.href=URL.createObjectURL(n),c.download=o,c.click(),URL.revokeObjectURL(c.href)}const D=window.matchMedia("(prefers-reduced-motion: reduce)");class q{constructor(a,i,e,s){this.steps=a,this.intervalMs=i,this.onStep=e,this.onState=s,document.addEventListener("visibilitychange",()=>{document.hidden&&this.pause()})}steps;intervalMs;onStep;onState;timer;step=0;play(){if(D.matches){this.jump(this.steps-1);return}this.timer===void 0&&(this.onState("playing"),this.timer=window.setInterval(()=>{if(this.step>=this.steps-1){this.stop("done");return}this.jump(this.step+1)},this.intervalMs))}pause(){this.timer!==void 0&&this.stop("paused")}reset(){this.stop("paused"),this.jump(0)}jump(a){this.step=Math.max(0,Math.min(a,this.steps-1)),this.onStep(this.step)}stop(a){window.clearInterval(this.timer),this.timer=void 0,this.onState(a)}}function _(o,a){try{const i=localStorage.getItem(o);if(!i)return a;const e=JSON.parse(i);return typeof e=="object"&&e!==null?{...a,...e}:a}catch{return a}}function T(o,a){try{localStorage.setItem(o,JSON.stringify(a))}catch{}}const L="oup-pool-bench",b=document.querySelector("#status"),E=document.querySelector("#error"),u=document.querySelector("#app");function d(o){return o.replace(/[&<>"]/g,a=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"})[a])}function B(o){const a=new Map(o.claims.map(t=>[t.id,t])),i=(t,m)=>{const g=a.get(t);if(!g||g.display_values[m]===void 0)throw new Error(`claim ${t} value ${m} missing`);return g.display_values[m]},e=(t,m)=>`<span class="fig">${d(i(t,m))}</span>`,s=o.cases,n=o.chart;if(!Array.isArray(s)||s.length===0||!Array.isArray(n))throw new Error("unexpected data shape");const c=Number(i("C2",2)),S=Number(i("C2",3)),p=s[0];u.innerHTML=`
  <section class="split" aria-labelledby="q">
    <div class="lead">
      <h1 id="q">How much faster is OUP when the solver shortlist is already strong?</h1>
      <p><strong>OUP was faster on all ten MiniSat pools. Its speedup was smaller on the five shortlists drawn from top configurations.</strong></p>
      <p class="lede">OUP and UP are two procedures that run solver configurations on test instances until they can name one whose utility is within a set gap of the best. Graham and Leyton-Brown report that OUP gets there with far fewer CPU days. We asked whether that saving depends on how many clearly worse configurations the pool holds.</p>
      <dl class="pair-list facts">
        <dt>The paper's setting, rerun here</dt>
        <dd>On the full pool of ${e("C8",0)} minisat configurations, OUP needed ${e("C8",3)} CPU days and UP ${e("C8",4)}, a ratio of ${e("C8",5)}.</dd>
        <dt>Our finding, pools of ${e("C1",1)}</dt>
        <dd>In ${e("C1",0)} of ${e("C1",0)} seeds, OUP's speedup was smaller on a pool of near-optimal configurations than on a random pool. Mean D ${e("C2",0)}, 95 percent interval ${e("C2",2)} to ${e("C2",3)}.</dd>
        <dt>Control, random pools of ${e("C1",1)}</dt>
        <dd>OUP was ${e("C5",0)} to ${e("C5",1)} times faster than UP on random pools and ${e("C5",2)} to ${e("C5",3)} times on top pools. OUP stayed faster on ${e("C5",4)} of ${e("C5",4)} pools.</dd>
      </dl>
      <p><a class="action" href="#bench">Open the seed bench</a></p>
    </div>
    <aside class="card punch" aria-labelledby="saved-h">
      <h2 id="saved-h">Saved case: seed <span class="fig">${p.seed}</span>, pools of ${e("C1",1)}</h2>
      <p class="muted">D is log10 of UP days over OUP days on the random pool, minus the same on the top pool. Above zero means OUP saved more on the random pool.</p>
      <p class="big"><span class="hole" aria-hidden="true"></span>D = <span class="fig">${d(p.D)}</span></p>
      <p class="muted">Evidence: <code>${d(p.record)}</code> (claim ${d(p.claim)})</p>
    </aside>
  </section>

  <section class="halves" aria-label="The paper and our study">
    <article class="card" aria-labelledby="paper-h">
      <h2 id="paper-h">The paper: full pool of ${e("C8",0)} minisat configurations, seed ${e("C8",1)}</h2>
      <h3>What it set out to do</h3>
      <p>Pick a solver configuration whose utility, a score that rewards fast runs, is provably close to the best, while spending as little total CPU time as possible. UP is the authors' earlier procedure; OUP is the paper's version, which drops clearly worse configurations early instead of running them further.</p>
      <h3>Method in plain terms</h3>
      <p>Both procedures replay recorded runtimes, raise the per-run time cap as they go and keep confidence bounds on each configuration's utility. The bill is the sum of CPU days the runs would have taken.</p>
      <h3>What we reproduced and how close we came</h3>
      <p>With our own implementation on the authors' public minisat data, seed ${e("C8",1)}, OUP reached gap ${e("C8",2)} in ${e("C8",3)} CPU days against ${e("C8",4)} for UP under the log-Laplace utility (ratio ${e("C8",5)}), and ${e("C8",6)} against ${e("C8",7)} under the uniform utility (ratio ${e("C8",8)}). All four times sit within a factor of ${e("C8",9)} of values read by eye from Figure ${e("C8",10)}. A clean rerun of seed ${e("C12",0)} is unrun.</p>
    </article>
    <article class="card" aria-labelledby="ours-h">
      <h2 id="ours-h">Our extension: pools of ${e("C1",1)} configurations, ${e("C1",0)} seeds</h2>
      <h3>The test</h3>
      <p>Each seed draws two pools of ${e("C11",3)} from the ${e("C11",0)} configurations by ${e("C11",1)} instances (runtimes capped at ${e("C11",2)} s): one at random, one from the top ${e("C11",4)} by true utility. Both procedures run on both pools with the same instance order.</p>
      <h3>Result on pools of ${e("C1",1)}</h3>
      <p>Mean D was ${e("C2",0)} (SD ${e("C2",1)}), 95 percent interval ${e("C2",2)} to ${e("C2",3)}, one-sided paired t test t = ${e("C2",4)}, df ${e("C2",5)}, p = ${e("C2",6)}. So the random-pool speedup is about ${e("C4",0)} times the top-pool speedup. OUP needed ${e("C6",0)} to ${e("C6",1)} CPU days on random pools and ${e("C6",2)} to ${e("C6",3)} on top pools; UP needed ${e("C6",4)} to ${e("C6",5)} and ${e("C6",6)} to ${e("C6",7)}. The shrink comes from OUP slowing down on the top pool.</p>
      <h3>Why, on the random pools</h3>
      <p>OUP spent ${e("C7",0)} to ${e("C7",1)} of its time on configurations more than ${e("C7",2)} below the best, against ${e("C7",3)} to ${e("C7",4)} for UP. A top pool has no such configurations to drop.</p>
      <p class="muted">This is a difference in setup, not a contradiction: OUP is still faster on every pool.</p>
    </article>
  </section>

  <section class="card" aria-labelledby="chart-h">
    <h2 id="chart-h">CPU days to gap ${e("C8",2)}: full pool of ${e("C8",0)} and pools of ${e("C1",1)}</h2>
    <p class="muted">Log scale. Each row is a punched range across ${e("C1",0)} seeds; the full-pool rows are single runs at seed ${e("C8",1)}. OUP in blue, UP in grey.</p>
    <div class="scroll-region" role="region" aria-label="CPU-day chart" tabindex="0">${I(n)}</div>
    <details id="chart-table"><summary>Chart as a table</summary>
      <div class="scroll-region" role="region" aria-label="Chart values table" tabindex="0"><table><thead><tr><th scope="col">Procedure</th><th scope="col">Pool</th><th scope="col">CPU days</th><th scope="col">Claim</th></tr></thead>
      <tbody>${n.map(t=>`<tr><td>${t.procedure}</td><td>${M(t.pool)}</td><td class="fig">${t.low===t.high?d(t.low):`${d(t.low)} to ${d(t.high)}`}</td><td>${t.claim}</td></tr>`).join("")}</tbody></table></div>
    </details>
  </section>

  <section id="bench" class="card bench" aria-labelledby="bench-h" tabindex="-1">
    <h2 id="bench-h">Seed bench: pools of ${e("C1",1)}, ${e("C1",0)} seeds</h2>
    <p class="muted">Pick a seed to read its evidence, compare it with another seed, then export a case card that <code>website/tools/check_export.py</code> checks against the data.</p>
    <div class="bench-grid">
      <div>
        <h3 id="seeds-h">Seeds</h3>
        <ul class="seed-list" aria-labelledby="seeds-h">${s.map(t=>`<li><button type="button" class="seed" data-seed="${t.seed}" aria-pressed="false"><span class="hole" aria-hidden="true"></span>seed <span class="fig">${t.seed}</span></button></li>`).join("")}</ul>
        <div class="play-row">
          <button type="button" id="play">Step through seeds</button>
          <button type="button" id="pause">Pause</button>
          <span id="playstate" aria-live="polite">paused</span>
        </div>
      </div>
      <div>
        <h3>Evidence sheet</h3>
        <dl id="evidence" class="pair-list"></dl>
        <label for="compare">Compare with</label>
        <select id="compare">${s.map(t=>`<option value="${t.seed}">seed ${t.seed}</option>`).join("")}</select>
        <p id="result" aria-live="polite"></p>
        <button type="button" id="export" class="primary">Export case card</button>
      </div>
    </div>
  </section>

  <section class="card" aria-labelledby="more-h">
    <h2 id="more-h">Methods, limits, evidence and sources</h2>
    <details id="methods"><summary>Methods and limits</summary>
      <ul>
        <li>One solver (minisat), one utility (log-Laplace), one pool size (${e("C11",3)}) and one rule for the near-optimal pool (draw from the top ${e("C11",4)}). Nothing here covers the CPLEX data, the uniform utility in the extension, or the infinite-space procedure.</li>
        <li>${e("C1",0)} seeds. The interval ${e("C2",2)} to ${e("C2",3)} is wide in relative terms.</li>
        <li>OUP and UP are a reimplementation checked against the paper's figure, not against the authors' code, which carries no license and is not included.</li>
        <li>OUP times are read from a trace logged at fixed intervals, so each can overstate the exact crossing time slightly.</li>
        <li>The top pool needs the true utilities to build, so a user could not form it in practice; it isolates the effect of pool composition.</li>
      </ul>
    </details>
    <details><summary>Evidence and checks</summary>
      <ul class="claims">${o.claims.map(t=>`<li><span class="fig">${d(t.id)}</span> ${d(t.text)} <span class="muted tag">${d(String(t.label??""))}</span></li>`).join("")}</ul>
      <p class="muted">Data file hash <code class="hash">${d(o.data_sha256)}</code></p>
    </details>
    <details><summary>Sources and licenses</summary>
      <ul>
        <li>Paper: Graham and Leyton-Brown, "Utilitarian Algorithm Configuration for Infinite Parameter Spaces", <a href="https://arxiv.org/abs/2405.18246">arXiv abs page</a>.</li>
        <li>Data: the minisat CNFuzzDD runtime table from the authors' public dataset archive linked from the paper's code repository; no license stated, used for research replay only.</li>
        <li>Code: the authors' repository has no license file, so this study reimplements OUP and UP from the paper and copies none of it.</li>
        <li>Design reference: Unslop by Damir Sokolovsky, CC BY 4.0.</li>
      </ul>
    </details>
  </section>`;const y=[...u.querySelectorAll("button.seed")],C=u.querySelector("#compare"),U=u.querySelector("#evidence"),x=u.querySelector("#result"),l=u.querySelector("#play"),v=u.querySelector("#pause"),$=u.querySelector("#playstate"),w=_(L,{seed:p.seed,compare:s[s.length-1].seed}),f=t=>s.find(m=>m.seed===Number(t))??p;let r=f(w.seed),h=f(w.compare);const k=t=>Number(t)<c?"below":Number(t)>S?"above":"inside";function P(){y.forEach(g=>g.setAttribute("aria-pressed",String(Number(g.dataset.seed)===r.seed))),U.innerHTML=`
      <dt>Seed</dt><dd class="fig">${r.seed}</dd>
      <dt>D (claim ${d(r.claim)})</dt><dd class="fig">${d(r.D)}</dd>
      <dt>Against the interval</dt><dd>${k(r.D)} the 95 percent interval ${d(i("C2",2))} to ${d(i("C2",3))}</dd>
      <dt>Seed record</dt><dd><code>${d(r.record)}</code></dd>
      <dt>Record sha256</dt><dd><code class="hash">${d(r.record_sha256)}</code></dd>
      <dt>Run receipt</dt><dd><code>${d(r.receipt)}</code></dd>`,C.value=String(h.seed);const t=Number(r.D),m=Number(h.D);x.textContent=h.seed===r.seed?`Seed ${r.seed} against itself: pick a different seed to compare`:`Seed ${r.seed}: D ${r.D}; seed ${h.seed}: D ${h.D}. ${t>m?`Seed ${r.seed} shows the larger shrink`:t<m?`Seed ${h.seed} shows the larger shrink`:"Equal shrink"}; both are above zero.`,T(L,{seed:r.seed,compare:h.seed})}y.forEach(t=>t.addEventListener("click",()=>{r=f(Number(t.dataset.seed)),P()})),C.addEventListener("change",()=>{h=f(Number(C.value)),P()});const O=new q(s.length,1200,t=>{r=s[t],P()},t=>{$.textContent=t});l.hidden=D.matches,v.hidden=D.matches,l.addEventListener("click",()=>{O.reset(),O.play()}),v.addEventListener("click",()=>O.pause()),u.querySelector("#export").addEventListener("click",()=>{j(`case-card-seed-${r.seed}.json`,{kind:"pool-composition case card",setting:"pools of 100 minisat configurations, random against drawn from the top 150",seed:r.seed,D:r.D,record:r.record,record_sha256:r.record_sha256,interval:[i("C2",2),i("C2",3)],position:k(r.D),compare_seed:h.seed,compare_D:h.D},o,["C1","C2","C3"])}),P()}function M(o){return o==="full"?"full pool":o==="top"?"top pools":"random pools"}function I(o){const c=Math.log10(10),S=Math.log10(3e3),p=l=>168+(Math.log10(Number(l.replace(/,/g,"")))-c)/(S-c)*528,y=28+o.length*44+24,U=[10,30,100,300,1e3,3e3].map(l=>`<line x1="${p(String(l))}" x2="${p(String(l))}" y1="20" y2="${y-24}" class="grid"/><text x="${p(String(l))}" y="16" class="tick" text-anchor="middle">${l}</text>`).join(""),x=o.map((l,v)=>{const $=28+v*44+22,w=l.procedure==="OUP"?"oup":"up",f=p(l.low),r=p(l.high),h=`${l.procedure}, ${M(l.pool)}`;return`<g class="${w}"><text x="156" y="${$+5}" text-anchor="end" class="lab">${h}</text>
      <line x1="${f}" x2="${r}" y1="${$}" y2="${$}" class="bar"/>
      <circle cx="${f}" cy="${$}" r="6" class="punch-hole"/>${r-f>1?`<circle cx="${r}" cy="${$}" r="6" class="punch-hole"/>`:""}</g>`}).join("");return`<svg viewBox="0 0 720 ${y}" role="img" aria-label="CPU days to gap 0.09 per procedure and pool on a log scale; the table below lists every value" class="chart">${U}${x}<text x="696" y="${y-4}" text-anchor="end" class="tick">CPU days, log scale</text></svg>`}async function N(){b.setAttribute("aria-busy","true"),b.textContent="Loading saved results",E.hidden=!0,u.hidden=!0;try{const o=await A();B(o),u.hidden=!1,u.setAttribute("data-ready",""),b.setAttribute("aria-busy","false"),b.textContent="Saved results loaded"}catch{b.setAttribute("aria-busy","false"),b.textContent="",E.hidden=!1}}document.querySelector("#retry").addEventListener("click",()=>{N()});N();

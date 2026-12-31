import "./base.css";
import "./site.css";
import { loadData, type StudyData } from "./data";
import { downloadJson } from "./export";
import { Playback, reducedMotion } from "./playback";
import { readPrefs, writePrefs } from "./prefs";

interface Case { seed: number; D: string; claim: string; record: string; record_sha256: string; receipt: string }
interface Row { procedure: string; pool: string; low: string; high: string; claim: string }

const PREFS_KEY = "oup-pool-bench";
const status = document.querySelector<HTMLElement>("#status")!;
const errorBox = document.querySelector<HTMLElement>("#error")!;
const app = document.querySelector<HTMLElement>("#app")!;

function esc(s: string): string {
  return s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]!);
}

function render(data: StudyData): void {
  const claims = new Map(data.claims.map((c) => [c.id, c]));
  const v = (id: string, i: number): string => {
    const c = claims.get(id);
    if (!c || c.display_values[i] === undefined) throw new Error(`claim ${id} value ${i} missing`);
    return c.display_values[i];
  };
  const fig = (id: string, i: number): string => `<span class="fig">${esc(v(id, i))}</span>`;
  const cases = data.cases as Case[];
  const rows = data.chart as Row[];
  if (!Array.isArray(cases) || cases.length === 0 || !Array.isArray(rows)) throw new Error("unexpected data shape");
  const lo = Number(v("C2", 2));
  const hi = Number(v("C2", 3));
  const saved = cases[0];

  app.innerHTML = `
  <section class="split" aria-labelledby="q">
    <div class="lead">
      <h1 id="q">How much faster is OUP when the solver shortlist is already strong?</h1>
      <p><strong>OUP was faster on all ten MiniSat pools. Its speedup was smaller on the five shortlists drawn from top configurations.</strong></p>
      <p class="lede">OUP and UP are two procedures that run solver configurations on test instances until they can name one whose utility is within a set gap of the best. Graham and Leyton-Brown report that OUP gets there with far fewer CPU days. We asked whether that saving depends on how many clearly worse configurations the pool holds.</p>
      <dl class="pair-list facts">
        <dt>The paper's setting, rerun here</dt>
        <dd>On the full pool of ${fig("C8", 0)} minisat configurations, OUP needed ${fig("C8", 3)} CPU days and UP ${fig("C8", 4)}, a ratio of ${fig("C8", 5)}.</dd>
        <dt>Our finding, pools of ${fig("C1", 1)}</dt>
        <dd>In ${fig("C1", 0)} of ${fig("C1", 0)} seeds, OUP's speedup was smaller on a pool of near-optimal configurations than on a random pool. Mean D ${fig("C2", 0)}, 95 percent interval ${fig("C2", 2)} to ${fig("C2", 3)}.</dd>
        <dt>Control, random pools of ${fig("C1", 1)}</dt>
        <dd>OUP was ${fig("C5", 0)} to ${fig("C5", 1)} times faster than UP on random pools and ${fig("C5", 2)} to ${fig("C5", 3)} times on top pools. OUP stayed faster on ${fig("C5", 4)} of ${fig("C5", 4)} pools.</dd>
      </dl>
      <p><a class="action" href="#bench">Open the seed bench</a></p>
    </div>
    <aside class="card punch" aria-labelledby="saved-h">
      <h2 id="saved-h">Saved case: seed <span class="fig">${saved.seed}</span>, pools of ${fig("C1", 1)}</h2>
      <p class="muted">D is log10 of UP days over OUP days on the random pool, minus the same on the top pool. Above zero means OUP saved more on the random pool.</p>
      <p class="big"><span class="hole" aria-hidden="true"></span>D = <span class="fig">${esc(saved.D)}</span></p>
      <p class="muted">Evidence: <code>${esc(saved.record)}</code> (claim ${esc(saved.claim)})</p>
    </aside>
  </section>

  <section class="halves" aria-label="The paper and our study">
    <article class="card" aria-labelledby="paper-h">
      <h2 id="paper-h">The paper: full pool of ${fig("C8", 0)} minisat configurations, seed ${fig("C8", 1)}</h2>
      <h3>What it set out to do</h3>
      <p>Pick a solver configuration whose utility, a score that rewards fast runs, is provably close to the best, while spending as little total CPU time as possible. UP is the authors' earlier procedure; OUP is the paper's version, which drops clearly worse configurations early instead of running them further.</p>
      <h3>Method in plain terms</h3>
      <p>Both procedures replay recorded runtimes, raise the per-run time cap as they go and keep confidence bounds on each configuration's utility. The bill is the sum of CPU days the runs would have taken.</p>
      <h3>What we reproduced and how close we came</h3>
      <p>With our own implementation on the authors' public minisat data, seed ${fig("C8", 1)}, OUP reached gap ${fig("C8", 2)} in ${fig("C8", 3)} CPU days against ${fig("C8", 4)} for UP under the log-Laplace utility (ratio ${fig("C8", 5)}), and ${fig("C8", 6)} against ${fig("C8", 7)} under the uniform utility (ratio ${fig("C8", 8)}). All four times sit within a factor of ${fig("C8", 9)} of values read by eye from Figure ${fig("C8", 10)}. A clean rerun of seed ${fig("C12", 0)} is unrun.</p>
    </article>
    <article class="card" aria-labelledby="ours-h">
      <h2 id="ours-h">Our extension: pools of ${fig("C1", 1)} configurations, ${fig("C1", 0)} seeds</h2>
      <h3>The test</h3>
      <p>Each seed draws two pools of ${fig("C11", 3)} from the ${fig("C11", 0)} configurations by ${fig("C11", 1)} instances (runtimes capped at ${fig("C11", 2)} s): one at random, one from the top ${fig("C11", 4)} by true utility. Both procedures run on both pools with the same instance order.</p>
      <h3>Result on pools of ${fig("C1", 1)}</h3>
      <p>Mean D was ${fig("C2", 0)} (SD ${fig("C2", 1)}), 95 percent interval ${fig("C2", 2)} to ${fig("C2", 3)}, one-sided paired t test t = ${fig("C2", 4)}, df ${fig("C2", 5)}, p = ${fig("C2", 6)}. So the random-pool speedup is about ${fig("C4", 0)} times the top-pool speedup. OUP needed ${fig("C6", 0)} to ${fig("C6", 1)} CPU days on random pools and ${fig("C6", 2)} to ${fig("C6", 3)} on top pools; UP needed ${fig("C6", 4)} to ${fig("C6", 5)} and ${fig("C6", 6)} to ${fig("C6", 7)}. The shrink comes from OUP slowing down on the top pool.</p>
      <h3>Why, on the random pools</h3>
      <p>OUP spent ${fig("C7", 0)} to ${fig("C7", 1)} of its time on configurations more than ${fig("C7", 2)} below the best, against ${fig("C7", 3)} to ${fig("C7", 4)} for UP. A top pool has no such configurations to drop.</p>
      <p class="muted">This is a difference in setup, not a contradiction: OUP is still faster on every pool.</p>
    </article>
  </section>

  <section class="card" aria-labelledby="chart-h">
    <h2 id="chart-h">CPU days to gap ${fig("C8", 2)}: full pool of ${fig("C8", 0)} and pools of ${fig("C1", 1)}</h2>
    <p class="muted">Log scale. Each row is a punched range across ${fig("C1", 0)} seeds; the full-pool rows are single runs at seed ${fig("C8", 1)}. OUP in blue, UP in grey.</p>
    <div class="scroll-region" role="region" aria-label="CPU-day chart" tabindex="0">${chart(rows)}</div>
    <details id="chart-table"><summary>Chart as a table</summary>
      <div class="scroll-region" role="region" aria-label="Chart values table" tabindex="0"><table><thead><tr><th scope="col">Procedure</th><th scope="col">Pool</th><th scope="col">CPU days</th><th scope="col">Claim</th></tr></thead>
      <tbody>${rows.map((r) => `<tr><td>${r.procedure}</td><td>${poolName(r.pool)}</td><td class="fig">${r.low === r.high ? esc(r.low) : `${esc(r.low)} to ${esc(r.high)}`}</td><td>${r.claim}</td></tr>`).join("")}</tbody></table></div>
    </details>
  </section>

  <section id="bench" class="card bench" aria-labelledby="bench-h" tabindex="-1">
    <h2 id="bench-h">Seed bench: pools of ${fig("C1", 1)}, ${fig("C1", 0)} seeds</h2>
    <p class="muted">Pick a seed to read its evidence, compare it with another seed, then export a case card that <code>website/tools/check_export.py</code> checks against the data.</p>
    <div class="bench-grid">
      <div>
        <h3 id="seeds-h">Seeds</h3>
        <ul class="seed-list" aria-labelledby="seeds-h">${cases.map((c) => `<li><button type="button" class="seed" data-seed="${c.seed}" aria-pressed="false"><span class="hole" aria-hidden="true"></span>seed <span class="fig">${c.seed}</span></button></li>`).join("")}</ul>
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
        <select id="compare">${cases.map((c) => `<option value="${c.seed}">seed ${c.seed}</option>`).join("")}</select>
        <p id="result" aria-live="polite"></p>
        <button type="button" id="export" class="primary">Export case card</button>
      </div>
    </div>
  </section>

  <section class="card" aria-labelledby="more-h">
    <h2 id="more-h">Methods, limits, evidence and sources</h2>
    <details id="methods"><summary>Methods and limits</summary>
      <ul>
        <li>One solver (minisat), one utility (log-Laplace), one pool size (${fig("C11", 3)}) and one rule for the near-optimal pool (draw from the top ${fig("C11", 4)}). Nothing here covers the CPLEX data, the uniform utility in the extension, or the infinite-space procedure.</li>
        <li>${fig("C1", 0)} seeds. The interval ${fig("C2", 2)} to ${fig("C2", 3)} is wide in relative terms.</li>
        <li>OUP and UP are a reimplementation checked against the paper's figure, not against the authors' code, which carries no license and is not included.</li>
        <li>OUP times are read from a trace logged at fixed intervals, so each can overstate the exact crossing time slightly.</li>
        <li>The top pool needs the true utilities to build, so a user could not form it in practice; it isolates the effect of pool composition.</li>
      </ul>
    </details>
    <details><summary>Evidence and checks</summary>
      <ul class="claims">${data.claims.map((c) => `<li><span class="fig">${esc(c.id)}</span> ${esc(c.text)} <span class="muted tag">${esc(String((c as { label?: string }).label ?? ""))}</span></li>`).join("")}</ul>
      <p class="muted">Data file hash <code class="hash">${esc(data.data_sha256)}</code></p>
    </details>
    <details><summary>Sources and licenses</summary>
      <ul>
        <li>Paper: Graham and Leyton-Brown, "Utilitarian Algorithm Configuration for Infinite Parameter Spaces", <a href="https://arxiv.org/abs/2405.18246">arXiv abs page</a>.</li>
        <li>Data: the minisat CNFuzzDD runtime table from the authors' public dataset archive linked from the paper's code repository; no license stated, used for research replay only.</li>
        <li>Code: the authors' repository has no license file, so this study reimplements OUP and UP from the paper and copies none of it.</li>
        <li>Design reference: Unslop by Damir Sokolovsky, CC BY 4.0.</li>
      </ul>
    </details>
  </section>`;

  const buttons = [...app.querySelectorAll<HTMLButtonElement>("button.seed")];
  const compare = app.querySelector<HTMLSelectElement>("#compare")!;
  const evidence = app.querySelector<HTMLElement>("#evidence")!;
  const result = app.querySelector<HTMLElement>("#result")!;
  const playBtn = app.querySelector<HTMLButtonElement>("#play")!;
  const pauseBtn = app.querySelector<HTMLButtonElement>("#pause")!;
  const playstate = app.querySelector<HTMLElement>("#playstate")!;
  const prefs = readPrefs(PREFS_KEY, { seed: saved.seed, compare: cases[cases.length - 1].seed });
  const find = (seed: number): Case => cases.find((c) => c.seed === Number(seed)) ?? saved;
  let current = find(prefs.seed);
  let other = find(prefs.compare);
  const where = (d: string): string => (Number(d) < lo ? "below" : Number(d) > hi ? "above" : "inside");

  function show(): void {
    buttons.forEach((b) => b.setAttribute("aria-pressed", String(Number(b.dataset.seed) === current.seed)));
    evidence.innerHTML = `
      <dt>Seed</dt><dd class="fig">${current.seed}</dd>
      <dt>D (claim ${esc(current.claim)})</dt><dd class="fig">${esc(current.D)}</dd>
      <dt>Against the interval</dt><dd>${where(current.D)} the 95 percent interval ${esc(v("C2", 2))} to ${esc(v("C2", 3))}</dd>
      <dt>Seed record</dt><dd><code>${esc(current.record)}</code></dd>
      <dt>Record sha256</dt><dd><code class="hash">${esc(current.record_sha256)}</code></dd>
      <dt>Run receipt</dt><dd><code>${esc(current.receipt)}</code></dd>`;
    compare.value = String(other.seed);
    const a = Number(current.D);
    const b = Number(other.D);
    result.textContent = other.seed === current.seed
      ? `Seed ${current.seed} against itself: pick a different seed to compare`
      : `Seed ${current.seed}: D ${current.D}; seed ${other.seed}: D ${other.D}. ${a > b ? `Seed ${current.seed} shows the larger shrink` : a < b ? `Seed ${other.seed} shows the larger shrink` : "Equal shrink"}; both are above zero.`;
    writePrefs(PREFS_KEY, { seed: current.seed, compare: other.seed });
  }
  buttons.forEach((b) => b.addEventListener("click", () => { current = find(Number(b.dataset.seed)); show(); }));
  compare.addEventListener("change", () => { other = find(Number(compare.value)); show(); });

  const playback = new Playback(cases.length, 1200, (i) => { current = cases[i]; show(); }, (s) => { playstate.textContent = s; });
  playBtn.hidden = reducedMotion.matches;
  pauseBtn.hidden = reducedMotion.matches;
  playBtn.addEventListener("click", () => { playback.reset(); playback.play(); });
  pauseBtn.addEventListener("click", () => playback.pause());

  app.querySelector("#export")!.addEventListener("click", () => {
    downloadJson(`case-card-seed-${current.seed}.json`, {
      kind: "pool-composition case card",
      setting: "pools of 100 minisat configurations, random against drawn from the top 150",
      seed: current.seed, D: current.D, record: current.record, record_sha256: current.record_sha256,
      interval: [v("C2", 2), v("C2", 3)], position: where(current.D),
      compare_seed: other.seed, compare_D: other.D,
    }, data, ["C1", "C2", "C3"]);
  });
  show();
}

function poolName(pool: string): string {
  return pool === "full" ? "full pool" : pool === "top" ? "top pools" : "random pools";
}

function chart(rows: Row[]): string {
  const W = 720, left = 168, right = 24, rowH = 44, top = 28;
  const min = Math.log10(10), max = Math.log10(3000);
  const x = (d: string): number => left + ((Math.log10(Number(d.replace(/,/g, ""))) - min) / (max - min)) * (W - left - right);
  const H = top + rows.length * rowH + 24;
  const ticks = [10, 30, 100, 300, 1000, 3000];
  const grid = ticks.map((t) => `<line x1="${x(String(t))}" x2="${x(String(t))}" y1="${top - 8}" y2="${H - 24}" class="grid"/><text x="${x(String(t))}" y="${top - 12}" class="tick" text-anchor="middle">${t}</text>`).join("");
  const marks = rows.map((r, i) => {
    const y = top + i * rowH + rowH / 2;
    const cls = r.procedure === "OUP" ? "oup" : "up";
    const x1 = x(r.low), x2 = x(r.high);
    const label = `${r.procedure}, ${poolName(r.pool)}`;
    return `<g class="${cls}"><text x="${left - 12}" y="${y + 5}" text-anchor="end" class="lab">${label}</text>
      <line x1="${x1}" x2="${x2}" y1="${y}" y2="${y}" class="bar"/>
      <circle cx="${x1}" cy="${y}" r="6" class="punch-hole"/>${x2 - x1 > 1 ? `<circle cx="${x2}" cy="${y}" r="6" class="punch-hole"/>` : ""}</g>`;
  }).join("");
  return `<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="CPU days to gap 0.09 per procedure and pool on a log scale; the table below lists every value" class="chart">${grid}${marks}<text x="${W - right}" y="${H - 4}" text-anchor="end" class="tick">CPU days, log scale</text></svg>`;
}

async function start(): Promise<void> {
  status.setAttribute("aria-busy", "true");
  status.textContent = "Loading saved results";
  errorBox.hidden = true;
  app.hidden = true;
  try {
    const data = await loadData();
    render(data);
    app.hidden = false;
    app.setAttribute("data-ready", "");
    status.setAttribute("aria-busy", "false");
    status.textContent = "Saved results loaded";
  } catch {
    status.setAttribute("aria-busy", "false");
    status.textContent = "";
    errorBox.hidden = false;
  }
}

document.querySelector("#retry")!.addEventListener("click", () => void start());
void start();

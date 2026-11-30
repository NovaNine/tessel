// Rule 90 on rings of different widths: an explorer and a chart of cycle lengths.
//
// Usage in a post (both read the same precomputed data, made by research/rule90-rings/):
//
//   <figure class="live" data-ring-explorer data-src="/data/rule90-rings.json" data-n="37">
//     <canvas width="384" height="288"></canvas>
//     <div class="controls"></div>
//     <p class="readout"></p>
//   </figure>
//
//   <figure class="live" data-ring-chart data-src="/data/rule90-rings.json">
//     <div class="chart"></div>
//   </figure>
//   <script type="module" src="/js/rule90-rings.js"></script>
//
// Rule 90: each cell becomes the XOR of its two neighbours. The ring wraps around.
// The explorer draws one row per step, top to bottom. The chart is one bar per width.

const css = (name, fallback) =>
  getComputedStyle(document.documentElement).getPropertyValue(name).trim() || fallback;
const fmt = (x) => x.toLocaleString("en-US");

function step(row) {
  const n = row.length, next = new Uint8Array(n);
  for (let i = 0; i < n; i++) next[i] = row[(i - 1 + n) % n] ^ row[(i + 1) % n];
  return next;
}

/** Plain-language summary of one width, from the precomputed record. */
function describe(rec) {
  if (rec.dies) {
    return `Width ${rec.n}: a power of two. Every starting row is wiped out by step ${rec.transient}.`;
  }
  const settle = rec.transient === 1 ? "after 1 step" : `within ${rec.transient} steps`;
  return `Width ${rec.n}: every row settles into a cycle ${settle}, and no cycle is longer than ` +
    `${fmt(rec.cycle)} step${rec.cycle === 1 ? "" : "s"}.`;
}

async function mountExplorer(fig) {
  const data = await (await fetch(fig.dataset.src)).json();
  const byN = new Map(data.rings.map((r) => [r.n, r]));
  const canvas = fig.querySelector("canvas");
  const readout = fig.querySelector(".readout");
  const controls = fig.querySelector(".controls");
  let n = Number(fig.dataset.n ?? 37);
  let row0 = null;

  controls.innerHTML = `
    <label>width <input type="range" min="3" max="64" value="${n}"> <output>${n}</output></label>
    <button type="button" data-act="prev">−</button>
    <button type="button" data-act="next">+</button>
    <button type="button" data-act="new">new random row</button>`;
  const slider = controls.querySelector("input");
  const out = controls.querySelector("output");

  const randomRow = () => Uint8Array.from({ length: n }, () => (Math.random() < 0.5 ? 1 : 0));

  function draw() {
    const ctx = canvas.getContext("2d");
    const { width: W, height: H } = canvas;
    const size = Math.max(1, Math.min(12, Math.floor(W / n)));
    const rows = Math.floor(H / size);
    const x0 = Math.floor((W - size * n) / 2);
    ctx.clearRect(0, 0, W, H);

    // Faint band showing the ring's extent, so a dead (all-white) ring is still visible.
    ctx.fillStyle = css("--accent-soft", "#e3ecdf");
    ctx.fillRect(x0, 0, size * n, rows * size);

    // Draw, and note the first row that repeats an earlier one (if it happens on screen).
    const seen = new Map();
    let row = row0, repeat = null;
    ctx.fillStyle = css("--ink", "#000");
    for (let y = 0; y < rows; y++) {
      const key = row.join("");
      if (repeat === null && seen.has(key)) repeat = { at: y, of: seen.get(key) };
      if (!seen.has(key)) seen.set(key, y);
      for (let x = 0; x < n; x++) if (row[x]) ctx.fillRect(x0 + x * size, y * size, size, size);
      row = step(row);
    }
    if (repeat) {
      ctx.fillStyle = css("--accent", "#2f6a46");
      ctx.fillRect(x0 - 6, repeat.at * size, size * n + 12, 2);
    }

    const rec = byN.get(n);
    let shown = "";
    if (repeat) {
      const len = repeat.at - repeat.of;
      shown = ` Here, step ${repeat.at} repeats step ${repeat.of} exactly (green line): a cycle of ${len}.`;
      if (rec.dies) shown = ` Here, it is blank from step ${repeat.of} (green line).`;
    } else {
      shown = ` Here, no row repeats within the ${rows} steps shown.`;
    }
    readout.textContent = describe(rec) + shown;
  }

  const set = (v) => {
    n = Math.max(3, Math.min(64, v));
    slider.value = n; out.value = n;
    row0 = randomRow();
    draw();
  };
  slider.addEventListener("input", () => set(Number(slider.value)));
  controls.querySelector('[data-act="prev"]').addEventListener("click", () => set(n - 1));
  controls.querySelector('[data-act="next"]').addEventListener("click", () => set(n + 1));
  controls.querySelector('[data-act="new"]').addEventListener("click", () => { row0 = randomRow(); draw(); });
  matchMedia("(prefers-color-scheme: dark)").addEventListener("change", draw);
  set(n);
}

/** Bar chart of the longest cycle for each width, log scale. SVG, theme-aware via CSS variables. */
async function mountChart(fig) {
  const data = await (await fetch(fig.dataset.src)).json();
  const rings = data.rings;
  const box = fig.querySelector(".chart");
  const W = 640, H = 300, left = 44, right = 8, top = 12, bottom = 34;
  const plotW = W - left - right, plotH = H - top - bottom;
  const maxExp = 10;                                   // 10^10 is above the largest cycle (~1.07e9)
  const y = (v) => top + plotH - (Math.log10(v) / maxExp) * plotH;
  const slot = plotW / rings.length, barW = Math.max(2, slot - 2);   // 2px gap between bars
  const xOf = (i) => left + i * slot + 1;
  const ns = "http://www.w3.org/2000/svg";
  const el = (tag, attrs, text) => {
    const e = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (text !== undefined) e.textContent = text;
    return e;
  };

  const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, role: "img", class: "ring-chart",
    "aria-label": "Longest cycle length of rule 90 for each ring width from 3 to 64, on a log scale." });

  // Gridlines at powers of 10 (recessive), labelled on the left.
  for (let e = 0; e <= maxExp; e += 2) {
    const gy = y(10 ** e);
    svg.append(el("line", { x1: left, x2: W - right, y1: gy, y2: gy, class: "grid" }));
    svg.append(el("text", { x: left - 6, y: gy + 4, "text-anchor": "end", class: "tick" },
      e === 0 ? "1" : `10${String(e).replace(/./g, (d) => "⁰¹²³⁴⁵⁶⁷⁸⁹"[d])}`));
  }

  const tip = el("text", { x: left + 8, y: top + 14, class: "tip" }, "");
  rings.forEach((r, i) => {
    const x = xOf(i);
    const g = el("g", { class: r.dies ? "dies" : "bar" });
    if (r.dies) {
      // Powers of two have no cycle to speak of: everything dies. Mark them at the baseline.
      g.append(el("text", { x: x + barW / 2, y: top + plotH - 4, "text-anchor": "middle", class: "x" }, "×"));
    } else {
      const by = Math.min(y(r.cycle), top + plotH - 2);   // cycles of length 1 still get a visible stub
      g.append(el("rect", { x, y: by, width: barW, height: top + plotH - by, rx: 1.5 }));
    }
    // Generous invisible hit target for hover and focus.
    g.append(el("rect", { x: x - 1, y: top, width: slot, height: plotH, class: "hit" }));
    g.setAttribute("tabindex", "0");
    const label = r.dies
      ? `width ${r.n}: power of two, dies by step ${r.transient}`
      : `width ${r.n}: longest cycle ${fmt(r.cycle)} steps`;
    g.append(el("title", {}, label));
    const show = () => { tip.textContent = label; };
    g.addEventListener("mouseenter", show);
    g.addEventListener("focus", show);
    svg.append(g);
    if (r.n % 8 === 0 || r.n === 3) {
      svg.append(el("text", { x: x + barW / 2, y: H - bottom + 16, "text-anchor": "middle", class: "tick" }, r.n));
    }
  });
  svg.append(el("text", { x: left + plotW / 2, y: H - 4, "text-anchor": "middle", class: "tick" }, "ring width"));
  svg.append(tip);
  box.replaceChildren(svg);
}

document.querySelectorAll("figure[data-ring-explorer]").forEach(mountExplorer);
document.querySelectorAll("figure[data-ring-chart]").forEach(mountChart);

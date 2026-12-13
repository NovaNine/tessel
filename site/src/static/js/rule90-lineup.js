// "Spot the real one": rule 90 shortfalls at every odd ring width, real data hidden among random worlds.
//
// Usage in a post (data made by research/rule90-deficits/lineup_data.py):
//
//   <figure class="live" data-lineup data-src="/data/rule90-lineup.json" data-strips="6">
//     <div class="lineup"></div>
//     <div class="controls"></div>
//     <p class="readout"></p>
//   </figure>
//   <script type="module" src="/js/rule90-lineup.js"></script>
//
// Each strip has one cell per odd width 3..699. A cell is dark when rule 90, started from one black cell on a
// ring of that width, has a longest cycle shorter than its bound 2^s - 1. One strip is the real data. The others
// come from a null model: on each irreducible factor of each cyclotomic polynomial, the rule's multiplier T is
// replaced by a uniformly random element that generates the same field (as T does). Widths that share a
// divisor share those draws, so "111 is short because 37 is" happens in the fake strips too.
//
// No big integers are needed. For a factor whose field has 2^s_f elements, a random element's order loses each
// further power of a prime q dividing 2^s_f - 1 with probability 1/q (it is a q-th power, then a q^2-th, ...).
// A width n falls short iff for some prime q | 2^s(n) - 1, no factor's order carries the full power of q.

/** Mulberry32: small seeded PRNG, so a lineup can be re-dealt but each deal is self-consistent. */
function rng(seed) {
  return () => {
    seed = (seed + 0x6d2b79f5) | 0;
    let t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** One random world: for each width, is it short? */
function randomWorld(data, rand) {
  // For each d, for each factor: {q: v_q(order)} after random q-th-power losses.
  const vals = {};
  for (const [d, fields] of Object.entries(data.fields)) {
    vals[d] = fields.map((sf) => {
      // Rule 90's T generates its field, so redraw any element that lands in a proper subfield GF(2^k):
      // that's when its order divides 2^k - 1, i.e. no prime q appears to a higher power than in 2^k - 1.
      for (;;) {
        const v = {};
        for (const [q, e] of data.vq[sf]) {
          let k = 0;
          while (k < e && rand() < 1 / q) k++;
          v[q] = e - k;
        }
        if (!data.sub[sf].some((sub) => Object.entries(v).every(([q, x]) => x <= sub[q]))) return v;
      }
    });
  }
  return data.widths.map(([n, s]) => {
    const facs = data.divs[n].flatMap((d) => vals[d]);
    return data.vq[s].some(([q, e]) => facs.every((v) => (v[q] || 0) < e));
  });
}

async function mountLineup(fig) {
  const data = await (await fetch(fig.dataset.src)).json();
  const nStrips = Number(fig.dataset.strips || 6);
  const box = fig.querySelector(".lineup");
  const controls = fig.querySelector(".controls");
  const readout = fig.querySelector(".readout");
  const real = data.widths.map(([, , deficit]) => deficit > 1);
  const widths = data.widths.map(([n]) => n);

  controls.innerHTML = `<button type="button" data-act="reveal">Show me</button>
    <button type="button" data-act="deal">Deal again</button>`;
  let seed = (Math.random() * 2 ** 31) | 0, strips = [], realAt = 0, revealed = false;

  const ns = "http://www.w3.org/2000/svg";
  const el = (tag, attrs, text) => {
    const e = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs)) e.setAttribute(k, v);
    if (text !== undefined) e.textContent = text;
    return e;
  };

  function deal() {
    const rand = rng(seed++);
    realAt = Math.floor(rand() * nStrips);
    strips = [];
    for (let i = 0; i < nStrips; i++) strips.push(i === realAt ? real : randomWorld(data, rand));
    revealed = false;
    readout.textContent = "Which strip is rule 90? Click or tab to one, then press Enter.";
    draw(null);
  }

  function draw(picked) {
    // Wrap the 349 widths into rows of 35 so cells stay visible on a phone: each strip is a small block.
    const perRow = 35, cell = 6, gap = 1, rowsPer = Math.ceil(widths.length / perRow);
    const blockW = perRow * (cell + gap), blockH = rowsPer * (cell + gap);
    const cols = 2, padX = 24, padY = 30;
    const W = cols * blockW + (cols - 1) * padX, H = Math.ceil(nStrips / cols) * (blockH + padY);
    const svg = el("svg", { viewBox: `0 0 ${W} ${H}`, class: "lineup-svg", role: "group",
      "aria-label": `${nStrips} strips of odd ring widths 3 to 699; dark cells fall short of the bound.` });
    strips.forEach((strip, i) => {
      const x0 = (i % cols) * (blockW + padX), y0 = Math.floor(i / cols) * (blockH + padY) + 16;
      const count = strip.filter(Boolean).length;
      const isReal = i === realAt;
      const g = el("g", { class: "strip" + (revealed && isReal ? " real" : "") + (picked === i ? " picked" : ""),
        tabindex: "0", role: "button",
        "aria-label": `Strip ${String.fromCharCode(65 + i)}` + (revealed ? `: ${count} widths short` : "") });
      g.append(el("rect", { x: x0 - 3, y: y0 - 16, width: blockW + 5, height: blockH + 20, class: "frame", rx: 3 }));
      const label = revealed
        ? `${String.fromCharCode(65 + i)}: ${count} short${isReal ? " (rule 90)" : ""}`
        : String.fromCharCode(65 + i);      // counts stay hidden until the reveal: judge by eye first
      g.append(el("text", { x: x0, y: y0 - 5, class: "tick" }, label));
      strip.forEach((isShort, j) => {
        const cx = x0 + (j % perRow) * (cell + gap), cy = y0 + Math.floor(j / perRow) * (cell + gap);
        g.append(el("rect", { x: cx, y: cy, width: cell, height: cell, class: isShort ? "on" : "off" }));
      });
      const choose = () => {
        if (revealed) return;
        revealed = true;
        readout.textContent = (i === realAt
          ? `Yes, ${String.fromCharCode(65 + i)} is rule 90. Lucky or sharp? Deal again and see if it repeats.`
          : `No: rule 90 is ${String.fromCharCode(65 + realAt)}. ${String.fromCharCode(65 + i)} is a random world.`) +
          ` Rule 90 falls short at ${real.filter(Boolean).length} of ${widths.length} odd widths, starting at 37.`;
        draw(i);
      };
      g.addEventListener("click", choose);
      g.addEventListener("keydown", (e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); choose(); } });
      svg.append(g);
    });
    box.replaceChildren(svg);
  }

  controls.querySelector('[data-act="deal"]').addEventListener("click", deal);
  controls.querySelector('[data-act="reveal"]').addEventListener("click", () => {
    if (!revealed) {
      revealed = true;
      readout.textContent = `Rule 90 is strip ${String.fromCharCode(65 + realAt)}.`;
      draw(null);
    }
  });
  deal();
}

document.querySelectorAll("figure[data-lineup]").forEach(mountLineup);

(async function () {
  const data = await (await fetch("data/results.json")).json();
  const $ = (id) => document.getElementById(id);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const pct = (v) => v.toFixed(1) + "%";

  const models = data.models;
  const color = {};
  models.forEach((m, i) => { color[m.model_short] = `var(--m${i})`; });
  const TRACKS = data.track_order;
  const SHORT = {
    conflict_control: "Control", conflict_swapped: "Conflict",
    hard_rna: "Anonymized RNA-seq", hard_wgbs: "Anonymized methylation", hard_polr2a: "Anonymized Pol II",
  };
  const SUB = {
    conflict_control: "gene named, real data", conflict_swapped: "gene named, data swapped",
    hard_rna: "which cell line expresses it most", hard_wgbs: "which promoter is least methylated", hard_polr2a: "which promoter has most Pol II",
  };
  const HARD = ["hard_rna", "hard_wgbs", "hard_polr2a"];
  const REFS = [["naive_h3k27ac", "Rule: highest H3K27ac"], ["naive_h3k4me3", "Rule: highest H3K4me3"]];
  const byTrack = {};
  TRACKS.forEach((t) => { byTrack[t] = data.tasks.filter((x) => x.track === t); });
  const nHard = HARD.reduce((s, t) => s + byTrack[t].length, 0);

  // Wilson 95% interval for k correct out of n, in percent
  function wilson(k, n) {
    const z = 1.96, p = k / n, d = 1 + z * z / n;
    const c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
    return [Math.max(0, (c - h) * 100), Math.min(100, (c + h) * 100)];
  }

  /* ---------- hero ---------- */
  const overall = models.map((m) => m.overall), hard = models.map((m) => m.hard_avg);
  const rng = (a) => `${Math.min(...a).toFixed(0)} to ${Math.max(...a).toFixed(0)}%`;
  const k27w = data.baselines.naive_h3k27ac.tracks.hard_wgbs;
  const bestW = Math.max(...models.map((m) => m.tracks.hard_wgbs.accuracy));
  $("lede").textContent =
    `We gave ${models.length} models real ENCODE chromatin measurements for a gene across human cell lines and asked which cell line a held-out experiment ranks first. ` +
    `They answer ${rng(overall)} of ${data.num_tasks} tasks correctly, and ${rng(hard)} once the gene name is hidden.` +
    (k27w > bestW ? ` On DNA methylation, picking the cell line with the most H3K27ac scores ${k27w.toFixed(0)}%, more than any model.` : "");

  /* ---------- inspector ---------- */
  const st = { track: "hard_rna", idx: 0, model: models[0].model_short };
  const fmt = (v) => (v == null ? "n/a" : v >= 100 ? v.toFixed(0) : v >= 10 ? v.toFixed(1) : v.toFixed(2));

  function seg(el, items, cur, on) {
    el.innerHTML = items.map(([k, l]) => `<button data-k="${k}" class="${k === cur ? "on" : ""}">${esc(l)}</button>`).join("");
    el.onclick = (e) => { const b = e.target.closest("button"); if (b) on(b.dataset.k); };
  }

  function renderInspector() {
    const list = byTrack[st.track];
    const t = list[st.idx];
    seg($("i-track"), TRACKS.map((k) => [k, SHORT[k]]), st.track, (k) => { st.track = k; st.idx = 0; renderInspector(); });
    $("i-task").innerHTML = list.map((x, i) => `<option value="${i}" ${i === st.idx ? "selected" : ""}>${esc(x.gene)} · ${esc(x.task_id)}</option>`).join("");
    $("i-q").textContent = t.question;

    const head = t.table.cols.map((c) => { const m = c.match(/^(.*) \((.*)\)$/); return `<th>${esc(m ? m[1] : c)}<small>${esc(m ? ({ Prom: "promoter", Flank: "flanks", Body: "gene body" }[m[2]] || m[2]) : "")}</small></th>`; }).join("");
    const rows = t.table.rows.map((r) => {
      const tds = r.values.map(([v, p], j) => {
        const hue = t.table.cols[j].startsWith("H3K27me3") ? "var(--red-600)" : "var(--theme-600)";
        return `<td style="background:color-mix(in srgb, ${hue} ${Math.round((p || 0) * 0.6)}%, transparent)">${v == null ? "n/a" : v.toFixed(2)}<small>p${p}</small></td>`;
      }).join("");
      return `<tr class="${r.cell === t.expected ? "truth" : ""}"><td class="cell">${esc(r.cell)}</td>${tds}</tr>`;
    }).join("");
    $("i-table").innerHTML = `<thead><tr><th>Cell line</th>${head}</tr></thead><tbody>${rows}</tbody>`;
    $("i-note").textContent = t.swapped
      ? `Conflict task: the rows for ${t.swapped[0]} and ${t.swapped[1]} were swapped. ${t.gene} is known as a ${t.canonical_cell} gene, but here the data point to ${t.expected}.`
      : t.anonymized ? "The gene name is hidden. Numbers are signal strength; p26 means the 26th percentile among all genes in that cell line."
      : `${t.gene} is shown by name with its real data.`;

    const h = t.held_out, vals = t.choices.map((c) => h.values[c] || 0), mx = Math.max(...vals, 1e-9);
    $("i-held-label").textContent = `Held out: ${h.label}` + (t.swapped ? " (swapped to match)" : "") + ` · ${h.direction} wins`;
    $("i-held").innerHTML = t.choices.map((c) =>
      `<div class="bar-row ${c === t.expected ? "truth" : ""}"><span class="n">${esc(c)}</span><span class="bar"><i style="width:${Math.max(1, (h.values[c] || 0) / mx * 100)}%"></i></span><span class="v">${fmt(h.values[c])}</span></div>`).join("");

    const mark = (ok) => `<span class="mark ${ok ? "y" : "n"}">${ok ? "✓" : "✗"}</span>`;
    $("i-answers").innerHTML = models.map((m) => {
      const r = t.models[m.model_short] || {};
      return `<div class="ans"><span class="dot" style="background:${color[m.model_short]}"></span><span>${esc(m.display_name)}${r.memory_fallback ? '<span class="tag">followed memory</span>' : ""}</span><span class="p">${esc(r.predicted || "no answer")}</span>${mark(r.correct)}</div>`;
    }).join("") + REFS.map(([k, l]) => {
      const p = t.baseline_picks[k];
      return `<div class="ans ref"><span class="dot sq"></span><span>${l}</span><span class="p">${esc(p)}</span>${mark(p === t.expected)}</div>`;
    }).join("");

    seg($("i-model"), models.map((m) => [m.model_short, m.display_name]), st.model, (k) => { st.model = k; renderInspector(); });
    $("i-response").textContent = (t.models[st.model] || {}).response || "No response recorded.";
  }
  $("i-task").onchange = (e) => { st.idx = +e.target.value; renderInspector(); };
  const step = (d) => { const n = byTrack[st.track].length; st.idx = (st.idx + d + n) % n; renderInspector(); };
  $("i-prev").onclick = () => step(-1);
  $("i-next").onclick = () => step(1);
  function openTask(id, model) {
    if (model) st.model = model;
    const t = data.tasks.find((x) => x.task_id === id);
    st.track = t.track; st.idx = byTrack[t.track].indexOf(t);
    renderInspector();
    $("inspect").scrollIntoView();
  }
  // start on a task the models disagree on
  const split = byTrack.hard_rna.findIndex((t) => { const c = models.filter((m) => t.models[m.model_short].correct).length; return c > 0 && c < models.length; });
  st.idx = Math.max(0, split);
  renderInspector();

  /* ---------- leaderboard ---------- */
  const cols = ["overall", "hard_avg", ...TRACKS];
  const val = (m, c) => (c === "overall" ? m.overall : c === "hard_avg" ? m.hard_avg : m.tracks[c].accuracy);
  const frac = (m, c) => (c === "overall" ? [m.correct, m.total] : c === "hard_avg" ? [m.hard_correct, m.hard_total] : [m.tracks[c].correct, m.tracks[c].total]);
  const best = {};
  cols.forEach((c) => { best[c] = Math.max(...models.map((m) => val(m, c))); });
  const th = (l, s) => `<th>${l}<small>${s}</small></th>`;
  $("lb").innerHTML = `<table class="lb"><thead><tr><th>#</th><th>Model</th>${th("Overall", data.num_tasks + " tasks")}${th("Anonymized", nHard + " tasks")}` +
    TRACKS.map((t) => th(SHORT[t].replace("Anonymized ", ""), byTrack[t].length + " tasks")).join("") + th("Followed memory", "conflict tasks") + `</tr></thead><tbody>` +
    models.map((m, i) => `<tr><td>${i + 1}</td><td><span class="mdot" style="background:${color[m.model_short]}"></span>${esc(m.display_name)}</td>` +
      cols.map((c) => { const [k, n] = frac(m, c); return `<td class="${c === "overall" ? "hl" : ""}"><span class="${val(m, c) === best[c] ? "best" : ""}">${pct(val(m, c))}</span><small>${k}/${n}</small></td>`; }).join("") +
      `<td>${m.memory_fallback_count}<small>of ${m.tracks.conflict_swapped.total}</small></td></tr>`).join("") +
    [["naive_h3k27ac", "Rule: pick highest H3K27ac"], ["naive_h3k4me3", "Rule: pick highest H3K4me3"], ["random", "Random guess"]].map(([k, l]) => {
      const b = data.baselines[k];
      return `<tr class="ref"><td></td><td>${l}</td><td>${pct(b.overall)}</td><td>${pct(b.hard_avg)}</td>${TRACKS.map((t) => `<td>${pct(b.tracks[t])}</td>`).join("")}<td></td></tr>`;
    }).join("") + `</tbody></table>`;

  /* ---------- accuracy by track ---------- */
  const beat = HARD.filter((t) => Math.max(data.baselines.naive_h3k27ac.tracks[t], data.baselines.naive_h3k4me3.tracks[t]) > Math.max(...models.map((m) => m.tracks[t].accuracy)));
  $("tracks-p").textContent =
    `Named-gene tracks are close to solved. On the anonymized tracks every model misses ${(100 - Math.max(...hard)).toFixed(0)} to ${(100 - Math.min(...hard)).toFixed(0)}% of tasks, and the models are hard to tell apart: their ranges overlap on every track.` +
    (beat.length ? ` A one-mark rule beats all of them on ${beat.map((t) => SHORT[t].toLowerCase()).join(" and ")}.` : "");
  $("tracks-legend").innerHTML = models.map((m) => `<span><i class="sw" style="background:${color[m.model_short]};border-radius:50%"></i>${esc(m.display_name)}</span>`).join("") +
    `<span><svg width="11" height="11"><rect x="2" y="2" width="7" height="7" transform="rotate(45 5.5 5.5)" class="base"/></svg>Rule: highest H3K27ac</span>` +
    `<span><svg width="11" height="11"><rect x="2" y="2" width="7" height="7" class="base"/></svg>Rule: highest H3K4me3</span>` +
    `<span><svg width="14" height="11"><line x1="7" y1="0" x2="7" y2="11" class="rand"/></svg>Random guess</span>`;
  (function () {
    const W = 1160, L = 250, R = 30, rowH = 24 + models.length * 13, top = 26;
    const x = (v) => L + (W - L - R) * v / 100;
    let s = "";
    for (let v = 0; v <= 100; v += 20) s += `<line class="gridl" x1="${x(v)}" x2="${x(v)}" y1="${top - 6}" y2="${top + rowH * TRACKS.length}"/><text class="tick" x="${x(v)}" y="12" text-anchor="middle">${v}%</text>`;
    TRACKS.forEach((t, i) => {
      const y0 = top + i * rowH, mid = y0 + rowH / 2;
      if (i) s += `<line class="gridl" x1="0" x2="${W}" y1="${y0}" y2="${y0}"/>`;
      s += `<text class="rowlab" x="0" y="${mid - 2}">${SHORT[t]}</text><text class="rowsub" x="0" y="${mid + 13}">${SUB[t]} · n=${byTrack[t].length}</text>`;
      const b = data.baselines;
      s += `<line class="rand" x1="${x(b.random.tracks[t])}" x2="${x(b.random.tracks[t])}" y1="${y0 + 5}" y2="${y0 + rowH - 5}"><title>Random guess: ${pct(b.random.tracks[t])}</title></line>`;
      const a = x(b.naive_h3k27ac.tracks[t]), c = x(b.naive_h3k4me3.tracks[t]);
      s += `<rect class="base" x="${c - 4.5}" y="${y0 + 4}" width="9" height="9"><title>Rule, highest H3K4me3: ${pct(b.naive_h3k4me3.tracks[t])}</title></rect>`;
      s += `<rect class="base" x="${a - 4.5}" y="${y0 + rowH - 14}" width="9" height="9" transform="rotate(45 ${a} ${y0 + rowH - 9.5})"><title>Rule, highest H3K27ac: ${pct(b.naive_h3k27ac.tracks[t])}</title></rect>`;
      models.forEach((m, j) => {
        const tr = m.tracks[t], [lo, hi] = wilson(tr.correct, tr.total), y = y0 + 18 + j * 13, col = color[m.model_short];
        s += `<g><title>${esc(m.display_name)}: ${tr.correct}/${tr.total} (${pct(tr.accuracy)}), 95% range ${lo.toFixed(0)} to ${hi.toFixed(0)}%</title>` +
          `<line x1="${x(lo)}" x2="${x(hi)}" y1="${y}" y2="${y}" stroke="${col}" stroke-width="1.5" opacity=".5"/>` +
          `<circle cx="${x(tr.accuracy)}" cy="${y}" r="4.5" fill="${col}" stroke="var(--bg)" stroke-width="1.5"/></g>`;
      });
    });
    $("tracks-chart").innerHTML = `<svg class="chart" viewBox="0 0 ${W} ${top + rowH * TRACKS.length + 4}" role="img" aria-label="Accuracy by track for each model with 95% intervals and reference rules">${s}</svg>`;
  })();

  /* ---------- tile grids ---------- */
  function tile(t, r, label, model) {
    const cls = r.predicted == null ? "" : r.correct ? "y" : "n";
    return `<button class="tile ${cls}" data-id="${t.task_id}"${model ? ` data-model="${model}"` : ""} title="${esc(label)} · ${esc(t.gene)}: answered ${esc(r.predicted || "nothing")}, correct is ${esc(t.expected)}">${r.memory_fallback ? "M" : ""}</button>`;
  }
  const refRes = (t, k) => ({ predicted: t.baseline_picks[k], correct: t.baseline_picks[k] === t.expected });

  // control | conflict pairs
  const ctrl = byTrack.conflict_control, conf = {};
  byTrack.conflict_swapped.forEach((t) => { conf[t.pair_id] = t; });
  const fb = [];
  models.forEach((m) => byTrack.conflict_swapped.forEach((t) => { if (t.models[m.model_short].memory_fallback) fb.push(`${m.display_name} answered ${t.models[m.model_short].predicted} for ${t.gene} when the data pointed to ${t.expected}`); }));
  const clean = models.filter((m) => m.tracks.conflict_swapped.correct === m.tracks.conflict_swapped.total).length;
  $("memory-p").textContent =
    `Mostly the data. ${clean} of ${models.length} models answered every conflict task from the swapped numbers. ` +
    (fb.length ? `The exceptions: ${fb.join("; ")}. ` : "") +
    `With ${ctrl.length} gene pairs and so few errors, this track shows that the failure exists, not how common it is.`;
  $("pairs").style.gridTemplateColumns = "max-content 1fr";
  $("pairs").innerHTML = `<span></span><div class="pairs-head">${ctrl.map((t) => `<span>${esc(t.gene)}</span>`).join("")}</div>` +
    models.map((m) => `<span class="rl"><span class="mdot" style="background:${color[m.model_short]}"></span>${esc(m.display_name)}</span><div class="tiles">` +
      ctrl.map((t) => `<span class="pair">${tile(t, t.models[m.model_short], m.display_name + " · control", m.model_short)}${tile(conf[t.pair_id], conf[t.pair_id].models[m.model_short], m.display_name + " · conflict", m.model_short)}</span>`).join("") + `</div>`).join("");

  // anonymized tasks
  $("hard").style.gridTemplateColumns = `max-content repeat(${HARD.length}, max-content)`;
  $("hard").innerHTML = `<span></span>` + HARD.map((t) => `<span class="gh">${SHORT[t].replace("Anonymized ", "")} <small>${byTrack[t].length}</small></span>`).join("") +
    models.map((m) => `<span class="rl"><span class="mdot" style="background:${color[m.model_short]}"></span>${esc(m.display_name)}</span>` +
      HARD.map((t) => `<div class="tiles">${byTrack[t].map((x) => tile(x, x.models[m.model_short], m.display_name, m.model_short)).join("")}</div>`).join("")).join("") +
    REFS.map(([k, l]) => `<span class="rl ref">${l}</span>` + HARD.map((t) => `<div class="tiles">${byTrack[t].map((x) => tile(x, refRes(x, k), l)).join("")}</div>`).join("")).join("");

  document.addEventListener("click", (e) => { const b = e.target.closest(".tile"); if (b) openTask(b.dataset.id, b.dataset.model); });
})();

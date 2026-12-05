(async function () {
  const resp = await fetch("data/results.json");
  const data = await resp.json();

  const metaRow = document.getElementById("meta-row");
  metaRow.innerHTML = [
    `<strong>${data.num_tasks}</strong> tasks`,
    `<strong>${data.models.length}</strong> models evaluated`,
    `<strong>5</strong> ENCODE Tier-1 cell lines`,
    `<strong>3</strong> held-out assays (RNA-seq, WGBS, POLR2A)`,
  ].map(t => `<div class="meta-pill">${t}</div>`).join("");

  const cls = (v) => (v >= 75 ? "score-hi" : v >= 45 ? "score-mid" : "score-lo");

  const lbBody = document.getElementById("leaderboard-body");
  data.models.forEach((m, idx) => {
    const tr = document.createElement("tr");
    const t = m.tracks;
    tr.innerHTML = `
      <td>${idx + 1}</td>
      <td><strong>${m.display_name}</strong><br><small style="color:#64748b">${m.model_id}</small></td>
      <td class="num ${cls(m.overall)}">${m.overall.toFixed(1)}%</td>
      <td class="num ${cls(m.hard_avg)}">${m.hard_avg.toFixed(1)}%</td>
      <td class="num">${t.conflict_control.accuracy.toFixed(1)}%</td>
      <td class="num">${t.conflict_swapped.accuracy.toFixed(1)}%</td>
      <td class="num ${cls(t.hard_rna.accuracy)}">${t.hard_rna.accuracy.toFixed(1)}%</td>
      <td class="num ${cls(t.hard_wgbs.accuracy)}">${t.hard_wgbs.accuracy.toFixed(1)}%</td>
      <td class="num ${cls(t.hard_polr2a.accuracy)}">${t.hard_polr2a.accuracy.toFixed(1)}%</td>
      <td class="num">${m.parsed_rate.toFixed(0)}%</td>
    `;
    lbBody.appendChild(tr);
  });

  Object.values(data.baselines).forEach((b) => {
    const tr = document.createElement("tr");
    tr.className = "baseline-row";
    const t = b.tracks;
    tr.innerHTML = `
      <td>—</td>
      <td>${b.name} (baseline)</td>
      <td class="num">${b.overall.toFixed(1)}%</td>
      <td class="num">${b.hard_avg.toFixed(1)}%</td>
      <td class="num">${t.conflict_control.toFixed(1)}%</td>
      <td class="num">${t.conflict_swapped.toFixed(1)}%</td>
      <td class="num">${t.hard_rna.toFixed(1)}%</td>
      <td class="num">${t.hard_wgbs.toFixed(1)}%</td>
      <td class="num">${t.hard_polr2a.toFixed(1)}%</td>
      <td class="num">100%</td>
    `;
    lbBody.appendChild(tr);
  });

  // Track bars
  const barsEl = document.getElementById("track-bars");
  data.track_order.forEach((trKey) => {
    const card = document.createElement("div");
    card.className = "bar-card";
    const rows = data.models.map((m) => {
      const val = m.tracks[trKey].accuracy;
      return `
        <div class="bar-row">
          <span>${m.display_name}</span>
          <div class="bar-track"><div class="bar-fill" style="width:${val}%"></div></div>
          <span class="num">${val.toFixed(0)}%</span>
        </div>
      `;
    }).join("");
    card.innerHTML = `<div class="bar-title">${data.track_labels[trKey]}</div>${rows}`;
    barsEl.appendChild(card);
  });

  // Task explorer
  const filterSel = document.getElementById("track-filter");
  data.track_order.forEach((trKey) => {
    const opt = document.createElement("option");
    opt.value = trKey;
    opt.textContent = data.track_labels[trKey];
    filterSel.appendChild(opt);
  });

  const headRow = document.getElementById("tasks-head");
  data.models.forEach((m) => {
    const th = document.createElement("th");
    th.textContent = m.display_name;
    headRow.appendChild(th);
  });

  const tasksBody = document.getElementById("tasks-body");
  function renderTasks(filterTrack) {
    tasksBody.innerHTML = "";
    data.tasks
      .filter((t) => filterTrack === "all" || t.track === filterTrack)
      .forEach((t) => {
        const tr = document.createElement("tr");
        const mCells = data.models.map((m) => {
          const r = t.models[m.model_short];
          if (!r) return `<td>—</td>`;
          if (r.correct) return `<td class="pill-pass">✓ ${r.predicted}</td>`;
          if (r.memory_fallback) return `<td class="pill-mem">✗ ${r.predicted} (mem)</td>`;
          return `<td class="pill-fail">✗ ${r.predicted || "unparsed"}</td>`;
        }).join("");
        tr.innerHTML = `
          <td><code>${t.task_id}</code></td>
          <td>${data.track_labels[t.track]}</td>
          <td>${t.assay_target}</td>
          <td>${t.gene}</td>
          <td><strong>${t.expected}</strong></td>
          ${mCells}
        `;
        tasksBody.appendChild(tr);
      });
  }

  renderTasks("all");
  filterSel.addEventListener("change", (e) => renderTasks(e.target.value));
})();

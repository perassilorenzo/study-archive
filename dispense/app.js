/* Study Archive — Dispense
   Rendering client-side delle pagine index, materia e viewer a partire da data.js. */

(function () {
  "use strict";

  const D = window.DISPENSE || { anni: [], materie: [], dispense: [] };
  const MATERIE = new Map(D.materie.map(m => [m.slug, m]));

  const $ = sel => document.querySelector(sel);
  const esc = s => String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");

  const qs = () => new URLSearchParams(location.search);

  function viewerUrl(pdf, titolo, materia, anno, back) {
    const p = new URLSearchParams({ pdf, titolo, materia, anno });
    if (back) p.set("back", back);
    return "viewer.html?" + p.toString();
  }

  function subjectUrl(anno, slug) {
    return "materia.html?" + new URLSearchParams({ a: anno, m: slug }).toString();
  }

  function downloadLink(pdf, cls, label) {
    return `<a class="${cls}" href="${esc(pdf)}" download>${label}</a>`;
  }

  function openLink(pdf, titolo, materia, anno, cls, label) {
    return `<a class="${cls}" href="${viewerUrl(pdf, titolo, materia, anno)}">${label}</a>`;
  }

  function badge(m) {
    return `<span class="badge" style="background:${esc(m.colore)}">${esc(m.sigla)}</span>`;
  }

  /* ------------------------------------------------------------------ index */
  function initIndex() {
    const state = { anno: "tutti", materia: "tutte", q: "" };

    const yearBox = $("#filtro-anno");
    const matBox = $("#filtro-materia");

    yearBox.innerHTML =
      `<button class="chip active" data-anno="tutti">Tutti</button>` +
      D.anni.map(a => `<button class="chip" data-anno="${esc(a)}">${esc(a)}</button>`).join("");

    matBox.innerHTML =
      `<button class="chip active" data-materia="tutte">Tutte</button>` +
      D.materie.map(m =>
        `<button class="chip" data-materia="${esc(m.slug)}"><span class="dot" style="background:${esc(m.colore)}"></span>${esc(m.nome)}</button>`
      ).join("");

    yearBox.addEventListener("click", ev => {
      const b = ev.target.closest("[data-anno]");
      if (!b) return;
      state.anno = b.dataset.anno;
      [...yearBox.children].forEach(c => c.classList.toggle("active", c === b));
      render();
    });

    matBox.addEventListener("click", ev => {
      const b = ev.target.closest("[data-materia]");
      if (!b) return;
      state.materia = b.dataset.materia;
      [...matBox.children].forEach(c => c.classList.toggle("active", c === b));
      render();
    });

    const search = $("#search");
    search.addEventListener("input", () => { state.q = search.value.trim().toLowerCase(); render(); });
    document.addEventListener("keydown", ev => {
      if (ev.key === "/" && document.activeElement !== search) {
        ev.preventDefault();
        search.focus();
      }
    });

    function filtered() {
      return D.dispense.filter(e =>
        (state.anno === "tutti" || e.anno === state.anno) &&
        (state.materia === "tutte" || e.materia_slug === state.materia));
    }

    function matchTopic(e, t) {
      if (!state.q) return true;
      const hay = (t.titolo + " " + t.sintesi + " " + e.materia + " " + e.anno).toLowerCase();
      return hay.includes(state.q);
    }

    function render() {
      const entries = filtered();
      const topics = [];
      entries.forEach(e => e.argomenti.forEach(t => { if (matchTopic(e, t)) topics.push({ e, t }); }));

      const totaleArgomenti = D.dispense.reduce((n, e) => n + e.argomenti.length, 0);
      const totalePagine = D.dispense.reduce((n, e) => n + e.pagine, 0);
      $("#stats").innerHTML =
        `<span><b>${D.dispense.length}</b>raccolte</span>` +
        `<span><b>${totaleArgomenti}</b>argomenti</span>` +
        `<span><b>${totalePagine}</b>pagine</span>`;

      $("#lista-materie").innerHTML = entries.map(e => {
        const m = MATERIE.get(e.materia_slug) || { colore: "#1e365e", sigla: "?" };
        const preview = e.argomenti.slice(0, 4).map(t =>
          `<li><a href="${viewerUrl(t.pdf, t.titolo, e.materia, e.anno)}">${esc(t.titolo)}</a></li>`
        ).join("");
        const more = e.argomenti.length > 4
          ? `<li class="muted">+ altri ${e.argomenti.length - 4} argomenti&hellip;</li>` : "";
        return `
        <article class="card">
          <div class="card-top">${badge(m)}<h3><a href="${subjectUrl(e.anno, e.materia_slug)}">${esc(e.materia)}</a></h3></div>
          <p class="card-meta">${esc(e.anno)} &middot; ${e.argomenti.length} argomenti &middot; ${e.pagine} pagine</p>
          <ul class="topic-preview">${preview}${more}</ul>
          <div class="card-foot">
            <a class="btn ghost" href="${subjectUrl(e.anno, e.materia_slug)}">Sfoglia materia</a>
            ${downloadLink(e.pdf, "btn primary", "PDF completo")}
          </div>
        </article>`;
      }).join("");

      $("#conteggio-materie").textContent =
        `${entries.length} ${entries.length === 1 ? "raccolta" : "raccolte"}`;
      $("#vuoto-materie").hidden = entries.length > 0;

      $("#lista-argomenti").innerHTML = topics.map(({ e, t }) => {
        const m = MATERIE.get(e.materia_slug) || { colore: "#1e365e", sigla: "?" };
        return `
        <article class="topic">
          <div class="topic-main">
            <div class="topic-tags">
              <span class="tag" style="background:${esc(m.colore)}">${esc(m.nome)}</span>
              <span class="tag year">${esc(e.anno)}</span>
            </div>
            <h3><a href="${viewerUrl(t.pdf, t.titolo, e.materia, e.anno)}">${esc(t.titolo)}</a></h3>
            <p>${esc(t.sintesi)}</p>
          </div>
          <div class="topic-actions">
            ${openLink(t.pdf, t.titolo, e.materia, e.anno, "btn ghost", "Apri")}
            ${downloadLink(t.pdf, "btn primary", "Scarica")}
          </div>
        </article>`;
      }).join("");

      $("#conteggio-argomenti").textContent =
        `${topics.length} ${topics.length === 1 ? "argomento" : "argomenti"}`;
      $("#vuoto-argomenti").hidden = topics.length > 0;
    }

    render();
  }

  /* ----------------------------------------------------------------- materia */
  function initMateria() {
    const p = qs();
    const anno = p.get("a");
    const slug = p.get("m");
    const entry = D.dispense.find(e => e.anno === anno && e.materia_slug === slug);

    if (!entry) {
      $("#vuoto").hidden = false;
      $("#testata").innerHTML = "";
      $("#raccolta").innerHTML = "";
      $$hide(["#conteggio"]);
      return;
    }

    const m = MATERIE.get(entry.materia_slug) || { colore: "#1e365e", sigla: "?" };
    document.title = `${entry.materia} ${entry.anno} — Dispense · Study Archive`;

    $("#crumbs").innerHTML =
      `<a href="index.html">Dispense</a> &rarr; ${esc(entry.anno)} &rarr; <strong>${esc(entry.materia)}</strong>`;

    $("#testata").innerHTML = `
      <div class="topic-tags" style="margin-bottom:10px">
        ${badge(m)}<span class="tag year">${esc(entry.anno)}</span>
      </div>
      <h1>${esc(entry.materia)} &middot; ${esc(entry.anno)}</h1>
      <p class="lede">${entry.argomenti.length} argomenti raccolti in ${entry.pagine} pagine:
      sintesi, punti chiave, esempi di codice e materiali del repository.</p>`;

    $("#raccolta").innerHTML = `
      <div class="combined-card">
        <div>
          <h2>Raccolta completa di ${esc(entry.materia)}</h2>
          <p>Un unico PDF con tutti gli argomenti dell&rsquo;anno, indice cliccabile e segnalibri.</p>
        </div>
        <div class="combined-actions">
          ${openLink(entry.pdf, `${entry.materia} ${entry.anno}`, entry.materia, entry.anno, "btn ghost", "Sfoglia PDF")}
          ${downloadLink(entry.pdf, "btn primary", "Scarica PDF")}
        </div>
      </div>`;

    $("#lista").innerHTML = entry.argomenti.map((t, i) => `
      <article class="topic">
        <div class="topic-main">
          <div class="topic-tags">
            <span class="tag" style="background:${esc(m.colore)}">${esc(m.nome)}</span>
            <span class="tag year">argomento ${i + 1} di ${entry.argomenti.length}</span>
            <span class="tag year">${t.pagine} pag.</span>
          </div>
          <h3><a href="${viewerUrl(t.pdf, t.titolo, entry.materia, entry.anno, subjectUrl(entry.anno, entry.materia_slug))}">${esc(t.titolo)}</a></h3>
          <p>${esc(t.sintesi)}</p>
        </div>
        <div class="topic-actions">
          ${openLink(t.pdf, t.titolo, entry.materia, entry.anno, "btn ghost", "Apri")}
          ${downloadLink(t.pdf, "btn primary", "Scarica")}
        </div>
      </article>`).join("");

    $("#conteggio").textContent = `${entry.argomenti.length} argomenti`;
  }

  function $$hide(selectors) {
    selectors.forEach(s => { const n = $(s); if (n) n.textContent = ""; });
  }

  /* ------------------------------------------------------------------ viewer */
  function initViewer() {
    const p = qs();
    const pdf = p.get("pdf");
    const titolo = p.get("titolo") || "Dispensa";
    const materia = p.get("materia") || "";
    const anno = p.get("anno") || "";
    const back = p.get("back");

    $("#titolo").textContent = titolo;
    document.title = `${titolo} — Dispense · Study Archive`;

    const parts = ['<a href="index.html">Dispense</a>'];
    if (anno) parts.push(esc(anno));
    if (materia) parts.push(esc(materia));
    $("#crumbs").innerHTML = parts.join(" &rarr; ");

    const backLink = $("#link-indietro");
    backLink.href = back || "index.html";
    backLink.textContent = back ? "← Torna alla materia" : "← Indietro";

    if (!pdf) {
      $("#pdf-frame").outerHTML = '<p class="empty">PDF non specificato.</p>';
      return;
    }
    $("#pdf-frame").src = pdf + "#view=FitH";
    $("#apri").href = pdf;
    const dl = $("#scarica");
    dl.href = pdf;
    dl.setAttribute("download", pdf.split("/").pop());
  }

  /* ------------------------------------------------------------------- start */
  document.addEventListener("DOMContentLoaded", () => {
    const page = document.body.dataset.page;
    if (page === "index") initIndex();
    else if (page === "materia") initMateria();
    else if (page === "viewer") initViewer();
  });
})();

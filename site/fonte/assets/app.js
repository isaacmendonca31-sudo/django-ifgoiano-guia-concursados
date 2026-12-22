(() => {
  "use strict";
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const store = {
    get(key, fallback) {
      try { const v = localStorage.getItem(key); return v === null ? fallback : JSON.parse(v); }
      catch (_) { return fallback; }
    },
    set(key, value) { try { localStorage.setItem(key, JSON.stringify(value)); } catch (_) {} }
  };
  const normalize = (s) => (s || "").normalize("NFD").replace(/[\u0300-\u036f]/g, "").toLowerCase();
  const escapeHtml = (s) => s.replace(/[&<>"']/g, (c) => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  const prefix = document.body.dataset.current === "inicio" ? "" : "../";

  /* Tema */
  const themeBtn = $("[data-theme-toggle]");
  const syncThemeLabel = () => {
    const dark = document.documentElement.dataset.theme === "dark";
    document.querySelectorAll("[data-tema-rotulo]").forEach((e) => { e.textContent = "Tema: " + (dark ? "escuro" : "claro"); });
    themeBtn?.setAttribute("aria-label", dark ? "Usar tema claro" : "Usar tema escuro");
    themeBtn?.setAttribute("title", dark ? "Tema claro" : "Tema escuro");
  };
  syncThemeLabel();
  themeBtn?.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next; document.querySelectorAll("[data-tema-rotulo]").forEach((e)=>{e.textContent = "Tema: " + (next === "dark" ? "escuro" : "claro");});
    try { localStorage.setItem("guia-django-tema", next); } catch (_) {}
    syncThemeLabel();
  });

  /* Menu mobile */
  const openBtn = $("[data-open-menu]");
  const scrim = $("[data-close-menu]");
  const sidebar = $(".sidebar");
  // No celular, menu fechado sai da navegação por teclado (inert),
  // não fica focável fora da tela.
  const syncSidebar = () => {
    if (!sidebar) return;
    const hidden = window.innerWidth <= 900 && !document.body.classList.contains("menu-open");
    if (hidden) sidebar.setAttribute("inert", ""); else sidebar.removeAttribute("inert");
  };
  const setMenu = (open) => {
    document.body.classList.toggle("menu-open", open);
    syncSidebar();
    openBtn?.setAttribute("aria-expanded", String(open));
    if (scrim) scrim.hidden = !open;
    document.body.style.overflow = open ? "hidden" : "";
    if (open) $(".sidebar .nav-link.is-current, .sidebar .nav-link")?.focus();
  };
  openBtn?.addEventListener("click", () => setMenu(true));
  scrim?.addEventListener("click", () => setMenu(false));
  $$(".sidebar a").forEach((a) => a.addEventListener("click", () => setMenu(false)));
  window.addEventListener("resize", syncSidebar);
  syncSidebar();

  /* Progresso de capítulos */
  const profile = store.get("guia-django-perfil", null);
  const DONE_KEY = profile?.email ? `guia-django-concluidos:${profile.email}` : "guia-django-concluidos";
  const chapterIds = ["comecando","ambiente","modulos-1-a-3","modulo-4-partes-1-a-3","modulo-4-partes-4-a-7","modulo-4-partes-8-a-11","avaliacao-e-suap","adaptacoes-e-erros"];
  let done = new Set(store.get(DONE_KEY, []));
  const renderProgress = () => {
    const count = chapterIds.filter((id) => done.has(id)).length;
    $$("[data-check-for]").forEach((el) => el.classList.toggle("is-done", done.has(el.dataset.checkFor)));
    const atual = chapterIds.find((id) => !done.has(id));
    $$("[data-node-for]").forEach((el) => {
      const id = el.dataset.nodeFor;
      el.classList.toggle("is-done", done.has(id));
      el.classList.toggle("is-current", id === atual);
      el.classList.toggle("is-next", !done.has(id) && id !== atual && id !== "adaptacoes-e-erros");
      el.classList.toggle("is-open", id === "adaptacoes-e-erros" && !done.has(id) && id !== atual);
    });
    const titulos = { "comecando": "Antes de começar", "ambiente": "Preparar o computador", "modulos-1-a-3": "Primeira página", "modulo-4-partes-1-a-3": "Templates e Admin", "modulo-4-partes-4-a-7": "Modelos, cadastro e login", "modulo-4-partes-8-a-11": "Formulários e listas", "avaliacao-e-suap": "Avaliação e SUAP", "adaptacoes-e-erros": "Erros rápidos" };
    const concluido = count === chapterIds.length;
    const banner = $("[data-path-banner]");
    if (banner) { banner.hidden = count === 0 || concluido; /* 8/8: selo + botao bastam, banner repetia a frase */
      const bt = banner.querySelector(".index-title");
      if (bt) bt.textContent = concluido ? "Você concluiu o guia" : "Continue de onde parou";
      const ba = banner.querySelector(".path-banner-apoio");
      if (ba) ba.textContent = concluido
        ? "8 de 8 concluídos · certificado liberado"
        : `${count} de 8 concluídos · próximo: ${titulos[atual]}`;
    }
    $$("[data-comecar]").forEach((el) => {
      if (atual) {
        el.href = `${location.pathname.includes("/capitulos/") ? "../" : ""}capitulos/${atual}.html`;
        el.textContent = `${count ? "Continuar" : "Começar"}: ${titulos[atual]}`;
      } else if (concluido) {
        el.href = `${location.pathname.includes("/capitulos/") ? "../" : ""}certificado.html`;
        el.textContent = "Ver meu certificado — 8 de 8 concluídos";
      }
    });
    const selo = $("[data-home-concluido]");
    if (selo) selo.hidden = !concluido;
    $$("[data-progress-label]").forEach((el) => {
      const de = el.dataset.n === undefined ? count : Number(el.dataset.n);
      if (matchMedia("(prefers-reduced-motion: reduce)").matches || document.body.classList.contains("sem-movimento")) { el.textContent = `${count} de ${chapterIds.length} capítulos`; }
      else {
        const t0 = performance.now();
        const passo = (agora) => {
          const k = Math.min(1, (agora - t0) / 400);
          el.textContent = `${Math.round(de + (count - de) * k)} de ${chapterIds.length} capítulos`;
          if (k < 1) requestAnimationFrame(passo);
        };
        requestAnimationFrame(passo);
      }
      el.dataset.n = count;
    });
    $$("[data-progress-bar]").forEach((bar) => {
      bar.setAttribute("aria-valuenow", String(count));
      const fill = bar.querySelector("span");
      if (fill) fill.style.transform = `scaleX(${count / chapterIds.length})`;
    });
    $$("[data-done-toggle]").forEach((btn) => {
      const isDone = done.has(btn.dataset.doneToggle);
      btn.setAttribute("aria-pressed", String(isDone));
      const label = btn.querySelector("span");
      if (label) label.textContent = isDone ? "Capítulo concluído" : "Marcar como concluído";
    });
  };
  $$("[data-done-toggle]").forEach((btn) => btn.addEventListener("click", () => {
    const id = btn.dataset.doneToggle;
    done.has(id) ? done.delete(id) : done.add(id);
    store.set(DONE_KEY, [...done]);
    renderProgress();
    if (done.has(id)) {
      toast(`Capítulo concluído — ${done.size} de ${chapterIds.length}`);
      btn.classList.add("just-done");
      $$(`[data-check-for="${id}"]`).forEach((c) => {
        c.classList.add("just-done");
        c.addEventListener("animationend", () => c.classList.remove("just-done"), { once: true });
      });
      btn.addEventListener("animationend", () => btn.classList.remove("just-done"), { once: true });
    }
  }));
  renderProgress();

  const semMov = () => matchMedia("(prefers-reduced-motion: reduce)").matches || document.body.classList.contains("sem-movimento");
  function toast(msg) {
    let el = document.querySelector(".toast");
    if (!el) { el = document.createElement("div"); el.className = "toast"; el.setAttribute("role", "status"); document.body.appendChild(el); }
    el.textContent = msg;
    requestAnimationFrame(() => el.classList.add("show"));
    clearTimeout(el._t); el._t = setTimeout(() => el.classList.remove("show"), 2400);
  }
  window.__toast = toast;

  /* Copiar código */
  $$("[data-copy]").forEach((btn) => btn.addEventListener("click", async () => {
    const code = btn.closest(".codeblock")?.querySelector("code")?.innerText || "";
    const original = btn.textContent;
    try {
      if (navigator.clipboard?.writeText) await navigator.clipboard.writeText(code);
      else {
        const ta = document.createElement("textarea");
        ta.value = code; ta.style.position = "fixed"; ta.style.opacity = "0";
        document.body.appendChild(ta); ta.select(); document.execCommand("copy"); ta.remove();
      }
      btn.textContent = "Copiado ✓"; window.__toast?.("Código copiado");
    } catch (_) { btn.textContent = "Não consegui copiar"; }
    btn.classList.add("is-copied");
    setTimeout(() => { btn.textContent = original; btn.classList.remove("is-copied"); }, 1800);
  }));

  /* Busca instantânea */
  const input = $("#busca");
  const resultsBox = $("#resultados-busca");
  const index = Array.isArray(window.GUIA_SEARCH_INDEX) ? window.GUIA_SEARCH_INDEX : [];
  let activeIndex = -1;
  let currentResults = [];

  const highlight = (text, terms) => {
    let out = escapeHtml(text);
    terms.forEach((term) => {
      if (!term) return;
      const pattern = new RegExp(`\\b(${term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")})`, "ig");
      out = out.replace(pattern, "<mark>$1</mark>");
    });
    return out;
  };
  const snippetFor = (entry, terms) => {
    const text = entry.text || "";
    const normalized = normalize(text);
    let pos = normalized.indexOf(normalize(terms.join(" ")));
    if (pos < 0) for (const term of terms) { pos = normalized.indexOf(normalize(term)); if (pos >= 0) break; }
    if (pos < 0) {
      let end = Math.min(text.length, 190);
      while (end < text.length && !/\s/.test(text[end])) end++;
      return text.slice(0, end) + (end < text.length ? "…" : "");
    }
    // trecho começa e termina em palavra inteira, nunca no meio dela
    let start = Math.max(0, pos - 75);
    while (start > 0 && !/\s/.test(text[start - 1])) start--;
    let end = Math.min(text.length, pos + 155);
    while (end < text.length && !/\s/.test(text[end])) end++;
    return `${start ? "…" : ""}${text.slice(start, end).trim()}${end < text.length ? "…" : ""}`;
  };
  const closeSearch = () => {
    if (!resultsBox || !input) return;
    resultsBox.hidden = true;
    input.setAttribute("aria-expanded", "false");
    activeIndex = -1;
  };
  const renderSearch = () => {
    if (!input || !resultsBox) return;
    const query = input.value.trim();
    if (query.length < 2) { closeSearch(); return; }
    const terms = query.split(/\s+/).filter(Boolean);
    const normalizedTerms = terms.map(normalize);
    currentResults = index.map((entry) => {
      const title = normalize(entry.title);
      const chapter = normalize(entry.chapter);
      const text = normalize(entry.text);
      let score = 0;
      for (const term of normalizedTerms) {
        if (title.includes(term)) score += 12;
        if (chapter.includes(term)) score += 5;
        if (text.includes(term)) score += 2;
        else score -= 8;
      }
      if (title.includes(normalize(query))) score += 14;
      return { entry, score };
    }).filter((r) => r.score > 0).sort((a, b) => b.score - a.score)
      .filter((r, i, all) => all.findIndex((o) => o.entry.url === r.entry.url) === i)
      .slice(0, 9).map((r) => r.entry);

    activeIndex = currentResults.length ? 0 : -1;
    resultsBox.innerHTML = currentResults.length
      ? currentResults.map((entry, i) => `
        <a class="search-result${i === activeIndex ? " is-active" : ""}" role="option" aria-selected="${i === activeIndex}" href="${prefix}${escapeHtml(entry.url)}">
          <small>${escapeHtml(entry.chapter)}</small>
          <strong>${highlight(entry.title, terms)}</strong>
          <span>${highlight(snippetFor(entry, terms), terms)}</span>
        </a>`).join("")
      : `<div class="search-empty">Nada por aqui ainda para “${escapeHtml(query)}”.<br>Tente <strong>senha</strong>, <strong>instalar</strong>, <strong>login</strong> ou o nome exato do erro.</div>`;
    resultsBox.hidden = false;
    input.setAttribute("aria-expanded", "true");
  };
  input?.addEventListener("input", renderSearch);
  input?.addEventListener("focus", () => { if (input.value.trim().length >= 2) renderSearch(); });
  input?.addEventListener("keydown", (event) => {
    const links = $$(".search-result", resultsBox || document);
    if (event.key === "ArrowDown" || event.key === "ArrowUp") {
      event.preventDefault();
      if (!links.length) return;
      activeIndex = (activeIndex + (event.key === "ArrowDown" ? 1 : -1) + links.length) % links.length;
      links.forEach((link, i) => {
        link.classList.toggle("is-active", i === activeIndex);
        link.setAttribute("aria-selected", String(i === activeIndex));
      });
      links[activeIndex].scrollIntoView({ block: "nearest" });
    } else if (event.key === "Enter" && activeIndex >= 0 && links[activeIndex]) {
      event.preventDefault();
      window.location.href = links[activeIndex].href;
    } else if (event.key === "Escape") {
      closeSearch(); input.blur();
    }
  });
  document.addEventListener("click", (event) => {
    if (!event.target.closest(".search")) closeSearch();
  });
  $$("[data-search-term]").forEach((btn) => btn.addEventListener("click", () => {
    if (!input) return;
    input.value = btn.dataset.searchTerm;
    input.focus();
    renderSearch();
    window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
  }));

  /* Atalhos */
  document.addEventListener("keydown", (event) => {
    const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName || "") || document.activeElement?.isContentEditable;
    if (event.key === "/" && !typing) { event.preventDefault(); input?.focus(); input?.select(); }
    if (event.key === "Escape" && document.body.classList.contains("menu-open")) setMenu(false);
  });

  /* Progresso de leitura e voltar ao topo */
  const progress = $("[data-reading-progress]");
  const toTop = $("[data-to-top]");
  const onScroll = () => {
    const max = document.documentElement.scrollHeight - window.innerHeight;
    const pct = max > 0 ? Math.min(100, (window.scrollY / max) * 100) : 0;
    if (progress) progress.style.transform = `scaleX(${pct / 100})`;
    toTop?.classList.toggle("is-visible", window.scrollY > 700);
  };
  let scrollTick = false;
  window.addEventListener("scroll", () => {
    if (scrollTick) return;
    scrollTick = true;
    requestAnimationFrame(() => { onScroll(); scrollTick = false; });
  }, { passive: true });
  onScroll();
  toTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" }));

  /* Destacar seção atual no sumário */
  const tocLinks = new Map($$("[data-toc-link]").map((a) => [a.dataset.tocLink, a]));
  if (tocLinks.size && "IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        tocLinks.forEach((link) => link.classList.remove("is-active"));
        tocLinks.get(entry.target.id)?.classList.add("is-active");
      });
    }, { rootMargin: "-18% 0px -72% 0px" });
    tocLinks.forEach((_, id) => { const el = document.getElementById(id); if (el) observer.observe(el); });
  }
  /* Sidebar minimizável (lembra o estado) */
  const collapseBtn = $("[data-collapse-sidebar]");
  const syncCollapse = () => {
    const collapsed = store.get("guia-django-sidebar", false) === true;
    document.body.classList.toggle("sidebar-collapsed", collapsed);
    collapseBtn?.setAttribute("aria-pressed", String(collapsed));
    collapseBtn?.setAttribute("aria-label", collapsed ? "Abrir capítulos" : "Recolher capítulos");
    collapseBtn?.setAttribute("aria-expanded", String(!collapsed));
    collapseBtn?.setAttribute("title", collapsed ? "Abrir capítulos" : "Recolher capítulos");
    const lbl = collapseBtn?.querySelector("[data-collapse-label]"); if (lbl) lbl.textContent = collapsed ? "Abrir capítulos" : "Recolher capítulos";
    collapseBtn?.classList.toggle("girado", collapsed);
  };
  collapseBtn?.addEventListener("click", () => {
    if (window.innerWidth <= 900) { setMenu(false); return; }
    if (innerWidth <= 900) { setMenu(!document.body.classList.contains("menu-open")); collapseBtn.setAttribute("aria-expanded", String(document.body.classList.contains("menu-open"))); return; }
    store.set("guia-django-sidebar", !(store.get("guia-django-sidebar", false) === true));
    syncCollapse();
  });
  syncCollapse();

  /* Login local: perfil + progresso salvo por e-mail, sem senha */
  const loginBtn = $("[data-open-login]");
  const loginDialog = $("[data-login-dialog]");
  const loginForm = $("[data-login-form]");
  const loginExtra = $("[data-login-extra]");
  const syncLogin = () => {
    const p = store.get("guia-django-perfil", null);
    if (loginBtn) loginBtn.textContent = p?.nome
      ? `${p.nome.split(" ").map((w) => w[0]).slice(0, 2).join("").toUpperCase()} · Olá, ${p.nome.split(" ")[0]}`
      : "Meu progresso";
    if (loginExtra) loginExtra.hidden = !p;
    if (p && loginForm) { loginForm.nome.value = p.nome || ""; loginForm.email.value = p.email || ""; }
  };
  loginBtn?.addEventListener("click", () => { syncLogin(); loginDialog?.showModal(); });
  $("[data-close-login]")?.addEventListener("click", () => loginDialog?.close());
  loginForm?.addEventListener("submit", (ev) => {
    ev.preventDefault();
    const nome = loginForm.nome.value.trim().slice(0, 80);
    const email = loginForm.email.value.trim().toLowerCase().slice(0, 120);
    if (!nome || !/^[a-z0-9._%+-]+@([a-z0-9-]+\.)*ifgoiano\.edu\.br$/.test(email)) {
      const err = $("[data-login-error]");
      if (err) { loginDialog?.classList.remove("shake"); void loginDialog?.offsetWidth; loginDialog?.classList.add("shake"); err.textContent = "Use seu e-mail institucional do IFG (@ifgoiano.edu.br)."; err.hidden = false; }
      return;
    }
    const key = `guia-django-concluidos:${email}`;
    const saved = new Set(store.get(key, []));
    done.forEach((id) => saved.add(id));
    store.set(key, [...saved]);
    store.set("guia-django-perfil", { nome, email });
    location.reload();
  });
  $("[data-logout]")?.addEventListener("click", () => {
    try { localStorage.removeItem("guia-django-perfil"); } catch (_) {}
    location.reload();
  });
  $("[data-wipe]")?.addEventListener("click", () => {
    const p = store.get("guia-django-perfil", null);
    try {
      if (p?.email) localStorage.removeItem(`guia-django-concluidos:${p.email}`);
      localStorage.removeItem("guia-django-perfil");
      localStorage.removeItem("guia-django-concluidos");
    } catch (_) {}
    location.reload();
  });
  $$("[data-theme-set]").forEach((btn) => btn.addEventListener("click", () => {
    document.documentElement.dataset.theme = btn.dataset.themeSet;
    try { localStorage.setItem("guia-django-tema", btn.dataset.themeSet); } catch (_) {}
    syncThemeLabel(); syncSegmented();
  }));
  const syncSegmented = () => $$("[data-theme-set]").forEach((btn) =>
    btn.setAttribute("aria-pressed", String(btn.dataset.themeSet === document.documentElement.dataset.theme)));
  syncSegmented();
  $("[data-export-progress]")?.addEventListener("click", () => {
    const p = store.get("guia-django-perfil", null);
    const blob = new Blob([JSON.stringify({ perfil: p, concluidos: [...done] }, null, 2)], { type: "application/json" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "progresso-guia-django.json"; a.click();
    URL.revokeObjectURL(a.href);
  });
  $("[data-import-progress]")?.addEventListener("change", async (ev) => {
    const file = ev.target.files?.[0]; if (!file) return;
    try {
      if (file.size > 65536) throw new Error("grande");
      const data = JSON.parse(await file.text());
      (Array.isArray(data.concluidos) ? data.concluidos : [])
        .filter((id) => chapterIds.includes(id))
        .forEach((id) => done.add(id));
      store.set(DONE_KEY, [...done]); renderProgress(); loginDialog?.close();
    } catch (_) { alert("Arquivo de progresso inválido."); }
  });
  syncLogin();

  /* Certificado ao concluir todos os capítulos */
  const certCanvas = $("#certificado");
  if (certCanvas) {
    const complete = chapterIds.every((id) => done.has(id));
    const p = store.get("guia-django-perfil", null);
    const nome = p?.nome || "Seu nome";
    const nomeWrap = $("[data-cert-nome-wrap]"), nomeInput = $("[data-cert-nome]");
    if (nomeWrap && complete) { nomeWrap.hidden = false;
      if (nomeInput) { nomeInput.value = p?.nome || "";
        nomeInput.addEventListener("change", () => {
          const v = nomeInput.value.trim(); if (!v) return;
          store.set("guia-django-perfil", { ...(p || {}), nome: v });
          location.reload();
        }); } }
    certCanvas.closest(".cert-wrap")?.classList.toggle("cert-liberado", complete);
    const status = $("[data-cert-status]"); const titulo=$("[data-cert-title]"); if(titulo) titulo.textContent=complete?"Certificado liberado":`Certificado ainda bloqueado — ${done.size} de 8`; const selo=$(".cert-previa-selo"); if(selo) selo.style.display=complete?"none":""; const com=$("[data-cert-comecar]"); if(com) com.style.display=complete?"none":""; const nota=$(".cert-page .login-note"); if(nota) nota.textContent=complete?"Certificado liberado: baixe em PNG ou PDF, ou compartilhe.":"Complete os 8 capítulos para gerar seu certificado do guia.";
    if (status) status.textContent = complete
      ? `Parabéns, ${nome.split(" ")[0]}! Você concluiu os 8 capítulos.`
      : `Certificado ainda bloqueado — ${done.size} de 8. Faltam ${chapterIds.filter((id) => !done.has(id)).length} capítulo(s).`;
    const ctx = certCanvas.getContext("2d");
    const W = 1600, H = 1131;
    // Certificado — especificação acabada do Designer, aplicada fielmente
    const W2 = 2480, H2 = 1754;
    ctx.fillStyle = "#ffffff"; ctx.fillRect(0, 0, W2, H2);
    ctx.fillStyle = "#1e7a34"; ctx.fillRect(0, 0, 560, H2);
    ctx.fillStyle = "#ffffff"; ctx.textAlign = "left"; ctx.font = "700 40px 'Segoe UI', sans-serif";
    ctx.fillText("PERCURSO", 70, 150); ctx.fillText(complete ? "CONCLUÍDO" : "EM ANDAMENTO", 70, 205);
    ctx.fillRect(70, 240, 100, 10);
    const percurso = ["Antes de começar","Preparar o computador","Primeira página","Templates e Admin","Modelos, cadastro e login","Formulários e listas","Avaliação e SUAP","Erros rápidos"];
    ctx.textAlign = "center";
    for (let i = 0; i < 8; i++) {
      const y = 320 + i * 168;
      ctx.fillStyle = "#ffffff";
      ctx.beginPath(); ctx.roundRect(70, y, 90, 90, 20); ctx.fill();
      ctx.fillStyle = "#1e7a34"; ctx.font = "700 34px 'Segoe UI', sans-serif";
      ctx.fillText(String(i + 1).padStart(2, "0"), 115, y + 58);
      ctx.fillStyle = "#ffffff"; ctx.font = "700 36px 'Segoe UI', sans-serif"; ctx.textAlign = "left";
      const palavras = percurso[i].split(" "); let linha = "", linhas = [];
      palavras.forEach((w) => { if (ctx.measureText(linha + " " + w).width > 335 && linha) { linhas.push(linha); linha = w; } else linha = linha ? linha + " " + w : w; });
      linhas.push(linha);
      linhas.slice(0, 2).forEach((l, k) => ctx.fillText(l, 195, y + (linhas.length > 1 ? 40 + k * 42 : 58)));
      ctx.textAlign = "center";
    }
    ctx.strokeStyle = "#c4d8c8"; ctx.lineWidth = 3;
    ctx.strokeRect(652, 92, 2340 - 652, 1662 - 92);
    // lockup: D modular aprovado 128x128
    const mx = 760, my = 190, m = 30, g = 8;
    ctx.fillStyle = "#2f9e41";
    ctx.beginPath(); ctx.roundRect(mx, my, 128, 128, 28); ctx.fill();
    ctx.fillStyle = "#ffffff";
    [[0,0],[1,0],[0,1],[2,1],[0,2],[1,2],[2,2]].forEach(([c, r]) => {
      ctx.beginPath(); ctx.roundRect(mx + 14 + c * (m + g), my + 14 + r * (m + g), m, m, 8); ctx.fill();
    });
    ctx.fillStyle = "#cd191e";
    ctx.beginPath(); ctx.arc(mx + 14 + 2 * (m + g) + m / 2, my + 14 + m / 2, 17, 0, Math.PI * 2); ctx.fill();
    ctx.textAlign = "left";
    ctx.fillStyle = "#1e7a34"; ctx.font = "700 40px 'Segoe UI', sans-serif";
    ctx.fillText("GUIA DJANGO", 928, 248);
    ctx.fillStyle = "#5a665e"; ctx.font = "400 36px 'Segoe UI', sans-serif";
    ctx.fillText("Guia de estudo independente", 928, 300);
    ctx.fillStyle = "#1f2421"; ctx.font = "700 92px 'Segoe UI', sans-serif";
    ctx.fillText("Certificado de conclusão", 760, 540);
    ctx.fillStyle = "#2f9e41"; ctx.fillRect(760, 620, 180, 12);
    ctx.fillStyle = "#5a665e"; ctx.font = "400 46px 'Segoe UI', sans-serif";
    ctx.fillText("Este registro declara que", 760, 740);
    let nomeSize = 92;
    ctx.font = `700 ${nomeSize}px 'Segoe UI', sans-serif`;
    const nomeTexto = complete ? nome : "— conclua o guia —";
    while (ctx.measureText(nomeTexto).width > 1480 && nomeSize > 64) {
      nomeSize -= 4; ctx.font = `700 ${nomeSize}px 'Segoe UI', sans-serif`;
    }
    ctx.fillStyle = complete ? "#1f2421" : "#9aa79d";
    ctx.fillText(nomeTexto, 760, 870);
    ctx.fillStyle = "#1f2421"; ctx.font = "400 46px 'Segoe UI', sans-serif";
    ctx.fillText("concluiu os 8 capítulos do guia de estudo do curso", 760, 1000);
    ctx.fillText("Desenvolvimento Web com Python e Framework Django (IF Goiano),", 760, 1066);
    ctx.fillText("no Windows, com VS Code e Django 5.2 LTS.", 760, 1132);
    ctx.strokeStyle = "#c4d8c8"; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(760, 1330); ctx.lineTo(2240, 1330); ctx.stroke();
    const data = new Date().toLocaleDateString("pt-BR", { day: "numeric", month: "long", year: "numeric" });
    ctx.fillStyle = "#1e7a34"; ctx.font = "700 30px 'Segoe UI', sans-serif";
    ctx.fillText("DATA", 760, 1410);
    ctx.fillText("CAPÍTULOS", 1750, 1410);
    ctx.fillStyle = "#1f2421"; ctx.font = "400 40px 'Segoe UI', sans-serif";
    ctx.fillText(complete ? `Goiânia, ${data}` : "—", 760, 1475);
    ctx.fillText(complete ? "8 de 8 concluídos" : `${done.size} de 8 concluídos`, 1750, 1475);
    ctx.fillStyle = "#5a665e"; ctx.font = "700 34px 'Segoe UI', sans-serif";
    ctx.fillText("Conclusão autodeclarada em guia de estudo independente.", 760, 1570);
    ctx.fillText("Não é certificado oficial do IF Goiano.", 760, 1620);
    const dl = $("[data-cert-download]"), sh = $("[data-cert-share]"), pdf = $("[data-cert-pdf]");
    [dl, sh, pdf].forEach((b) => { if (b) b.disabled = !complete || !p?.nome; });
    if (!complete) { certCanvas.style.filter = "blur(6px)"; certCanvas.style.opacity = ".55"; }
    dl?.addEventListener("click", () => { if (!complete) return;
      const a = document.createElement("a");
      a.href = certCanvas.toDataURL("image/png");
      a.download = "certificado-guia-django.png"; a.click();
    });
    sh?.addEventListener("click", async () => { if (!complete) return;
      const blob = await new Promise((r) => certCanvas.toBlob(r, "image/png"));
      const file = new File([blob], "certificado-guia-django.png", { type: "image/png" });
      if (navigator.canShare?.({ files: [file] })) await navigator.share({ files: [file], title: "Certificado Guia Django" });
      else dl?.click();
    });
  }

  /* Preferências pessoais salvas */
  const prefs = store.get("guia-django-prefs", {});
  $$("[data-pref]").forEach((btn) => {
    const key = btn.dataset.pref;
    const apply = () => {
      btn.setAttribute("aria-checked", String(Boolean(prefs[key])));
      document.body.classList.toggle(key, Boolean(prefs[key]));
    };
    apply();
    btn.addEventListener("click", () => {
      prefs[key] = !prefs[key];
      store.set("guia-django-prefs", prefs);
      apply();
    });
  });
  /* Minigame: feedback sem vazar gabarito, +5 XP uma vez por capítulo */
  $$("[data-minigame]").forEach((box) => {
    const slug = box.dataset.minigame;
    box.querySelectorAll("[data-minigame-option]").forEach((btn) => {
      btn.addEventListener("click", () => {
        const certo = btn.dataset.correct === "1";
        const fb = box.querySelector("[data-minigame-feedback]");
        box.querySelectorAll("[data-minigame-option]").forEach((b) => b.classList.remove("erro"));
        if (certo) {
          btn.classList.add("acerto"); btn.textContent = btn.textContent.replace(/ ✓$/,"") + " ✓";
          if (fb) { fb.hidden = false; fb.textContent = "Isso aí — " + (box.querySelector("[data-feedback-certo]")?.textContent || "você acertou."); }
          const chave = "guia-minigame-xp:" + slug;
          if (!store.get(chave, false)) { store.set(chave, true); const xp = box.querySelector("[data-xp-pop]"); if (xp) { xp.hidden = false; xp.classList.add("pop"); } const pill = document.querySelector(".xp-pill"); if (pill) { pill.textContent = `★ ${xpTotal()} XP`; pill.setAttribute("aria-label", `${xpTotal()} pontos de experiência`); } }
        } else {
          btn.classList.add("erro");
          if (fb) { fb.hidden = false; fb.textContent = "Não foi dessa vez — " + (box.querySelector("[data-feedback-errado]")?.textContent || "tenta de novo."); }
        }
      });
    });
  });


  /* Trilha + XP + celebração + checkpoint (Designer) */
  const xpCheck = new Set(store.get("guia-django-checkpoints", []));
  const xpTotal = () => done.size * 20 + xpCheck.size * 5
    + chapterIds.filter((id) => store.get("guia-minigame-xp:" + id, false)).length * 5;
  const topbar = document.querySelector(".topbar");
  if (topbar && !document.querySelector(".xp-pill")) {
    const pill = document.createElement("span");
    pill.className = "xp-pill"; pill.textContent = `★ ${xpTotal()} XP`;
    pill.setAttribute("aria-label", `${xpTotal()} pontos de experiência`);
    topbar.appendChild(pill);
  }
  const rows = $$(".chapter-row");
  const atual = chapterIds.find((id) => !done.has(id));
  rows.forEach((row, i) => {
    const id = chapterIds[i];
    if (done.has(id)) row.classList.add("is-done");
    if (id === atual) row.classList.add("is-current");
  });
  const QUIZ = {
    "comecando": ["Qual é a regra de ouro do guia?", ["Avançar mesmo com resultado errado", "Só avançar com o resultado esperado na tela", "Decorar tudo antes de codar"], 1, "Resultado esperado na tela antes de avançar."],
    "ambiente": ["Sem (.venv) no terminal, você…", ["Roda o comando mesmo assim", "Não roda comando nenhum: ativa o .venv antes", "Apaga o projeto"], 1, "Sem (.venv) ativo, nenhum comando do projeto."],
    "modulos-1-a-3": ["Quem chama a view?", ["O template", "A rota (URL)", "O banco de dados"], 1, "Rota chama a view, que entrega o template."],
    "modulo-4-partes-1-a-3": ["O que se repete em toda página fica…", ["Copiado em cada template", "No base.html, com herança", "No Admin"], 1, "Herança: o repetido mora no base.html."],
    "modulo-4-partes-4-a-7": ["Formulário que muda dados usa…", ["GET sem token", "POST com token CSRF", "Só HTML"], 1, "POST + CSRF protege o envio."],
    "modulo-4-partes-8-a-11": ["Depois de salvar um formulário válido, o certo é…", ["Ficar na mesma tela sem mensagem", "Mensagem de sucesso e redirecionar", "Apagar os dados"], 1, "Validar, avisar e redirecionar."],
    "avaliacao-e-suap": ["O curso sozinho te prepara pra manter o SUAP?", ["Sim, totalmente", "Dá a base do Django; SUAP exige estudar o SUAP", "Não ensina nada"], 1, "Base sim, SUAP é estudo próprio."],
    "adaptacoes-e-erros": ["Travou num erro. Primeiro passo?", ["Reinstalar tudo", "Copiar o nome exato do erro e procurar pelo sintoma", "Ignorar"], 1, "Sintoma exato acha a correção rápido."],
  };
  const doneBtn = document.querySelector("[data-done-toggle]");
  if (doneBtn && QUIZ[doneBtn.dataset.doneToggle]) {
    const [pergunta, opcoes, certa, explica] = QUIZ[doneBtn.dataset.doneToggle];
    const box = document.createElement("section");
    box.className = "checkpoint";
    box.innerHTML = `<h2>Checkpoint rápido</h2><p><strong>${pergunta}</strong></p>` +
      opcoes.map((o, i) => `<button type="button" data-op="${i}">${o}</button>`).join("") +
      `<p data-feedback role="status"></p>`;
    doneBtn.closest(".done-card")?.before(box);
    box.addEventListener("click", (ev) => {
      const b = ev.target.closest("[data-op]"); if (!b) return; window.__quizTentado = true; document.dispatchEvent(new Event("fecho-mudou"));
      const fb = box.querySelector("[data-feedback]");
      if (Number(b.dataset.op) === certa) {
        b.classList.add("certa","check-draw"); box.querySelectorAll("[data-op]").forEach((o)=>{o.disabled=true; if(o!==b)o.style.opacity=".55";});
        if (!xpCheck.has(doneBtn.dataset.doneToggle)) {
          xpCheck.add(doneBtn.dataset.doneToggle);
          store.set("guia-django-checkpoints", [...xpCheck]);
          toast("+5 XP — checkpoint certo!"); const pill = document.querySelector(".xp-pill");
          pill?.classList.add("pop");
          pill?.addEventListener("animationend", () => pill.classList.remove("pop"), { once: true });
        }
        fb.textContent = `✓ Isso! ${explica}`;
      } else {
        b.classList.remove("shake-once"); void b.offsetWidth; b.classList.add("errada","shake-once");
        fb.textContent = `Ainda não. ${explica} Tenta de novo.`;
      }
    });
  }
  $$("[data-done-toggle]").forEach((btn) => btn.addEventListener("click", () => {
    if (!done.has(btn.dataset.doneToggle)) return;
    const dlg = document.createElement("dialog");
    dlg.className = "celebra";
    const prox = document.querySelector(".pager-next");
    dlg.innerHTML = `<div class="celebra-estrela">★</div><h2>Capítulo concluído!</h2>` +
      `<p class="xp-ganho">+<span data-xp-conta>0</span> XP</p><p>${done.size} de ${chapterIds.length} capítulos · ${xpTotal()} XP no total</p>` +
      (prox ? `<a class="btn btn-primary" href="${prox.getAttribute("href")}">Próximo capítulo</a>` : `<a class="btn btn-primary" href="../certificado.html">Ver meu certificado</a>`) +
      ` <button type="button" class="btn" data-fecha>Ficar aqui</button>`;
    document.body.appendChild(dlg);
    dlg.querySelector("[data-fecha]").addEventListener("click", () => dlg.close());
    dlg.showModal();
    const conta = dlg.querySelector("[data-xp-conta]");
    if (matchMedia("(prefers-reduced-motion: reduce)").matches || document.body.classList.contains("sem-movimento")) conta.textContent = "20";
    else { const t0 = performance.now(); const passo = (a) => { const k = Math.min(1, (a - t0) / 400); conta.textContent = String(Math.round(20 * k)); if (k < 1) requestAnimationFrame(passo); }; requestAnimationFrame(passo); }
  }));

  if (sessionStorage.getItem("guia-stagger")) document.body.classList.add("sem-stagger");
  else sessionStorage.setItem("guia-stagger", "1");

document.querySelector("[data-cert-pdf]")?.addEventListener("click", () => window.print());

/* Fecho entrando uma vez (Animador) */
const fecho = document.querySelector(".advance-check");
if (fecho && !matchMedia("(prefers-reduced-motion: reduce)").matches && !document.body.classList.contains("sem-movimento")) {
  fecho.classList.add("fecho-espera");
  new IntersectionObserver((es, ob) => { if (es[0].isIntersecting) { fecho.classList.add("fecho-entra"); ob.disconnect(); } }).observe(fecho);
}

/* Concluir só após quiz tentado + Faça sozinho marcado */
const doneBtnGate = document.querySelector("[data-done-toggle]");
const facaCheck = document.querySelector("[data-faca-sozinho]");
if (doneBtnGate && facaCheck && !done.has(doneBtnGate.dataset.doneToggle)) {
  const syncGate = () => {
    const ok = window.__quizTentado && facaCheck.checked;
    doneBtnGate.setAttribute("aria-disabled", String(!ok));
    doneBtnGate.classList.toggle("travado", !ok);
  };
  doneBtnGate.addEventListener("click", (ev) => {
    if (doneBtnGate.getAttribute("aria-disabled") === "true") {
      ev.preventDefault(); ev.stopImmediatePropagation();
      toast(!window.__quizTentado ? "Falta tentar o quiz rápido" : "Falta marcar o Faça sozinho");
    }
  }, true);
  facaCheck.addEventListener("change", syncGate);
  document.addEventListener("fecho-mudou", syncGate);
  syncGate();
}

})();

/* Busca de erros (cap. 8): filtra as linhas da tabela de sintomas. */
(() => {
  const input = document.querySelector("[data-buscar-erro]");
  if (!input) return;
  const norm = (s) => (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  const rows = [...document.querySelectorAll(".prose table tbody tr")];
  const aviso = document.createElement("p");
  aviso.className = "buscar-erro-aviso";
  aviso.setAttribute("role", "status");
  input.closest(".buscar-erro")?.after(aviso);
  input.addEventListener("input", () => {
    const q = norm(input.value.trim());
    let visiveis = 0;
    rows.forEach((row) => {
      const show = !q || norm(row.textContent).includes(q);
      row.style.display = show ? "" : "none";
      if (show) visiveis += 1;
    });
    aviso.textContent = !q ? "" : visiveis
      ? visiveis + (visiveis === 1 ? " erro encontrado." : " erros encontrados.")
      : "Nenhum erro com esse nome. Tente o nome exato do erro, como ModuleNotFoundError.";
  });
})();

/* Controles do vídeo abaixo do quadro: a legenda queimada (2 linhas,
   no rodapé do vídeo) nunca fica sob os controles nativos. */
document.querySelectorAll(".video-capitulo video").forEach((video) => {
  video.removeAttribute("controls");
  const bar = document.createElement("div");
  bar.className = "video-controles";
  bar.innerHTML = '<button type="button" class="video-btn" aria-label="Reproduzir vídeo">▶</button>' +
    '<input type="range" class="video-busca" min="0" max="1000" value="0" aria-label="Posição do vídeo">' +
    '<span class="video-tempo">0:00 / 0:00</span>' +
    '<button type="button" class="video-btn video-tela" aria-label="Tela cheia">⛶</button>';
  video.after(bar);
  const btn = bar.querySelector(".video-btn");
  const seek = bar.querySelector(".video-busca");
  const tempo = bar.querySelector(".video-tempo");
  const fmt = (s) => { s = Math.max(0, Math.floor(s || 0)); return Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0"); };
  const sync = () => {
    btn.textContent = video.paused ? "▶" : "❚❚";
    btn.setAttribute("aria-label", video.paused ? "Reproduzir vídeo" : "Pausar vídeo");
    if (video.duration) seek.value = String(Math.round(video.currentTime / video.duration * 1000));
    tempo.textContent = fmt(video.currentTime) + " / " + fmt(video.duration);
  };
  const toggle = () => { if (video.paused) video.play(); else video.pause(); };
  btn.addEventListener("click", toggle);
  video.addEventListener("click", toggle);
  video.addEventListener("play", sync);
  video.addEventListener("pause", sync);
  video.addEventListener("timeupdate", sync);
  video.addEventListener("loadedmetadata", sync);
  seek.addEventListener("input", () => { if (video.duration) video.currentTime = seek.value / 1000 * video.duration; });
  bar.querySelector(".video-tela").addEventListener("click", () => {
    if (video.requestFullscreen) video.requestFullscreen();
  });
  sync();
});

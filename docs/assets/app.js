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
    themeBtn?.setAttribute("aria-label", dark ? "Usar tema claro" : "Usar tema escuro");
    themeBtn?.setAttribute("title", dark ? "Tema claro" : "Tema escuro");
  };
  syncThemeLabel();
  themeBtn?.addEventListener("click", () => {
    const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
    document.documentElement.dataset.theme = next;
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
    $$("[data-progress-label]").forEach((el) => { el.textContent = `${count} de ${chapterIds.length} capítulos`; });
    $$("[data-progress-bar]").forEach((bar) => {
      bar.setAttribute("aria-valuenow", String(count));
      const fill = bar.querySelector("span");
      if (fill) fill.style.width = `${(count / chapterIds.length) * 100}%`;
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
  }));
  renderProgress();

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
      btn.textContent = "Copiado ✓";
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
      : `<div class="search-empty">Nada encontrado para “${escapeHtml(query)}”.<br>Tente uma palavra simples — <strong>senha</strong>, <strong>instalar</strong>, <strong>login</strong> — ou o nome exato do erro.</div>`;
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
    window.scrollTo({ top: 0, behavior: "smooth" });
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
    if (progress) progress.style.width = `${pct}%`;
    toTop?.classList.toggle("is-visible", window.scrollY > 700);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  toTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));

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
    collapseBtn?.setAttribute("aria-label", collapsed ? "Mostrar barra lateral" : "Minimizar barra lateral");
    if (collapseBtn) collapseBtn.textContent = collapsed ? "⇥" : "⇤";
  };
  collapseBtn?.addEventListener("click", () => {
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
      : "Entrar";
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
      alert("Use seu e-mail institucional do IFG (@ifgoiano.edu.br)."); return;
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
    const status = $("[data-cert-status]");
    if (status) status.textContent = complete
      ? `Parabéns, ${nome.split(" ")[0]}! Você concluiu os 8 capítulos.`
      : `Faltam ${chapterIds.filter((id) => !done.has(id)).length} capítulo(s). Conclua todos para liberar o certificado com seu nome.`;
    const ctx = certCanvas.getContext("2d");
    const W = 1600, H = 1131;
    const grad = ctx.createLinearGradient(0, 0, W, H);
    grad.addColorStop(0, "#ffffff"); grad.addColorStop(1, "#eef7f0");
    ctx.fillStyle = grad; ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = "#2f9e41"; ctx.fillRect(0, 0, 92, H); ctx.fillRect(0, H - 26, W, 26);
    ctx.fillStyle = "#ffffff";
    for (let y = 60; y < H - 80; y += 74) { ctx.beginPath(); ctx.roundRect(24, y, 44, 44, 10); ctx.fill(); }
    ctx.fillStyle = "#cd191e"; ctx.beginPath(); ctx.arc(46, 82, 15, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#2f9e41"; ctx.lineWidth = 6; ctx.strokeRect(120, 36, W - 156, H - 98);
    ctx.strokeStyle = "#cfe8d4"; ctx.lineWidth = 3; ctx.strokeRect(58, 58, W - 116, H - 116);
    // D modular
    const mx = 120, my = 110, m = 34, g = 7;
    ctx.fillStyle = "#2f9e41";
    ctx.beginPath(); ctx.roundRect(mx - 18, my - 18, m * 3 + g * 2 + 36, m * 3 + g * 2 + 36, 26); ctx.fill();
    ctx.fillStyle = "#ffffff";
    [[0,0],[1,0],[0,1],[2,1],[0,2],[1,2],[2,2]].forEach(([c, r]) => {
      ctx.beginPath(); ctx.roundRect(mx + c * (m + g), my + r * (m + g), m, m, 7); ctx.fill();
    });
    ctx.fillStyle = "#cd191e";
    ctx.beginPath(); ctx.arc(mx + 2 * (m + g) + m / 2, my + m / 2, 17, 0, Math.PI * 2); ctx.fill();
    ctx.fillStyle = "#1f2421"; ctx.textAlign = "center";
    ctx.font = "700 34px 'Segoe UI', sans-serif";
    ctx.fillText("GUIA DJANGO PARA CONCURSADOS", W / 2, 250);
    ctx.font = "800 84px 'Segoe UI', sans-serif";
    ctx.fillText("Certificado de conclusão", W / 2, 355);
    ctx.font = "400 36px 'Segoe UI', sans-serif"; ctx.fillStyle = "#4a554d";
    ctx.fillText("Certificamos que", W / 2, 465);
    ctx.font = "italic 800 82px Georgia, 'Times New Roman', serif"; ctx.fillStyle = complete ? "#14532d" : "#9aa79d";
    ctx.fillText(complete ? nome : "— conclua o guia —", W / 2, 575);
    ctx.strokeStyle = "#2f9e41"; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(W / 2 - 340, 612); ctx.lineTo(W / 2 + 340, 612); ctx.stroke();
    ctx.fillStyle = "#cd191e"; ctx.beginPath(); ctx.arc(W / 2, 612, 8, 0, Math.PI * 2); ctx.fill();
    ctx.font = "400 34px 'Segoe UI', sans-serif"; ctx.fillStyle = "#4a554d";
    ctx.fillText("concluiu os 8 capítulos do guia de estudo do curso", W / 2, 670);
    ctx.fillText("Desenvolvimento Web com Python e Framework Django (IF Goiano),", W / 2, 722);
    ctx.fillText("no Windows com VS Code e Django 5.2 LTS.", W / 2, 774);
    const data = new Date().toLocaleDateString("pt-BR", { day: "numeric", month: "long", year: "numeric" });
    ctx.font = "400 32px 'Segoe UI', sans-serif";
    ctx.fillText(`Goiânia, ${data}`, W / 2, 905);
    ctx.font = "400 26px 'Segoe UI', sans-serif"; ctx.fillStyle = "#7a877d";
    ctx.save(); ctx.translate(W - 230, H - 250);
    ctx.fillStyle = "#1e7a34"; ctx.beginPath(); ctx.arc(0, 0, 86, 0, Math.PI * 2); ctx.fill();
    ctx.strokeStyle = "#ffffff"; ctx.lineWidth = 3; ctx.setLineDash([6, 6]);
    ctx.beginPath(); ctx.arc(0, 0, 72, 0, Math.PI * 2); ctx.stroke(); ctx.setLineDash([]);
    ctx.fillStyle = "#ffffff"; ctx.font = "800 64px 'Segoe UI', sans-serif"; ctx.textAlign = "center";
    ctx.fillText("D", 0, 22);
    ctx.font = "700 19px 'Segoe UI', sans-serif"; ctx.fillText("GUIA DJANGO", 0, 52);
    ctx.restore(); ctx.textAlign = "center";
    const codigo = [...(nome + (p?.email || ""))].reduce((a, c) => (a * 31 + c.charCodeAt(0)) >>> 0, 7)
      .toString(16).toUpperCase().padStart(8, "0");
    ctx.font = "700 30px 'Segoe UI', sans-serif"; ctx.fillStyle = "#1e7a34";
    ctx.fillText(`Código de verificação: GD-${codigo}`, W / 2, 945);
    ctx.font = "700 32px 'Segoe UI', sans-serif"; ctx.fillStyle = "#4a554d";
    ctx.fillText("Conclusão autodeclarada no guia de estudo independente.", W / 2, 1000);
    ctx.fillText("Não é certificado oficial do IF Goiano.", W / 2, 1042);
    const dl = $("[data-cert-download]"), sh = $("[data-cert-share]");
    if (complete) { dl.disabled = false; sh.disabled = false; }
    dl?.addEventListener("click", () => {
      const a = document.createElement("a");
      a.href = certCanvas.toDataURL("image/png");
      a.download = "certificado-guia-django.png"; a.click();
    });
    sh?.addEventListener("click", async () => {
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
})();

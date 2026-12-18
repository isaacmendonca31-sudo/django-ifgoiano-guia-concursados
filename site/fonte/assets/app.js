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
  const scrollBehavior = () => window.matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth";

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

  /* Layout: barras laterais recolhíveis e redimensionáveis */
  const LAYOUT_KEY = "guia-django-layout-v2";
  const LIMITS = { left: { min: 220, max: 360, def: 264 }, toc: { min: 180, max: 340, def: 240 } };
  const clampW = (side, w) => Math.round(Math.min(LIMITS[side].max, Math.max(LIMITS[side].min, w)));
  const rawLayout = store.get(LAYOUT_KEY, null);
  const savedLayout = rawLayout && typeof rawLayout === "object" && !Array.isArray(rawLayout) ? rawLayout : null;
  const layout = {
    leftW: clampW("left", Number(savedLayout?.leftW) || LIMITS.left.def),
    leftCollapsed: Boolean(savedLayout?.leftCollapsed),
    tocW: clampW("toc", Number(savedLayout?.tocW) || LIMITS.toc.def),
    // Em telas médias, sem preferência salva, o sumário começa recolhido.
    tocCollapsed: savedLayout ? Boolean(savedLayout.tocCollapsed)
      : window.innerWidth <= 1180 && window.innerWidth > 900,
  };
  const collapseLeftBtn = $("[data-collapse-left]");
  const collapseTocBtn = $("[data-collapse-toc]");
  const focusBtn = $("[data-focus-toggle]");
  const hasToc = Boolean($(".toc"));
  let focusActive = false;
  const applyLayout = (save = true) => {
    document.documentElement.style.setProperty("--sidebar-w", `${layout.leftW}px`);
    document.documentElement.style.setProperty("--toc-w", `${layout.tocW}px`);
    document.body.classList.toggle("left-collapsed", layout.leftCollapsed);
    document.body.classList.toggle("toc-collapsed", layout.tocCollapsed);
    collapseLeftBtn?.setAttribute("aria-expanded", String(!layout.leftCollapsed));
    collapseLeftBtn?.setAttribute("aria-label", layout.leftCollapsed ? "Expandir barra de capítulos" : "Recolher barra de capítulos");
    collapseLeftBtn?.setAttribute("title", layout.leftCollapsed ? "Expandir capítulos" : "Recolher capítulos");
    collapseTocBtn?.setAttribute("aria-expanded", String(!layout.tocCollapsed));
    collapseTocBtn?.setAttribute("aria-label", layout.tocCollapsed ? "Expandir sumário" : "Recolher sumário");
    collapseTocBtn?.setAttribute("title", layout.tocCollapsed ? "Expandir sumário" : "Recolher sumário");
    focusBtn?.setAttribute("aria-pressed", String(focusActive));
    focusBtn?.setAttribute("aria-label", focusActive ? "Sair do modo foco" : "Modo foco: recolher as barras laterais");
    focusBtn?.setAttribute("title", focusActive ? "Sair do modo foco" : "Modo foco");
    $$("[data-resize]").forEach((h) => {
      const side = h.dataset.resize;
      h.setAttribute("aria-valuenow", String(side === "left" ? layout.leftW : layout.tocW));
    });
    if (save) store.set(LAYOUT_KEY, layout);
  };
  collapseLeftBtn?.addEventListener("click", () => { focusActive = false; layout.leftCollapsed = !layout.leftCollapsed; applyLayout(); });
  collapseTocBtn?.addEventListener("click", () => { focusActive = false; layout.tocCollapsed = !layout.tocCollapsed; applyLayout(); });
  let beforeFocus = null;
  focusBtn?.addEventListener("click", () => {
    if (focusActive) {
      const prev = beforeFocus || { leftCollapsed: false, tocCollapsed: false };
      layout.leftCollapsed = prev.leftCollapsed;
      if (hasToc) layout.tocCollapsed = prev.tocCollapsed;
      beforeFocus = null;
      focusActive = false;
    } else {
      beforeFocus = { leftCollapsed: layout.leftCollapsed, tocCollapsed: layout.tocCollapsed };
      layout.leftCollapsed = true;
      if (hasToc) layout.tocCollapsed = true;
      focusActive = true;
    }
    applyLayout();
  });
  $$("[data-resize]").forEach((handle) => {
    const side = handle.dataset.resize;
    handle.addEventListener("pointerdown", (event) => {
      if (window.innerWidth <= 900) return;
      event.preventDefault();
      const startX = event.clientX;
      const startW = side === "left" ? layout.leftW : layout.tocW;
      document.body.classList.add("resizing");
      handle.setPointerCapture?.(event.pointerId);
      const move = (e) => {
        const delta = e.clientX - startX;
        const next = clampW(side, side === "left" ? startW + delta : startW - delta);
        focusActive = false;
        if (side === "left") { layout.leftW = next; layout.leftCollapsed = false; }
        else { layout.tocW = next; layout.tocCollapsed = false; }
        applyLayout(false);
      };
      const up = () => {
        document.body.classList.remove("resizing");
        handle.removeEventListener("pointermove", move);
        handle.removeEventListener("pointerup", up);
        handle.removeEventListener("pointercancel", up);
        applyLayout();
      };
      handle.addEventListener("pointermove", move);
      handle.addEventListener("pointerup", up);
      handle.addEventListener("pointercancel", up);
    });
    handle.addEventListener("dblclick", () => {
      focusActive = false;
      if (side === "left") { layout.leftW = LIMITS.left.def; layout.leftCollapsed = false; }
      else { layout.tocW = LIMITS.toc.def; layout.tocCollapsed = false; }
      applyLayout();
    });
    handle.addEventListener("keydown", (event) => {
      const step = event.shiftKey ? 28 : 12;
      let handled = true;
      if (event.key === "ArrowRight") {
        if (side === "left") layout.leftW = clampW(side, layout.leftW + step);
        else layout.tocW = clampW(side, layout.tocW - step);
      } else if (event.key === "ArrowLeft") {
        if (side === "left") layout.leftW = clampW(side, layout.leftW - step);
        else layout.tocW = clampW(side, layout.tocW + step);
      } else if (event.key === "Home") {
        if (side === "left") layout.leftW = LIMITS.left.min; else layout.tocW = LIMITS.toc.min;
      } else if (event.key === "End") {
        if (side === "left") layout.leftW = LIMITS.left.max; else layout.tocW = LIMITS.toc.max;
      } else if (event.key === "Enter" || event.key === " ") {
        if (side === "left") layout.leftCollapsed = !layout.leftCollapsed;
        else layout.tocCollapsed = !layout.tocCollapsed;
      } else handled = false;
      if (handled && event.key !== "Enter" && event.key !== " ") {
        focusActive = false;
        if (side === "left") layout.leftCollapsed = false; else layout.tocCollapsed = false;
      }
      if (handled) { event.preventDefault(); applyLayout(); }
    });
  });
  applyLayout(false);

  /* Gavetas mobile: capítulos e sumário */
  const openBtn = $("[data-open-menu]");
  const scrim = $("[data-close-menu]");
  const tocOpenBtn = $("[data-open-toc]");
  const syncScrim = () => {
    const anyOpen = document.body.classList.contains("menu-open") || document.body.classList.contains("toc-open");
    if (scrim) scrim.hidden = !anyOpen;
    document.body.style.overflow = anyOpen ? "hidden" : "";
  };
  const setMenu = (open, returnFocus = true) => {
    const wasOpen = document.body.classList.contains("menu-open");
    if (open) setTocDrawer(false, false);
    document.body.classList.toggle("menu-open", open);
    openBtn?.setAttribute("aria-expanded", String(open));
    syncScrim();
    if (open) $(".sidebar .nav-link.is-current, .sidebar .nav-link")?.focus();
    else if (wasOpen && returnFocus) openBtn?.focus();
  };
  const setTocDrawer = (open, returnFocus = true) => {
    const wasOpen = document.body.classList.contains("toc-open");
    if (open && document.body.classList.contains("menu-open")) setMenu(false, false);
    document.body.classList.toggle("toc-open", open);
    tocOpenBtn?.setAttribute("aria-expanded", String(open));
    syncScrim();
    if (open) $("[data-close-toc]")?.focus();
    else if (wasOpen && returnFocus) tocOpenBtn?.focus();
  };
  const trapDrawerTab = (event) => {
    if (event.key !== "Tab") return;
    const drawer = document.body.classList.contains("menu-open") ? $(".sidebar")
      : document.body.classList.contains("toc-open") ? $(".toc") : null;
    if (!drawer) return;
    const focusable = $$("a[href], button:not([disabled]), [tabindex]:not([tabindex='-1'])", drawer)
      .filter((el) => el.offsetParent !== null);
    if (!focusable.length) return;
    const first = focusable[0], last = focusable[focusable.length - 1];
    if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
    else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
  };
  document.addEventListener("keydown", trapDrawerTab);
  window.matchMedia("(min-width: 901px)").addEventListener?.("change", (event) => {
    if (event.matches) { setMenu(false, false); setTocDrawer(false, false); }
  });
  openBtn?.addEventListener("click", () => setMenu(true));
  scrim?.addEventListener("click", () => { setMenu(false); setTocDrawer(false); });
  $$(".sidebar a").forEach((a) => a.addEventListener("click", () => setMenu(false, false)));
  tocOpenBtn?.addEventListener("click", () => setTocDrawer(true));
  $("[data-close-toc]")?.addEventListener("click", () => setTocDrawer(false));
  $$(".toc a").forEach((a) => a.addEventListener("click", () => setTocDrawer(false, false)));

  /* Progresso de capítulos */
  const DONE_KEY = "guia-django-concluidos";
  const chapterIds = ["comecando","ambiente","modulos-1-a-3","modulo-4-partes-1-a-3","modulo-4-partes-4-a-7","modulo-4-partes-8-a-11","avaliacao-e-suap","adaptacoes-e-erros"];
  const savedDone = store.get(DONE_KEY, []);
  let done = new Set(Array.isArray(savedDone) ? savedDone.filter((id) => chapterIds.includes(id)) : []);
  const renderProgress = () => {
    const count = chapterIds.filter((id) => done.has(id)).length;
    $$("[data-check-for]").forEach((el) => el.classList.toggle("is-done", done.has(el.dataset.checkFor)));
    $$("[data-progress-label]").forEach((el) => { el.textContent = `${count} de ${chapterIds.length}`; });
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
    const original = btn.dataset.originalLabel || btn.textContent;
    btn.dataset.originalLabel = original;
    clearTimeout(Number(btn.dataset.copyTimer || 0));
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
    btn.dataset.copyTimer = String(setTimeout(() => { btn.textContent = original; btn.classList.remove("is-copied"); }, 1800));
  }));

  /* Busca instantânea */
  const input = $("#busca");
  const resultsBox = $("#resultados-busca");
  const index = Array.isArray(window.GUIA_SEARCH_INDEX) ? window.GUIA_SEARCH_INDEX : [];
  let activeIndex = -1;
  let currentResults = [];

  const accentPattern = (term) => [...normalize(term)].map((ch) => ({
    a: "[aáàâãä]", e: "[eéèêë]", i: "[iíìîï]", o: "[oóòôõö]", u: "[uúùûü]", c: "[cç]", n: "[nñ]",
  }[ch] || ch.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"))).join("");
  const highlight = (text, terms) => {
    let out = escapeHtml(text);
    terms.forEach((term) => {
      if (!term) return;
      out = out.replace(new RegExp(`(${accentPattern(term)})`, "ig"), "<mark>$1</mark>");
    });
    return out;
  };
  const snippetFor = (entry, terms) => {
    const text = entry.text || "";
    const normalized = normalize(text);
    let pos = -1;
    for (const term of terms) { pos = normalized.indexOf(normalize(term)); if (pos >= 0) break; }
    if (pos < 0) return text.slice(0, 190);
    const start = Math.max(0, pos - 75);
    const end = Math.min(text.length, pos + 155);
    return `${start ? "…" : ""}${text.slice(start, end)}${end < text.length ? "…" : ""}`;
  };
  const closeSearch = () => {
    if (!resultsBox || !input) return;
    resultsBox.hidden = true;
    input.setAttribute("aria-expanded", "false");
    input.removeAttribute("aria-activedescendant");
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
        if (!title.includes(term) && !chapter.includes(term) && !text.includes(term)) return { entry, score: 0 };
        if (title.includes(term)) score += 12;
        if (chapter.includes(term)) score += 5;
        if (text.includes(term)) score += 2;
      }
      if (title.includes(normalize(query))) score += 14;
      return { entry, score };
    }).filter((r) => r.score > 0).sort((a, b) => b.score - a.score).slice(0, 9).map((r) => r.entry);

    activeIndex = currentResults.length ? 0 : -1;
    resultsBox.innerHTML = currentResults.length
      ? currentResults.map((entry, i) => `
        <a id="resultado-busca-${i}" class="search-result${i === activeIndex ? " is-active" : ""}" role="option" aria-selected="${i === activeIndex}" href="${prefix}${escapeHtml(entry.url)}">
          <small>${escapeHtml(entry.chapter)}</small>
          <strong>${highlight(entry.title, terms)}</strong>
          <span>${highlight(snippetFor(entry, terms), terms)}</span>
        </a>`).join("")
      : `<div class="search-empty">Nada por aqui com “${escapeHtml(query)}”. Tente o nome do erro ou do conceito.</div>`;
    resultsBox.hidden = false;
    input.setAttribute("aria-expanded", "true");
    if (activeIndex >= 0) input.setAttribute("aria-activedescendant", `resultado-busca-${activeIndex}`);
    else input.removeAttribute("aria-activedescendant");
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
      input.setAttribute("aria-activedescendant", links[activeIndex].id);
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
    window.scrollTo({ top: 0, behavior: scrollBehavior() });
  }));

  /* Atalhos */
  document.addEventListener("keydown", (event) => {
    const typing = /INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName || "") || document.activeElement?.isContentEditable;
    if (event.key === "/" && !typing) { event.preventDefault(); input?.focus(); input?.select(); }
    if (event.key === "Escape") { setMenu(false); setTocDrawer(false); }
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
  toTop?.addEventListener("click", () => window.scrollTo({ top: 0, behavior: scrollBehavior() }));

  /* Destacar seção atual no sumário */
  const tocLinks = new Map($$("[data-toc-link]").map((a) => [a.dataset.tocLink, a]));
  if (tocLinks.size && "IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        tocLinks.forEach((link) => { link.classList.remove("is-active"); link.removeAttribute("aria-current"); });
        const active = tocLinks.get(entry.target.id);
        active?.classList.add("is-active");
        active?.setAttribute("aria-current", "location");
      });
    }, { rootMargin: "-18% 0px -72% 0px" });
    tocLinks.forEach((_, id) => { const el = document.getElementById(id); if (el) observer.observe(el); });
  }
})();

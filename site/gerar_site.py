#!/usr/bin/env python3
"""Gera o mini site do guia a partir dos capítulos em site/fonte/.

Sem dependências externas: usa só a biblioteca padrão do Python.
Uso, na raiz do repositório: python3 site/gerar_site.py
A saída vai para docs/, que é a pasta publicada no GitHub Pages.
"""
from __future__ import annotations

import html
import json
import re
import shutil
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FONTE = ROOT / "fonte"
SAIDA = ROOT.parent / "docs"
REPO = "https://github.com/isaacmendonca31-sudo/django-ifgoiano-guia-concursados"
CURSO = "https://mooc.ifgoiano.edu.br/enrol/index.php?id=394"

CHAPTERS = [
    {
        "file": "01-comecando.md", "slug": "comecando", "number": "01",
        "title": "Começando pelo começo", "short": "Começando",
        "kicker": "Antes da primeira aula",
        "summary": "Para quem é o guia, o que você vai construir, como estudar junto dos vídeos e os conceitos que voltam o curso inteiro.",
        "scope": "Público · método · conceitos", "offset": 0,
    },
    {
        "file": "02-ambiente.md", "slug": "ambiente", "number": "02",
        "title": "Ambiente no Windows 11 com VS Code", "short": "Ambiente",
        "kicker": "Prepare uma vez, use sempre",
        "summary": "Python, VS Code, .venv, dependências, Git, SQLite e o caminho opcional com PostgreSQL — sem instalar as versões antigas do material.",
        "scope": "Instalação · .venv · banco", "offset": 0,
    },
    {
        "file": "03-modulos-1-a-3.md", "slug": "modulos-1-a-3", "number": "03",
        "title": "Módulos 1 a 3: a base do sistema", "short": "Módulos 1–3",
        "kicker": "Projeto, rotas, views e templates",
        "summary": "O mapa do projeto final e os primeiros passos: subir o servidor, criar o app edu e trocar a tela padrão por páginas suas com estilo.",
        "scope": "Arquitetura · MVT · estáticos", "offset": 0,
    },
    {
        "file": "04-modulo-4-partes-1-a-3.md", "slug": "modulo-4-partes-1-a-3", "number": "04",
        "title": "Módulo 4, partes 4.1 a 4.3", "short": "Módulo 4 · 4.1–4.3",
        "kicker": "Templates melhores e Admin",
        "summary": "Herança e partials sem repetir cabeçalho, dados aparecendo na tela, página de detalhe e um Admin configurado para trabalhar de verdade.",
        "scope": "Partials · dados · Admin", "offset": -1,
    },
    {
        "file": "05-modulo-4-partes-4-a-7.md", "slug": "modulo-4-partes-4-a-7", "number": "05",
        "title": "Módulo 4, partes 4.4 a 4.7", "short": "Módulo 4 · 4.4–4.7",
        "kicker": "Modelos, cursos e formulários",
        "summary": "Aluno ligado ao usuário, modelo Curso com upload, telas de cadastro e login e a diferença prática entre GET, POST e CSRF.",
        "scope": "Relacionamentos · mídia · CSRF", "offset": -1,
    },
    {
        "file": "06-modulo-4-partes-8-a-11.md", "slug": "modulo-4-partes-8-a-11", "number": "06",
        "title": "Módulo 4, partes 4.8 a 4.11", "short": "Módulo 4 · 4.8–4.11",
        "kicker": "O sistema fecha o ciclo",
        "summary": "Autenticação, dashboard, matrícula, busca, mensagens, paginação e o cadastro completo com Forms e ModelForms validados.",
        "scope": "Login · matrícula · validação", "offset": -1,
    },
    {
        "file": "07-avaliacao-e-suap.md", "slug": "avaliacao-e-suap", "number": "07",
        "title": "Avaliação do curso e relação com o SUAP", "short": "Avaliação e SUAP",
        "kicker": "Vale a pena? Para quem?",
        "summary": "Notas por módulo com o porquê de cada uma, pontos fortes, limitações, veredito e o que o curso realmente ajuda a entender do SUAP.",
        "scope": "Notas · veredito · próximos estudos", "offset": 0,
    },
    {
        "file": "08-adaptacoes-e-erros.md", "slug": "adaptacoes-e-erros", "number": "08",
        "title": "Adaptações e erros rápidos", "short": "Adaptações e erros",
        "kicker": "Consulta rápida",
        "summary": "Tudo que foi corrigido em relação ao material original e uma tabela de sintomas para destravar sem reler o guia inteiro.",
        "scope": "Correções · sintomas · soluções", "offset": 0,
    },
]

# slug do título -> (capítulo, slug) para reescrever links internos do GUIA.md
HEADING_MAP: dict[str, tuple[str, str]] = {}
CURRENT_CHAPTER = ""


def slugify(text: str) -> str:
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE)
    text = re.sub(r"[\s_]+", "-", text)
    return text.strip("-")


def plain(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.S)
    text = re.sub(r"`([^`]*)`", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[#>*_|]", " ", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"\*([^*]+)\*", r"\1", text)
    return re.sub(r"\s+", " ", text).strip()


def rewrite_url(url: str) -> str:
    if url.startswith("#"):
        target = HEADING_MAP.get(url[1:])
        if target:
            chapter, anchor = target
            if chapter == CURRENT_CHAPTER:
                return f"#{anchor}"
            return f"{chapter}.html#{anchor}"
        return url
    if re.match(r"^(https?:|mailto:)", url):
        return url
    clean = url.lstrip("./")
    if clean.startswith(("etapas/", "projeto-final/")):
        kind = "tree" if clean.endswith("/") else "blob"
        return f"{REPO}/{kind}/main/{clean.rstrip('/')}"
    if clean in {"LICENSE", "GUIA.md", "README.md", "docker-compose.yml"}:
        return f"{REPO}/blob/main/{clean}"
    return url


def inline(text: str) -> str:
    """Markdown inline suficiente para este guia, com HTML sempre escapado."""
    stash: list[str] = []

    def keep(value: str) -> str:
        stash.append(value)
        return f"\x00{len(stash)-1}\x00"

    # código inline primeiro: nada dentro dele é interpretado
    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{html.escape(m.group(1))}</code>"), text)
    # links
    def link(m: re.Match) -> str:
        label, url = m.group(1), m.group(2).strip()
        href = html.escape(rewrite_url(url), quote=True)
        external = ' target="_blank" rel="noopener noreferrer"' if url.startswith("http") else ""
        return keep(f'<a href="{href}"{external}>{inline(label)}</a>')
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", link, text)
    # autolinks <https://...>
    text = re.sub(r"<(https?://[^>\s]+)>",
                  lambda m: keep(f'<a href="{html.escape(m.group(1), quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(m.group(1))}</a>'),
                  text)
    text = html.escape(text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\w)\*([^*\n]+)\*(?!\w)", r"<em>\1</em>", text)
    text = re.sub(r"~~([^~]+)~~", r"<del>\1</del>", text)
    for i, value in enumerate(stash):
        text = text.replace(f"\x00{i}\x00", value)
    return text


LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")


def is_table_sep(line: str) -> bool:
    return bool(re.fullmatch(r"\|(?:\s*:?-{3,}:?\s*\|)+", line.strip()))


def split_row(line: str) -> list[str]:
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def render_list(lines: list[str], i: int, base_indent: int, offset: int) -> tuple[str, int]:
    first = LIST_RE.match(lines[i])
    ordered = bool(re.match(r"\d", first.group(2)))
    start = int(re.match(r"\d+", first.group(2)).group()) if ordered else 1
    items: list[list[str]] = []
    while i < len(lines):
        line = lines[i]
        m = LIST_RE.match(line)
        if m and len(m.group(1)) == base_indent and bool(re.match(r"\d", m.group(2))) == ordered:
            items.append([m.group(3)])
            i += 1
            continue
        if not line.strip():
            # linha em branco só continua a lista se o próximo bloco pertencer a ela
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                nm = LIST_RE.match(lines[j])
                indent = len(lines[j]) - len(lines[j].lstrip())
                if items and ((nm and len(nm.group(1)) >= base_indent) or indent > base_indent):
                    items[-1].append("")
                    i += 1
                    continue
            break
        indent = len(line) - len(line.lstrip())
        if items and indent > base_indent:
            items[-1].append(line[base_indent + 2:] if len(line) > base_indent + 2 else line.strip())
            i += 1
            continue
        break
    tag = "ol" if ordered else "ul"
    start_attr = f' start="{start}"' if ordered and start != 1 else ""
    out = [f"<{tag}{start_attr}>"]
    for item in items:
        body = render_blocks(item, offset, in_list=True)
        # item simples não precisa de <p> dentro do <li>
        if body.startswith("<p>") and body.count("<p>") == 1 and body.endswith("</p>"):
            body = body[3:-4]
        out.append(f"<li>{body}</li>")
    out.append(f"</{tag}>")
    return "\n".join(out), i


def render_blocks(lines: list[str], offset: int = 0, in_list: bool = False) -> str:
    out: list[str] = []
    i = 0
    code_no = 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        fence = re.match(r"^(\s*)```(\S*)\s*$", line)
        if fence:
            indent, lang = len(fence.group(1)), fence.group(2) or "texto"
            i += 1
            buf = []
            while i < len(lines) and not re.match(r"^\s*```\s*$", lines[i]):
                buf.append(lines[i][indent:] if len(lines[i]) >= indent else lines[i])
                i += 1
            i += 1
            code_no += 1
            code = "\n".join(buf).rstrip("\n")
            out.append(
                f'<figure class="codeblock"><figcaption><span>{html.escape(lang)}</span>'
                f'<button type="button" class="copy-btn" data-copy aria-label="Copiar código">Copiar</button></figcaption>'
                f'<pre><code class="language-{html.escape(lang, quote=True)}">{html.escape(code)}</code></pre></figure>'
            )
            continue
        heading = HEADING_RE.match(line)
        if heading:
            level = min(6, max(2, len(heading.group(1)) + offset))
            title = heading.group(2).strip()
            anchor = slugify(title)
            out.append(
                f'<h{level} id="{anchor}"><a class="anchor" href="#{anchor}" '
                f'aria-label="Link direto para {html.escape(title, quote=True)}">#</a>{inline(title)}</h{level}>'
            )
            i += 1
            continue
        if re.fullmatch(r"\s*(-{3,}|\*{3,}|_{3,})\s*", line):
            out.append("<hr>")
            i += 1
            continue
        if line.lstrip().startswith(">"):
            buf = []
            while i < len(lines) and (lines[i].lstrip().startswith(">") or (lines[i].strip() and buf and not HEADING_RE.match(lines[i]))):
                if lines[i].lstrip().startswith(">"):
                    buf.append(re.sub(r"^\s*>\s?", "", lines[i]))
                    i += 1
                else:
                    break
            inner = render_blocks(buf, offset)
            text_plain = plain(" ".join(buf)).lower()
            kind = "warning" if text_plain.startswith("aviso") else "note"
            label = "Aviso" if kind == "warning" else "Para situar"
            out.append(f'<aside class="callout callout-{kind}"><p class="callout-label">{label}</p>{inner}</aside>')
            continue
        if "|" in line and i + 1 < len(lines) and is_table_sep(lines[i + 1]):
            headers = split_row(line)
            aligns = []
            for cell in split_row(lines[i + 1]):
                aligns.append("center" if cell.startswith(":") and cell.endswith(":") else
                              "right" if cell.endswith(":") else "left")
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i]))
                i += 1
            head = "".join(f'<th scope="col" style="text-align:{a}">{inline(h)}</th>' for h, a in zip(headers, aligns))
            body_rows = []
            for row in rows:
                cells = []
                for idx, cell in enumerate(row):
                    align = aligns[idx] if idx < len(aligns) else "left"
                    if re.fullmatch(r"[1-5]", cell):
                        cells.append(f'<td style="text-align:{align}"><span class="score score-{cell}" role="img" aria-label="nota {cell} de 5">{cell}</span></td>')
                    else:
                        cells.append(f'<td style="text-align:{align}">{inline(cell)}</td>')
                body_rows.append("<tr>" + "".join(cells) + "</tr>")
            out.append(
                '<div class="table-wrap" tabindex="0" role="region" aria-label="Tabela rolável">'
                f'<table><thead><tr>{head}</tr></thead><tbody>{"".join(body_rows)}</tbody></table></div>'
            )
            continue
        lm = LIST_RE.match(line)
        if lm:
            rendered, i = render_list(lines, i, len(lm.group(1)), offset)
            out.append(rendered)
            continue
        # parágrafo: junta linhas até um bloco novo
        buf = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip():
            nxt = lines[i]
            if (HEADING_RE.match(nxt) or re.match(r"^\s*```", nxt) or LIST_RE.match(nxt)
                    or nxt.lstrip().startswith(">") or ("|" in nxt and i + 1 < len(lines) and is_table_sep(lines[i + 1]))):
                break
            buf.append(nxt.strip())
            i += 1
        text = " ".join(buf)
        rendered = inline(text)
        if text.startswith("**Resultado esperado:**"):
            out.append(f'<aside class="callout callout-success"><p class="callout-label">Resultado esperado</p><p>{rendered}</p></aside>')
        elif text.startswith("**Se der errado:**") and text.rstrip().endswith(":**"):
            # título do bloco; a lista seguinte é agrupada no pós-processamento
            out.append('<div class="callout callout-danger"><p class="callout-label">Se der errado</p><!--danger-list--></div>')
        elif text.startswith("**Se der errado:**"):
            out.append(f'<aside class="callout callout-danger"><p class="callout-label">Se der errado</p><p>{rendered}</p></aside>')
        elif re.match(r"^\*\*(Objetivo|Arquivos|Ação|Resultado|Importante|Atenção|Dica):\*\*", text):
            out.append(f'<p class="lead-label">{rendered}</p>')
        else:
            out.append(f"<p>{rendered}</p>")
    result = "\n".join(out)
    # agrupa a lista que vem logo depois de um título "Se der errado"
    result = re.sub(
        r'<div class="callout callout-danger"><p class="callout-label">Se der errado</p><!--danger-list--></div>\s*(<ul>.*?</ul>)',
        r'<aside class="callout callout-danger"><p class="callout-label">Se der errado</p>\1</aside>',
        result, flags=re.S)
    result = result.replace("<!--danger-list-->", "")
    return result


def headings_of(text: str, offset: int) -> list[tuple[int, str, str]]:
    found = []
    in_code = False
    for line in text.splitlines():
        if re.match(r"^\s*```", line):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = HEADING_RE.match(line)
        if m:
            level = min(6, max(2, len(m.group(1)) + offset))
            title = plain(m.group(2))
            found.append((level, title, slugify(m.group(2))))
    return found


def search_entries(chapter: dict, text: str) -> list[dict]:
    entries = []
    current_title = chapter["title"]
    current_anchor = ""
    buf: list[str] = []

    def flush():
        body = plain("\n".join(buf))
        if body:
            entries.append({
                "chapter": chapter["short"], "title": current_title,
                "url": f"capitulos/{chapter['slug']}.html" + (f"#{current_anchor}" if current_anchor else ""),
                "text": body[:1400],
            })

    in_code = False
    for line in text.splitlines():
        if re.match(r"^\s*```", line):
            in_code = not in_code
            continue
        m = HEADING_RE.match(line) if not in_code else None
        if m and len(m.group(1)) <= 3:
            flush()
            buf = []
            current_title = plain(m.group(2))
            current_anchor = slugify(m.group(2))
        else:
            buf.append(line)
    flush()
    return entries


LOGO = """<svg class="logo-mark" viewBox="0 0 44 44" aria-hidden="true"><rect x="3" y="3" width="38" height="38" rx="10"/><path d="M15 13v18M15 13h7a9 9 0 0 1 0 18h-7" fill="none"/></svg>"""

ICONS = {
    "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
    "theme": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5Z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>',
    "external": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5M19 5l-8 8M19 14v5H5V5h5"/></svg>',
    "top": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5m-6 6 6-6 6 6"/></svg>',
    "collapse-left": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m14 6-6 6 6 6M20 5v14"/></svg>',
    "collapse-right": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m10 6 6 6-6 6M4 5v14"/></svg>',
    "focus": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',
    "toc": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6h11M9 12h11M9 18h11M4.5 6h.01M4.5 12h.01M4.5 18h.01"/></svg>',
    "close": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m6 6 12 12M18 6 6 18"/></svg>',
}


def sidebar(prefix: str, current: str | None) -> str:
    items = []
    home_current = ' aria-current="page"' if current is None else ""
    items.append(
        f'<li><a class="nav-link{" is-current" if current is None else ""}" href="{prefix}index.html"{home_current} aria-label="Início" title="Início">'
        f'<span class="nav-num" aria-hidden="true">⌂</span><span class="nav-label">Início</span></a></li>'
    )
    for ch in CHAPTERS:
        cur = ' aria-current="page"' if current == ch["slug"] else ""
        label = html.escape(ch["short"])
        items.append(
            f'<li><a class="nav-link{" is-current" if current == ch["slug"] else ""}" href="{prefix}capitulos/{ch["slug"]}.html"{cur} aria-label="Capítulo {ch["number"]}: {label}" title="Capítulo {ch["number"]}: {label}">'
            f'<span class="nav-num" aria-hidden="true">{ch["number"]}</span><span class="nav-label">{label}</span>'
            f'<span class="nav-check" data-check-for="{ch["slug"]}" aria-hidden="true">{ICONS["check"]}</span></a></li>'
        )
    links = [
        (REPO, "Repositório"),
        (f"{REPO}/tree/main/projeto-final", "Projeto final"),
        (f"{REPO}/tree/main/etapas", "Código por etapa"),
        (CURSO, "Curso oficial"),
    ]
    links_html = "".join(
        f'<a href="{url}" target="_blank" rel="noopener noreferrer" aria-label="{name} (abre em nova aba)" title="{name} (abre em nova aba)"><span class="nav-label">{name}</span>{ICONS["external"]}</a>'
        for url, name in links
    )
    return f"""
<aside class="sidebar" id="sidebar" aria-label="Capítulos do guia">
  <div class="sidebar-head">
    <a class="brand" href="{prefix}index.html" aria-label="Guia Django, página inicial">{LOGO}<span class="brand-text"><strong>Guia Django</strong><small>IF Goiano · VS Code</small></span></a>
    <button type="button" class="rail-btn" data-collapse-left aria-expanded="true" aria-controls="sidebar" aria-label="Recolher barra de capítulos" title="Recolher capítulos">{ICONS['collapse-left']}</button>
  </div>
  <div class="progress" aria-label="Progresso nos capítulos">
    <div class="progress-head"><span class="nav-label">Progresso</span><strong data-progress-label>0 de {len(CHAPTERS)}</strong></div>
    <div class="progress-track" role="progressbar" aria-label="Capítulos concluídos" aria-valuemin="0" aria-valuemax="{len(CHAPTERS)}" aria-valuenow="0" data-progress-bar><span></span></div>
  </div>
  <nav aria-label="Capítulos"><ol class="nav-list">{''.join(items)}</ol></nav>
  <div class="sidebar-links">{links_html}</div>
  <div class="resize-handle handle-left" data-resize="left" role="separator" tabindex="0" aria-orientation="vertical" aria-label="Redimensionar barra de capítulos. Use as setas do teclado ou arraste. Duplo clique restaura o padrão." aria-valuemin="220" aria-valuemax="360" aria-valuenow="264" title="Arraste para redimensionar · duplo clique restaura"></div>
</aside>
<div class="scrim" data-close-menu hidden></div>"""

def shell(*, title: str, description: str, prefix: str, current: str | None, main: str, body_class: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44'%3E%3Crect width='44' height='44' rx='10' fill='%2314532d'/%3E%3Cpath d='M15 13v18M15 13h7a9 9 0 0 1 0 18h-7' fill='none' stroke='%23ffffff' stroke-width='3.4' stroke-linecap='round'/%3E%3C/svg%3E">
<script>try{{var t=localStorage.getItem('guia-django-tema');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;else if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.dataset.theme='dark';var l=JSON.parse(localStorage.getItem('guia-django-layout-v2')||'null');if(l&&typeof l==='object'){{var lw=Math.min(360,Math.max(220,Number(l.leftW)||264));var tw=Math.min(340,Math.max(180,Number(l.tocW)||240));document.documentElement.style.setProperty('--sidebar-w',lw+'px');document.documentElement.style.setProperty('--toc-w',tw+'px');}}}}catch(e){{}}</script>
<link rel="stylesheet" href="{prefix}assets/style.css">
</head>
<body class="{body_class}" data-current="{current or 'inicio'}">
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<div class="reading-progress" aria-hidden="true"><span data-reading-progress></span></div>
{sidebar(prefix, current)}
<div class="page">
  <header class="topbar">
    <button type="button" class="icon-btn menu-btn" data-open-menu aria-label="Abrir capítulos" aria-controls="sidebar" aria-expanded="false">{ICONS['menu']}</button>
    <a class="top-brand" href="{prefix}index.html">{LOGO}<span>Guia Django</span></a>
    <div class="search" role="search">
      <label class="sr-only" for="busca">Buscar no guia</label>
      {ICONS['search']}
      <input id="busca" type="search" placeholder="Buscar no guia…" autocomplete="off" role="combobox" aria-autocomplete="list" aria-expanded="false" aria-controls="resultados-busca">
      <kbd aria-hidden="true">/</kbd>
      <div class="search-results" id="resultados-busca" role="listbox" aria-label="Resultados da busca" hidden></div>
    </div>
    <button type="button" class="icon-btn" data-focus-toggle aria-pressed="false" aria-label="Modo foco: recolher as barras laterais" title="Modo foco">{ICONS['focus']}</button>
    <button type="button" class="icon-btn" data-theme-toggle aria-label="Alternar tema claro e escuro">{ICONS['theme']}</button>
  </header>
  <main id="conteudo" class="main" tabindex="-1">
{main}
  </main>
  <footer class="footer">
    <p><strong>Guia de estudo independente.</strong> Não é material oficial do IF Goiano nem da Câmara Municipal de Goiânia e não substitui o curso.</p>
    <p><a href="{CURSO}" target="_blank" rel="noopener noreferrer">Curso oficial no IF Goiano</a> · <a href="{REPO}" target="_blank" rel="noopener noreferrer">Repositório de referência</a> · Material original sob licença MIT.</p>
  </footer>
</div>
<button type="button" class="to-top" data-to-top aria-label="Voltar ao topo">{ICONS['top']}</button>
<script src="{prefix}assets/search-index.js"></script>
<script src="{prefix}assets/app.js"></script>
</body>
</html>
"""

def chapter_page(ch: dict, text: str, index: int) -> str:
    global CURRENT_CHAPTER
    CURRENT_CHAPTER = ch["slug"]
    body = render_blocks(text.splitlines(), ch["offset"])
    if ch["slug"] in {"ambiente", "avaliacao-e-suap", "adaptacoes-e-erros"}:
        # O primeiro título da fonte repete o título da página; mantém só a âncora.
        body = re.sub(r'<h2 id="([^"]+)">.*?</h2>', r'<span id="\1" class="anchor-target"></span>', body, count=1, flags=re.S)
    heads = [h for h in headings_of(text, ch["offset"]) if h[0] <= 3]
    toc_items = "".join(
        f'<li class="toc-level-{level}"><a href="#{anchor}" data-toc-link="{anchor}">{html.escape(title)}</a></li>'
        for level, title, anchor in heads
    )
    prev_ch = CHAPTERS[index - 1] if index > 0 else None
    next_ch = CHAPTERS[index + 1] if index + 1 < len(CHAPTERS) else None
    prev_link = (f'<a class="pager-card" href="{prev_ch["slug"]}.html"><span>← Anterior</span><strong>{html.escape(prev_ch["title"])}</strong></a>'
                 if prev_ch else '<a class="pager-card" href="../index.html"><span>← Voltar</span><strong>Página inicial</strong></a>')
    next_link = (f'<a class="pager-card pager-next" href="{next_ch["slug"]}.html"><span>Próximo →</span><strong>{html.escape(next_ch["title"])}</strong></a>'
                 if next_ch else f'<a class="pager-card pager-next" href="{REPO}" target="_blank" rel="noopener noreferrer"><span>Continuar no código →</span><strong>Repositório de referência</strong></a>')
    main = f"""
<article class="chapter">
  <nav class="breadcrumb" aria-label="Você está aqui"><a href="../index.html">Início</a><span aria-hidden="true">/</span><span>Capítulo {ch['number']}</span></nav>
  <header class="chapter-head">
    <p class="eyebrow">{html.escape(ch['kicker'])}</p>
    <h1>{html.escape(ch['title'])}</h1>
    <p class="chapter-summary">{html.escape(ch['summary'])}</p>
    <p class="chapter-meta">{html.escape(ch['scope'])} · Windows 11 · VS Code · Django 5.2 LTS</p>
    <button type="button" class="toc-open-btn" data-open-toc aria-expanded="false" aria-controls="toc">{ICONS['toc']} Nesta página</button>
  </header>
  <div class="chapter-layout">
    <div class="prose">
{body}
      <section class="done-card" aria-label="Concluir capítulo">
        <div><h2>Terminou este capítulo?</h2><p>Marque para acompanhar seu caminho na barra lateral. Você pode desmarcar quando quiser revisar.</p></div>
        <button type="button" class="done-btn" data-done-toggle="{ch['slug']}" aria-pressed="false">{ICONS['check']}<span>Marcar como concluído</span></button>
      </section>
      <nav class="pager" aria-label="Capítulo anterior e próximo">{prev_link}{next_link}</nav>
    </div>
    <aside class="toc" id="toc" aria-label="Neste capítulo">
      <div class="resize-handle handle-toc" data-resize="toc" role="separator" tabindex="0" aria-orientation="vertical" aria-label="Redimensionar sumário. Use as setas do teclado ou arraste. Duplo clique restaura o padrão." aria-valuemin="180" aria-valuemax="340" aria-valuenow="240" title="Arraste para redimensionar · duplo clique restaura"></div>
      <div class="toc-head">
        <p>Neste capítulo</p>
        <button type="button" class="rail-btn" data-collapse-toc aria-expanded="true" aria-controls="toc" aria-label="Recolher sumário" title="Recolher sumário">{ICONS['collapse-right']}</button>
        <button type="button" class="rail-btn toc-close" data-close-toc aria-label="Fechar sumário">{ICONS['close']}</button>
      </div>
      <ol class="toc-list">{toc_items}</ol>
      <span class="toc-rail-label" aria-hidden="true">Nesta página</span>
    </aside>
  </div>
</article>"""
    return shell(title=f"{ch['title']} · Guia Django", description=ch["summary"],
                 prefix="../", current=ch["slug"], main=main, body_class="chapter-page")


def home_page(intro_text: str) -> str:
    global CURRENT_CHAPTER
    CURRENT_CHAPTER = ""
    lines = intro_text.splitlines()
    start = next((i for i, l in enumerate(lines) if l.startswith(">")), 0)
    intro_html = render_blocks(lines[start:], 0)
    rows = []
    for ch in CHAPTERS:
        rows.append(f"""
<a class="chapter-row" href="capitulos/{ch['slug']}.html">
  <span class="row-number" aria-hidden="true">{ch['number']}</span>
  <span class="row-main"><strong>{html.escape(ch['title'])}</strong><span>{html.escape(ch['summary'])}</span></span>
  <span class="row-scope">{html.escape(ch['scope'])}</span>
  <span class="row-check" data-check-for="{ch['slug']}" aria-hidden="true">{ICONS['check']}</span>
  <span class="row-arrow" aria-hidden="true">{ICONS['arrow']}</span>
</a>""")
    main = f"""
<section class="hero">
  <p class="eyebrow">Curso do IF Goiano · Windows 11 · VS Code · Django 5.2 LTS</p>
  <h1>Aprenda Django sem brigar com o ambiente.</h1>
  <p class="hero-lead">Um guia leve para acompanhar os vídeos e o material do curso no seu computador de hoje: passo a passo no VS Code, código corrigido para as versões atuais, resultado esperado em cada etapa e ajuda rápida quando algo quebra.</p>
  <div class="hero-actions">
    <a class="btn btn-primary" href="capitulos/ambiente.html">Começar pelo ambiente {ICONS['arrow']}</a>
    <a class="btn btn-ghost" href="capitulos/comecando.html">Entender o caminho</a>
  </div>
  <ul class="hero-points">
    <li>Para concursados e quem está chegando ao Django</li>
    <li>SQLite por padrão, sem servidor de banco</li>
    <li>Código por etapa e projeto final no GitHub</li>
  </ul>
  <ol class="flow" aria-label="Como uma página do Django funciona">
    <li><strong>rota</strong><span>o endereço</span></li>
    <li><strong>view</strong><span>recebe e decide</span></li>
    <li><strong>model</strong><span>dados e banco</span></li>
    <li><strong>template</strong><span>a tela</span></li>
  </ol>
  <p class="flow-note">É esse ciclo que organiza o projeto do curso e também sistemas grandes como o SUAP.</p>
</section>

<section class="path-section" aria-labelledby="caminho">
  <div class="section-head">
    <h2 id="caminho">Caminho recomendado</h2>
    <p>Um capítulo de cada vez, junto da aula. Deixe o vídeo de um lado e o capítulo do outro; quando a aula fizer algo no PyCharm ou no Ubuntu, faça aqui do jeito Windows e VS Code.</p>
  </div>
  <div class="chapter-list">{''.join(rows)}</div>
</section>

<section class="home-notes">
  <article>
    <h2>Código para conferir</h2>
    <p>A ideia é digitar junto com a aula. Use o código das etapas para conferir cada fase e o projeto final para ver o sistema completo, comentado e testado.</p>
    <p class="note-links">
      <a href="{REPO}/tree/main/etapas" target="_blank" rel="noopener noreferrer">Código por etapa</a>
      <a href="{REPO}/tree/main/projeto-final" target="_blank" rel="noopener noreferrer">Projeto final</a>
      <a href="{REPO}" target="_blank" rel="noopener noreferrer">Repositório completo</a>
    </p>
  </article>
  <article>
    <h2>Travou em algum erro?</h2>
    <p>Procure pelo sintoma, não pelo capítulo. Use a busca no topo — experimente <button type="button" class="inline-search" data-search-term="NoReverseMatch">NoReverseMatch</button>, <button type="button" class="inline-search" data-search-term="ExecutionPolicy">ExecutionPolicy</button> ou <button type="button" class="inline-search" data-search-term="TemplateDoesNotExist">TemplateDoesNotExist</button> — ou abra a tabela de erros rápidos.</p>
    <p class="note-links"><a href="capitulos/adaptacoes-e-erros.html#10-apêndice-de-erros-rápidos">Abrir erros rápidos</a></p>
  </article>
</section>

<section class="intro-section" aria-labelledby="sobre-guia">
  <h2 id="sobre-guia">Sobre este guia</h2>
  <div class="prose intro-prose">{intro_html}</div>
</section>"""
    return shell(title="Guia Django do IF Goiano no VS Code",
                 description="Mini site de estudo para acompanhar o curso de Django do IF Goiano no Windows 11 com VS Code e Django 5.2 LTS.",
                 prefix="", current=None, main=main, body_class="home-page")

def main() -> None:
    texts = {ch["slug"]: (FONTE / ch["file"]).read_text(encoding="utf-8") for ch in CHAPTERS}
    intro = (FONTE / "inicio.md").read_text(encoding="utf-8")
    for ch in CHAPTERS:
        for _level, _title, anchor in headings_of(texts[ch["slug"]], ch["offset"]):
            HEADING_MAP.setdefault(anchor, (ch["slug"], anchor))

    out_chapters = SAIDA / "capitulos"
    out_assets = SAIDA / "assets"
    SAIDA.mkdir(exist_ok=True)
    out_chapters.mkdir(exist_ok=True)
    out_assets.mkdir(exist_ok=True)
    for asset in (FONTE / "assets").iterdir():
        if asset.is_file():
            shutil.copyfile(asset, out_assets / asset.name)

    (SAIDA / "index.html").write_text(home_page(intro), encoding="utf-8")
    entries: list[dict] = []
    for idx, ch in enumerate(CHAPTERS):
        page = chapter_page(ch, texts[ch["slug"]], idx)
        (out_chapters / f"{ch['slug']}.html").write_text(page, encoding="utf-8")
        entries.extend(search_entries(ch, texts[ch["slug"]]))
    index_js = "window.GUIA_SEARCH_INDEX = " + json.dumps(entries, ensure_ascii=False, separators=(",", ":")) + ";\n"
    (out_assets / "search-index.js").write_text(index_js, encoding="utf-8")
    print(f"Geradas {len(CHAPTERS) + 1} páginas e {len(entries)} trechos de busca.")


if __name__ == "__main__":
    main()

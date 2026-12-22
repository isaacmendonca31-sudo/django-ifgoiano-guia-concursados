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
        "title": "Antes de começar", "short": "Antes de começar",
        "kicker": "Leia antes da primeira aula",
        "summary": "Curso de um lado, guia do outro. O conteúdo vale. Use as versões deste guia.",
        "scope": "Entenda o guia em 5 min",
        "time": "cerca de 20 min", "sections": "seções 1 a 3",
        "key": "Aula de um lado, guia do outro. Não avance com o resultado errado.",
        "mission": "Preparação", "offset": 0,
    },
    {
        "file": "02-ambiente.md", "slug": "ambiente", "number": "02",
        "title": "Preparar o computador", "short": "Preparar o computador",
        "kicker": "Faça uma vez, use em todas as aulas",
        "summary": "Instale VS Code, Python 3.12 e Git. Sem (.venv) no terminal, não rode comando nenhum.",
        "scope": "Instale e confira versões",
        "time": "40 a 60 min", "sections": "seção 4",
        "key": "Instala, confere a versão, só então avança; sem (.venv), não rodo comando do projeto.",
        "mission": "Preparação", "offset": 0,
    },
    {
        "file": "03-modulos-1-a-3.md", "slug": "modulos-1-a-3", "number": "03",
        "title": "Primeira página", "short": "Primeira página",
        "kicker": "A base do sistema",
        "summary": "Rota chama, view responde, página aparece.",
        "scope": "Crie sua primeira página",
        "time": "2 a 3 h", "sections": "seções 5 e 6",
        "key": "Rota chama a view, a view busca no model e entrega o template.",
        "mission": "Missão A — a primeira página", "offset": 0,
    },
    {
        "file": "04-modulo-4-partes-1-a-3.md", "slug": "modulo-4-partes-1-a-3", "number": "04",
        "title": "Templates e Admin", "short": "Templates e Admin",
        "kicker": "Menos repetição, dados na tela",
        "summary": "Template desenha, contexto entrega, Admin cadastra.",
        "scope": "Reaproveite cabeçalho e cadastre no Admin",
        "time": "cerca de 2 h", "sections": "partes 4.1 a 4.3",
        "key": "O que se repete fica no base.html; link interno usa o nome da rota.",
        "mission": "Missão B — dados de verdade", "offset": -1,
    },
    {
        "file": "05-modulo-4-partes-4-a-7.md", "slug": "modulo-4-partes-4-a-7", "number": "05",
        "title": "Modelos, cadastro e login", "short": "Modelos, cadastro e login",
        "kicker": "Aluno, cursos e formulários",
        "summary": "Model guarda, tela mostra, cadastro e login entram aqui (Parte 4.6).",
        "scope": "Guarde dados e monte cadastro",
        "time": "2 a 3 h", "sections": "partes 4.4 a 4.7",
        "key": "Formulário que muda dados usa POST com o token CSRF.",
        "mission": "Missão B/C — dados e usuário", "offset": -1,
    },
    {
        "file": "06-modulo-4-partes-8-a-11.md", "slug": "modulo-4-partes-8-a-11", "number": "06",
        "title": "Formulários e listas", "short": "Formulários e listas",
        "kicker": "O sistema funcionando inteiro",
        "summary": "Formulário confere, lista encontra, matrícula confirma.",
        "scope": "Valide formulário e encontre na lista",
        "time": "cerca de 3 h", "sections": "partes 4.8 a 4.11",
        "key": "Valide no servidor, mostre a mensagem e redirecione depois de salvar.",
        "mission": "Missão C/D — usuário e sistema utilizável", "offset": -1,
    },
    {
        "file": "07-avaliacao-e-suap.md", "slug": "avaliacao-e-suap", "number": "07",
        "title": "Avaliação e SUAP", "short": "Avaliação e SUAP",
        "kicker": "Notas, limites e próximos estudos",
        "summary": "Curso ensina, guia traduz, SUAP é o próximo passo.",
        "scope": "Confira o curso e o próximo passo SUAP",
        "time": "cerca de 30 min", "sections": "seções 7 e 8",
        "key": "O curso ensina a base do Django; manter o SUAP exige estudar o SUAP em si.",
        "mission": "Missão E — trabalho real", "offset": 0,
    },
    {
        "file": "08-adaptacoes-e-erros.md", "slug": "adaptacoes-e-erros", "number": "08",
        "title": "Erros rápidos", "short": "Erros rápidos",
        "kicker": "Consulta rápida quando algo quebra",
        "summary": "Leia o erro, ache a linha, corrija uma coisa.",
        "scope": "Ache o erro e corrija uma coisa",
        "time": "consulta rápida", "sections": "seções 9 e 10",
        "key": "Copie o nome exato do erro e procure pelo sintoma.",
        "mission": "Consulta — erros rápidos", "offset": 0,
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
    text = re.sub(r"</?(?:details|summary)>", " ", text)
    text = re.sub(r"\[\[video:[^\]]+\]\]", " ", text)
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
            caption = {"powershell": "Digite no terminal (PowerShell)",
                       "python": "Código Python — digite no arquivo indicado",
                       "html": "Código do template — digite no arquivo indicado",
                       "texto": "Exemplo"}.get(lang, lang)
            out.append(
                f'<figure class="codeblock"><figcaption><span>{html.escape(caption)}</span>'
                f'<button type="button" class="copy-btn" data-copy aria-label="Copiar código">Copiar</button></figcaption>'
                f'<pre><code class="language-{html.escape(lang, quote=True)}">{html.escape(code)}</code></pre></figure>'
            )
            continue
        marcador = re.fullmatch(r"\s*\[\[video:([A-Za-z0-9._-]+)\]\]\s*", line)
        if marcador:
            out.append(video_figure(marcador.group(1)))
            i += 1
            continue
        abre = re.fullmatch(r"\s*<details><summary>([^<]{1,60})</summary>\s*", line)
        if abre:
            buf = []
            i += 1
            while i < len(lines) and not re.fullmatch(r"\s*</details>\s*", lines[i]):
                buf.append(lines[i])
                i += 1
            i += 1  # consome o </details>
            inner = render_blocks(buf, offset)
            out.append(
                f'<details class="resposta-recolhivel"><summary>{html.escape(abre.group(1))}</summary>{inner}</details>'
            )
            continue
        heading = HEADING_RE.match(line)
        if heading:
            level = min(6, max(2, len(heading.group(1)) + offset))
            title = heading.group(2).strip()
            anchor = slugify(title)
            out.append(
                f'<h{level} id="{anchor}"><a class="anchor" href="#{anchor}" '
                f'aria-label="Link direto para esta seção">#</a>{inline(title)}</h{level}>'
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
            # o rótulo da caixa já diz "Aviso": não repetir no texto
            inner = re.sub(r"<p><strong>Aviso:</strong>\s*", "<p>", inner, count=1)
            text_plain = plain(" ".join(buf)).lower()
            kind = "warning" if text_plain.startswith("aviso") else "note"
            label = "Aviso" if kind == "warning" else "Informação"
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
                        cells.append(f'<td style="text-align:{align}"><span class="score score-{cell}" aria-label="nota {cell} de 5">{cell}</span></td>')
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
                    or re.fullmatch(r"\s*\[\[video:[A-Za-z0-9._-]+\]\]\s*", nxt)
                    or re.fullmatch(r"\s*<details><summary>[^<]{1,60}</summary>\s*", nxt)
                    or nxt.lstrip().startswith(">") or ("|" in nxt and i + 1 < len(lines) and is_table_sep(lines[i + 1]))):
                break
            buf.append(nxt.strip())
            i += 1
        text = " ".join(buf)
        rendered = inline(text)
        def sem_rotulo(rotulo):
            texto = re.sub(rf"^<strong>{rotulo}:</strong>\s*", "", rendered, count=1)
            return texto[:1].upper() + texto[1:] if texto[:1].islower() else texto
        if text.startswith("**Resultado esperado:**"):
            out.append(f'<aside class="callout callout-success"><p class="callout-label">✓ Resultado esperado — confira antes de avançar</p><p>{sem_rotulo("Resultado esperado")}</p></aside>')
        elif text.startswith("**Se der errado:**") and text.rstrip().endswith(":**"):
            out.append('<details class="callout callout-danger"><summary class="callout-label">Se der errado — abrir a correção</summary><!--danger-list--></details>')
        elif text.startswith("**Se der errado:**"):
            out.append(f'<details class="callout callout-danger"><summary class="callout-label">Se der errado — abrir a correção</summary><p>{sem_rotulo("Se der errado")}</p></details>')
        elif text.startswith("**Ação:**"):
            out.append(f'<aside class="callout callout-action"><p class="callout-label">Faça agora</p><p>{sem_rotulo("Ação")}</p></aside>')
        elif text.startswith("**Objetivo:**"):
            out.append(f'<p class="goal"><strong>Neste passo você vai:</strong> {sem_rotulo("Objetivo")}</p>')
        elif text.startswith("**Arquivos:**"):
            out.append(f'<p class="files-line"><strong>Arquivos desta parte:</strong> {sem_rotulo("Arquivos")}</p>')
        elif text.startswith("**Passos:**"):
            out.append('<p class="steps-label">Passo a passo</p>')
        elif re.match(r"^\*\*(Resultado|Importante|Atenção|Dica):\*\*", text):
            out.append(f'<p class="lead-label">{rendered}</p>')
        else:
            out.append(f"<p>{rendered}</p>")
    result = "\n".join(out)
    # agrupa a lista que vem logo depois de um título "Se der errado"
    result = re.sub(
        r'<details class="callout callout-danger"><summary class="callout-label">Se der errado — abrir a correção</summary><!--danger-list--></details>\s*(<ul>.*?</ul>)',
        r'<details class="callout callout-danger"><summary class="callout-label">Se der errado — abrir a correção</summary>\1</details>',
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
                # Limite alto de propósito: a tabela de erros é longa e o sintoma
                # procurado costuma estar no fim dela. Cortar cedo quebra a busca.
                "text": body[:9000],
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


# Folha de Projeto: marca forte — quadrado de caneta azul, D branco, cursor âmbar
LOGO = """<svg class="logo-mark" viewBox="0 0 45 45" aria-hidden="true"><rect class="logo-bg" x="1" y="1" width="43" height="43" rx="9"/><rect class="logo-mod" x="7" y="7" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="18" y="7" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="7" y="18" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="29" y="18" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="7" y="29" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="18" y="29" width="9.5" height="9.5" rx="2"/><rect class="logo-mod" x="29" y="29" width="9.5" height="9.5" rx="2"/><circle class="logo-ponto" cx="33.8" cy="11.8" r="4.8"/></svg>"""

ICONS = {
    "menu": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "search": '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="6.5"/><path d="m16 16 4.5 4.5"/></svg>',
    "theme": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 14.5A8.5 8.5 0 0 1 9.5 4 8.5 8.5 0 1 0 20 14.5Z"/></svg>',
    "check": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14m-6-6 6 6-6 6"/></svg>',
    "external": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14 5h5v5M19 5l-8 8M19 14v5H5V5h5"/></svg>',
    "top": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 19V5m-6 6 6-6 6 6"/></svg>',
    "home": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m4 11 8-7 8 7v9h-6v-6h-4v6H4Z"/></svg>',
    "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l11-6.5Z"/></svg>',
    "lock": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="5" y="10.5" width="14" height="9.5" rx="2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/></svg>',
}


COLLAPSE_BTN = '<button type="button" class="collapse-btn" data-collapse-sidebar aria-label="Recolher capítulos" aria-expanded="true" title="Recolher capítulos"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 5l-7 7 7 7"/><path d="M19 5v14"/></svg></button>'


def sidebar(prefix: str, current: str | None) -> str:
    items = []
    home_current = ' aria-current="page"' if current is None else ""
    items.append(
        f'<li><a class="nav-link{" is-current" if current is None else ""}" href="{prefix}index.html" title="Início"{home_current}>'
        f'<span class="nav-num nav-home">{ICONS["home"]}</span><span>Início</span><span class="nav-check" data-check-for="inicio" aria-hidden="true">{ICONS["check"]}</span></a></li>'
    )
    for ch in CHAPTERS:
        cur = ' aria-current="page"' if current == ch["slug"] else ""
        items.append(
            f'<li><a class="nav-link{" is-current" if current == ch["slug"] else ""}" href="{prefix}capitulos/{ch["slug"]}.html" title="{html.escape(ch["short"])}" aria-label="Capítulo {ch["number"]}: {html.escape(ch["short"])}" data-tooltip="{html.escape(ch["short"])}"{cur}>'
            f'<span class="nav-num">{ch["number"]}</span><span class="nav-label">{html.escape(ch["short"])}</span>'
            f'<span class="nav-check" data-check-for="{ch["slug"]}" aria-hidden="true">{ICONS["check"]}</span></a></li>'
        )
    return f"""
<aside class="sidebar" id="sidebar" aria-label="Capítulos do guia">
  <div class="sidebar-head"><a class="brand" href="{prefix}index.html">{LOGO}<span><strong>Guia Django</strong><small>IF Goiano · VS Code</small></span></a>{COLLAPSE_BTN if current else ""}</div>
  <div class="progress-card">
    <div class="progress-head"><span>Progresso</span><strong data-progress-label>0 de {len(CHAPTERS)} capítulos</strong></div>
    <div class="progress-track" role="progressbar" aria-label="Progresso nos capítulos" aria-valuemin="0" aria-valuemax="{len(CHAPTERS)}" aria-valuenow="0" data-progress-bar><span></span></div>
    <p>Marque ao terminar cada capítulo. Fica salvo neste navegador.</p>
  </div>
  <nav><ol class="nav-list">{''.join(items)}</ol></nav>
  <details class="prefs"><summary>Personalizar</summary>
    <div class="pref-row"><span>Tema</span><div class="theme-segmented" role="group" aria-label="Tema">
      <button type="button" data-theme-set="light">Claro</button>
      <button type="button" data-theme-set="dark">Escuro</button>
    </div></div>
    <label class="pref-row"><span>Texto maior</span><button type="button" class="switch" role="switch" aria-checked="false" data-pref="fonte-grande" aria-label="Texto maior"></button></label>
    <label class="pref-row"><span>Reduzir movimento</span><button type="button" class="switch" role="switch" aria-checked="false" data-pref="sem-movimento" aria-label="Reduzir movimento"></button></label>
    <p class="login-note">Tema, sidebar, progresso e estas preferências ficam salvos neste navegador.</p>
  </details>
  <div class="sidebar-links">
    <a href="{prefix}certificado.html">Certificado de conclusão</a>
    <a href="{REPO}" target="_blank" rel="noopener noreferrer" aria-label="Repositório no GitHub (abre em nova aba)">Repositório no GitHub {ICONS['external']}</a>
    <a href="{REPO}/tree/main/projeto-final" target="_blank" rel="noopener noreferrer" aria-label="Projeto final no GitHub (abre em nova aba)">Projeto final no GitHub {ICONS['external']}</a>
    <a href="{REPO}/tree/main/etapas" target="_blank" rel="noopener noreferrer" aria-label="Código por etapa no GitHub (abre em nova aba)">Código por etapa no GitHub {ICONS['external']}</a>
    <a href="{CURSO}" target="_blank" rel="noopener noreferrer" aria-label="Curso oficial no IF Goiano (abre em nova aba)">Curso oficial no IF Goiano {ICONS['external']}</a>
  </div>
</aside>
<div class="scrim" data-close-menu hidden></div>"""


def shell(*, title: str, description: str, prefix: str, current: str | None, main: str, body_class: str = "") -> str:
    return f"""<!DOCTYPE html>
<html lang="pt-BR" data-theme="light">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; connect-src 'none'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description, quote=True)}">
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2044%2044%27%3E%3Crect%20width%3D%2744%27%20height%3D%2744%27%20rx%3D%2711%27%20fill%3D%27%232f9e41%27%2F%3E%3Cg%20fill%3D%27%23ffffff%27%3E%3Crect%20x%3D%279%27%20y%3D%279%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%2719%27%20y%3D%279%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%279%27%20y%3D%2719%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%2729%27%20y%3D%2719%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%279%27%20y%3D%2729%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%2719%27%20y%3D%2729%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3Crect%20x%3D%2729%27%20y%3D%2729%27%20width%3D%278%27%20height%3D%278%27%20rx%3D%272%27%2F%3E%3C%2Fg%3E%3Ccircle%20cx%3D%2733%27%20cy%3D%2713%27%20r%3D%274.5%27%20fill%3D%27%23cd191e%27%2F%3E%3C%2Fsvg%3E">
<script>try{{var t=localStorage.getItem('guia-django-tema');if(t)document.documentElement.dataset.theme=t;else if(matchMedia('(prefers-color-scheme: dark)').matches)document.documentElement.dataset.theme='dark';}}catch(e){{}}</script>
<link rel="stylesheet" href="{prefix}assets/style.css">
<script>try{{var _p=JSON.parse(localStorage.getItem("guia-django-prefs")||"{{}}");if(_p["sem-movimento"])document.write('<style id="sem-movimento-vt">@view-transition{{navigation:none}}</style>')}}catch(e){{}}</script>
<script type="speculationrules">{{"prefetch":[{{"source":"document","where":{{"selector_matches":".pager-next,.chapter-row,.nav-link"}},"eagerness":"moderate"}}]}}</script>
</head>
<body class="{body_class}" data-current="{current or 'inicio'}">
<a class="skip-link" href="#conteudo">Pular para o conteúdo</a>
<div class="reading-progress" aria-hidden="true"><span data-reading-progress></span></div>
{sidebar(prefix, current)}
<div class="page">
  <header class="topbar">
    <a class="top-brand" href="{prefix}index.html">{LOGO}<span>Guia Django</span></a>
    <div class="search" role="search">
      <label class="sr-only" for="busca">Buscar no guia</label>
      {ICONS['search']}
      <input id="busca" type="search" placeholder="Buscar" autocomplete="off" aria-expanded="false" aria-controls="resultados-busca">
      <kbd>/</kbd>
      <div class="search-results" id="resultados-busca" role="listbox" aria-label="Resultados da busca" hidden></div>
    </div>
    <button type="button" class="login-btn" data-open-login aria-label="Meu progresso e identificação local">Meu progresso</button>
    <button type="button" class="icon-btn" data-theme-toggle aria-label="Alternar tema claro e escuro">{ICONS['theme']}<span data-tema-rotulo>Tema: claro</span></button>
  </header>
  <main id="conteudo" class="main">
{main}
  </main>
  <footer class="footer">
    <p><strong>Guia de estudo independente.</strong> Não é material oficial do IF Goiano nem da Câmara Municipal de Goiânia e não substitui o curso.</p>
    <p><a href="{CURSO}" target="_blank" rel="noopener noreferrer">Curso oficial no IF Goiano</a> · <a href="{REPO}" target="_blank" rel="noopener noreferrer">Repositório de referência</a> · Material original sob licença MIT.</p>
  </footer>
</div>
<button type="button" class="to-top" data-to-top aria-label="Voltar ao topo">{ICONS['top']}</button>
<dialog class="login-dialog" data-login-dialog aria-labelledby="login-titulo">
  <form method="dialog" class="login-form" data-login-form>
    <h2 id="login-titulo">Identificação local</h2>
    <p class="login-note"><strong>Não é login do IFG</strong> e não há verificação: é só para deixar seu progresso salvo neste navegador. Em computador compartilhado, saia e apague seus dados ao terminar.</p>
    <label>Nome<input name="nome" autocomplete="name" placeholder="Seu nome" required></label>
    <label>E-mail do IFG<input name="email" type="email" autocomplete="email" placeholder="seu.nome@ifgoiano.edu.br" required></label>
    <p class="cert-aviso"><strong>Este certificado é do guia. Não substitui o certificado oficial do IFG.</strong></p><div class="login-actions">
      <p class="login-error" data-login-error role="alert" hidden></p>
      <button type="submit" class="btn btn-primary login-submit">Salvar meu progresso</button>
      <button type="button" class="btn" data-close-login>Cancelar</button>
    </div>
    <details class="login-how"><summary>Como funciona a identificação</summary><p class="login-note">Login oficial do IFG (Google institucional/SUAP) exige registro OAuth da instituição e um servidor para validar — o caminho está documentado no README. Aqui, nada sai do seu navegador e nenhuma senha é pedida ou guardada.</p></details>
    <div class="login-extra" data-login-extra hidden>
      <button type="button" class="btn" data-export-progress>Exportar progresso</button>
      <label class="btn import-btn">Importar progresso<input type="file" accept="application/json" data-import-progress hidden></label>
      <a class="btn" href="{prefix}certificado.html">Certificado</a>
      <button type="button" class="btn" data-logout>Sair</button>
      <button type="button" class="btn" data-wipe>Apagar meus dados</button>
    </div>
  </form>
</dialog>
<script src="{prefix}assets/search-index.js"></script>
<script src="{prefix}assets/app.js"></script>
</body>
</html>
"""


MINIGAMES = {
 "comecando": ("A tela do curso não bate com a sua. Primeiro passo?", [("Conferir a versão que o guia manda usar", 1), ("Reinstalar tudo", 0), ("Pular o passo", 0)], "Versão diferente muda a tela. Confira antes de mexer.", "Versão diferente muda a tela. Confira antes de mexer.", "Abrir curso e guia lado a lado, achar um “se der errado” e dizer público e pré-requisitos sem olhar."),
 "ambiente": ("O terminal não mostra (.venv). Você roda o comando?", [("Rodo assim mesmo", 0), ("Não. Ativo a .venv primeiro", 1), ("Fecho o VS Code", 0)], "Sem (.venv), o comando vai pro lugar errado.", "Sem (.venv), o comando vai pro lugar errado.", "Reabrir o VS Code, abrir terminal novo e provar o ambiente ativo sem olhar o passo a passo."),
 "modulos-1-a-3": ("Você abriu / e deu página não encontrada. Onde olha primeiro?", [("No template", 0), ("No banco", 0), ("Na rota em urls.py", 1)], "Rota chama a view. Sem rota, nada responde.", "Rota chama a view. Sem rota, nada responde.", "Criar uma rota nova, explicar o caminho em voz alta e trocar a resposta sozinho."),
 "modulo-4-partes-1-a-3": ("O cabeçalho aparece igual em toda página. Ele mora onde?", [("Copiado em cada página", 0), ("No base.html, uma vez só", 1), ("No Admin", 0)], "O que é comum mora no base. Muda uma vez, muda tudo.", "O que é comum mora no base. Muda uma vez, muda tudo.", "Alterar o cabeçalho uma vez e provar a mudança em duas páginas."),
 "modulo-4-partes-4-a-7": ("A tela de login abre, mas entrar não funciona. Isso é defeito?", [("Não. Login entra no próximo capítulo", 1), ("Sim, quebrou", 0), ("Falta o banco", 0)], "Aqui a tela fica pronta e protegida. Entrar vem depois.", "Aqui a tela fica pronta e protegida. Entrar vem depois.", "Abrir o formulário, alterar um campo seguro, conferir e desfazer o teste."),
 "modulo-4-partes-8-a-11": ("O formulário foi enviado com erro. O que a página deve fazer?", [("Salvar assim mesmo", 0), ("Voltar com o erro e manter o que foi digitado", 1), ("Apagar tudo", 0)], "Erro se mostra sem apagar o trabalho da pessoa.", "Erro se mostra sem apagar o trabalho da pessoa.", "Cadastrar, errar de propósito, corrigir e provar mensagem + redirecionamento."),
 "avaliacao-e-suap": ("O instalador pediu senha de administrador e você não tem. E agora?", [("Baixar um zip de outro site", 0), ("Usar a senha de um colega", 0), ("Parar, seguir em SQLite e chamar o TI", 1)], "Permissão não se contorna. SQLite segue, PostgreSQL espera o TI.", "Permissão não se contorna. SQLite segue, PostgreSQL espera o TI.", "Juntar 3 evidências do que construiu e dizer o próximo estudo, com motivo."),
 "adaptacoes-e-erros": ("Deu NoReverseMatch. O que você copia pra buscar ajuda?", [("A página inteira do erro", 0), ("Só o nome: NoReverseMatch", 1), ("Seu código todo", 0)], "O nome do erro acha o cartão certo, sem ruído.", "O nome do erro acha o cartão certo, sem ruído.", "Provocar um erro, registrar sintoma e causa, desfazer e provar que voltou."),
}
def minigame_html(ch):
    q, opts, wrong, right, faca = MINIGAMES[ch["slug"]]
    buttons = "".join(f'<button type="button" data-minigame-option data-correct="{c}">{html.escape(o)}</button>' for o,c in opts)
    return f'''<section class="minigame" data-minigame="{ch["slug"]}"><h2>Grava jogando <span class="xp-pop" data-xp-pop hidden>+5 XP</span></h2><p>{html.escape(q)}</p><div class="minigame-opcoes">{buttons}</div><p class="minigame-feedback" data-minigame-feedback hidden></p><p data-feedback-errado hidden>{html.escape(wrong)}</p><p data-feedback-certo hidden>{html.escape(right)}</p><details><summary>Ver resposta</summary><p><strong>Cola:</strong> {html.escape(ch["key"])}</p></details></section>'''
def faca_sozinho(ch):
    return MINIGAMES[ch["slug"]][4]


VIDEOS = {
    "comecando": [("cap1-antes-de-comecar.mp4", "Vídeo: antes de começar")],
    "ambiente": [("cap2a-instalar-programas.mp4", "Vídeo parte 1: instalar os programas"),
                 ("cap2b-mochila-conferir.mp4", "Vídeo parte 2: mochila (.venv) e conferência"),
                 ("git-complementar.mp4", "Vídeo complementar: Git sem enviar a .venv")],
    "modulos-1-a-3": [("cap3-primeira-pagina.mp4", "Vídeo: primeira página")],
    "modulo-4-partes-1-a-3": [("cap4a-templates.mp4", "Vídeo: templates (parte 4.1)"),
                              ("cap4b-admin.mp4", "Vídeo: admin (parte 4.2)")],
    "modulo-4-partes-4-a-7": [("cap5-modelos-login.mp4", "Vídeo: modelos, cadastro e login")],
    "modulo-4-partes-8-a-11": [("cap6-formularios-listas.mp4", "Vídeo: formulários e listas")],
    "avaliacao-e-suap": [("cap7-avaliacao-suap.mp4", "Vídeo: avaliação e SUAP")],
    "adaptacoes-e-erros": [("cap8-erros-rapidos.mp4", "Vídeo: erros rápidos")],
}


# Vídeos já posicionados por marcador [[video:...]] no capítulo atual.
VIDEOS_POSICIONADOS: set[str] = set()


def video_figure(arquivo: str) -> str:
    """Figure do vídeo marcado na fonte, na seção onde o leitor faz junto.

    Falha alto: marcador pra arquivo fora do capítulo atual, duplicado
    ou sem o mp4 em site/fonte/videos/ quebra a geração em vez de
    sumir com o vídeo em silêncio.
    """
    titulos = dict(VIDEOS.get(CURRENT_CHAPTER, []))
    if arquivo not in titulos:
        raise SystemExit(f"Marcador [[video:{arquivo}]] fora do capítulo {CURRENT_CHAPTER!r}: "
                         "confira o nome e o dict VIDEOS.")
    if arquivo in VIDEOS_POSICIONADOS:
        raise SystemExit(f"Vídeo {arquivo} marcado duas vezes no capítulo {CURRENT_CHAPTER!r}.")
    if not (FONTE / "videos" / arquivo).exists():
        raise SystemExit(f"Vídeo {arquivo} marcado na fonte, mas site/fonte/videos/{arquivo} não existe.")
    VIDEOS_POSICIONADOS.add(arquivo)
    return (f'<figure class="video-capitulo"><figcaption>{html.escape(titulos[arquivo])}</figcaption>'
            f'<p class="video-nota">Assista no computador, ao lado do VS Code, pausando pra fazer junto.</p>'
            f'<video controls preload="metadata" playsinline src="../videos/{arquivo}"></video></figure>')


def video_html(ch: dict) -> str:
    # Topo do capítulo: só vídeo sem marcador na fonte (capítulo de um
    # vídeo só, como introdução). Capítulo com vários vídeos exige
    # marcador pra cada um — empilhar no topo é o defeito que o Luis
    # mandou tirar; sem marcador, a geração falha em vez de empilhar.
    videos = VIDEOS.get(ch["slug"], [])
    sem_marcador = [a for a, _t in videos if a not in VIDEOS_POSICIONADOS]
    if len(videos) > 1 and sem_marcador:
        raise SystemExit(f"Capítulo {ch['slug']!r} tem {len(videos)} vídeos e estes estão sem "
                         f"marcador [[video:...]] na fonte: {', '.join(sem_marcador)}")
    return "".join(video_figure(a) for a in sem_marcador
                   if (FONTE / "videos" / a).exists())


def chapter_page(ch: dict, text: str, index: int) -> str:
    global CURRENT_CHAPTER
    CURRENT_CHAPTER = ch["slug"]
    VIDEOS_POSICIONADOS.clear()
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
    antes = (f"capítulo {prev_ch['number']} — {html.escape(prev_ch['title'])}" if prev_ch
             else "nada: é o começo")
    etapa = {"comecando": "etapas", "ambiente": "etapas", "modulos-1-a-3": "etapas/modulo-03",
             "modulo-4-partes-1-a-3": "etapas/modulo-04-03", "modulo-4-partes-4-a-7": "etapas/modulo-04-07",
             "modulo-4-partes-8-a-11": "etapas/modulo-04-11", "avaliacao-e-suap": "projeto-final",
             "adaptacoes-e-erros": "etapas"}[ch["slug"]]
    objetivo_curto = {"comecando": "Entender o caminho antes de instalar qualquer coisa.",
             "ambiente": "Deixar Windows, VS Code e Django prontos.",
             "modulos-1-a-3": "Colocar a primeira página no ar.",
             "modulo-4-partes-1-a-3": "Guardar dados de verdade no banco.",
             "modulo-4-partes-4-a-7": "Cadastrar, entrar e proteger páginas.",
             "modulo-4-partes-8-a-11": "Deixar o sistema utilizável de ponta a ponta.",
             "avaliacao-e-suap": "Fechar a avaliação e enxergar o trabalho real.",
             "adaptacoes-e-erros": "Achar a correção pelo sintoma exato."}[ch["slug"]]
    idx = CHAPTERS.index(ch)
    revisao_anterior = (f'<details class="revisao-anterior"><summary>Revisão rápida</summary><p>Sem olhar, qual era a cola do capítulo anterior?</p><p tabindex="-1">{html.escape(CHAPTERS[idx-1]["key"])}</p></details>' if idx else "")
    extras = f"""<details class="detalhes-capitulo"><summary>Objetivo, aviso e detalhes</summary>
    <p class="objetivo"><strong>Objetivo:</strong> {objetivo_curto} <span class="objetivo-meta">{html.escape(ch['time'])}</span></p>
    {('<p class="antes-instalar"><strong>Antes de instalar:</strong> pediu senha de administrador ou bloqueou? Para, não contorna, e chama o TI/GSOF com esta tela aberta.</p>' if ch['slug']=='ambiente' else '')}
    {'' if ch['slug']=='adaptacoes-e-erros' else revisao_anterior}
    {'' if ch['slug']=='adaptacoes-e-erros' else f'<p class="cola-falada"><strong>Cola falada:</strong> {html.escape(ch["key"])}</p>'}
    <dl class="carimbo"><div><dt>Antes dele</dt><dd>{antes}</dd></div><div><dt>Objetivo completo</dt><dd>{html.escape(ch['summary'])}</dd></div><div><dt>Ao final você terá</dt><dd>{html.escape(ch['key'])}</dd></div><div><dt>Código da etapa</dt><dd><a href="{REPO}/tree/main/{etapa}" target="_blank" rel="noopener noreferrer">{etapa} no GitHub</a></dd></div></dl></details>"""
    bloco_codigo = re.search(r'<figure class="codeblock">.*?</figure>', body, flags=re.S)
    if bloco_codigo:
        body = body[:bloco_codigo.end()] + extras + body[bloco_codigo.end():]
    else:
        body = body + extras
    main = f"""
<article class="chapter">
  <nav class="breadcrumb"><a href="../index.html">‹ Capítulos</a></nav>
  <header class="chapter-head">
    <h1>{html.escape(ch['title'])}</h1>
    {('<label class="buscar-erro"><span>Buscar erro</span><input type="search" data-buscar-erro placeholder="Buscar erro"></label>' if ch['slug']=='adaptacoes-e-erros' else '')}
  </header>
  {video_html(ch)}
  <div class="chapter-layout">
    <div class="prose">
{body}
      {minigame_html(ch)}<aside class="advance-check">
        <p class="cola-falada"><strong>Cola falada, de novo:</strong> {html.escape(ch['key'])}</p>
        <p><strong>Exercício mínimo:</strong> feche o guia e refaça o último passo sozinho, explicando em voz alta o que cada parte faz. Travou? Volte um passo — é assim que fixa pra trabalhar na Câmara sem depender de ninguém.</p>
        <h2>Confira antes de concluir</h2>
        <ul>
          <li>rodei o passo e vi o <strong>resultado esperado</strong> na tela;</li>
          <li>sei explicar com minhas palavras o que esse passo faz;</li>
          <li>mudei alguma coisa sozinho (um texto, um nome, um valor) e continuou funcionando.</li>
        </ul>
        <p>Não deu algum dos três? Volte um passo, sem pressa. É assim que fixa.</p>
        <h3>Faça comigo</h3><p>Refaça o passo principal deste capítulo seguindo o guia, conferindo o resultado esperado.</p>
        <h3>Faça sozinho</h3><p>{html.escape(faca_sozinho(ch))}</p><label class="faca-check"><input type="checkbox" data-faca-sozinho> Fiz sozinho, sem copiar, e conferi que funciona</label>
        <h3>Lembre amanhã</h3>
        <ol><li>Qual é a cola falada deste capítulo, sem olhar?</li><li>O que você construiu aqui e pra que serve no trabalho?</li><li>Se der o erro mais comum daqui, qual é a correção?</li></ol>
      </aside>
      <section class="done-card" aria-label="Concluir capítulo">
        <div><h2>Terminou este capítulo?</h2><p>Marque pra registrar seu progresso (<span data-progress-label>0 de 8 capítulos</span>). O próximo capítulo está logo abaixo, quando quiser. Você pode desmarcar quando quiser revisar.</p></div>
        <button type="button" class="done-btn" data-done-toggle="{ch['slug']}" aria-pressed="false">{ICONS['check']}<span>Marcar como concluído</span></button>
      </section>
      <nav class="pager" aria-label="Capítulo anterior e próximo">{prev_link}{next_link}</nav>
    </div>
    <aside class="toc" aria-label="Neste capítulo">
      <p>Neste capítulo</p>
      <ol>{toc_items}</ol>
    </aside>
  </div>
</article>"""
    return shell(title=f"{ch['title']} · Guia Django", description=ch["summary"],
                 prefix="../", current=ch["slug"], main=main, body_class="chapter-page")


def home_page(intro_text: str) -> str:
    global CURRENT_CHAPTER
    CURRENT_CHAPTER = ""
    rows = []
    for i, ch in enumerate(CHAPTERS):
        estado = "is-current" if i == 0 else "is-next"
        rows.append(f"""
<li><a class="chapter-row" href="capitulos/{ch['slug']}.html">
  <span class="row-node {estado}" data-node-for="{ch['slug']}" aria-hidden="true"><span class="node-icon node-play">{ICONS['play']}</span><span class="node-icon node-check">{ICONS['check']}</span><span class="node-icon node-lock">{ICONS['lock']}</span></span>
  <span class="row-text"><strong>{html.escape(ch['title'])}</strong>
  <span class="row-meta">{html.escape(ch['scope'])}</span></span>
  <span class="row-check" data-check-for="{ch['slug']}" aria-hidden="true">{ICONS['check']}</span>
  <span class="row-arrow" aria-hidden="true">{ICONS['arrow']}</span>
</a></li>""")
    main = f"""
<section class="hero hero-clean">
  <div class="hero-logo">{LOGO}</div>
  <h1>Guia Django</h1>
  <p class="hero-lead">Aprenda fazendo, <strong>um passo por vez</strong>.</p><p class="hero-linha">Noções de Python e HTML · Windows · VS Code</p>
  <div class="hero-actions">
    <a class="btn btn-primary btn-comecar" data-comecar href="capitulos/comecando.html">Começar: Antes de começar</a>
    <a class="hero-erros" href="capitulos/adaptacoes-e-erros.html#10-apêndice-de-erros-rápidos">Travou num erro? Ir direto à correção</a>
  </div>
  <p class="home-concluido" data-home-concluido hidden>✓ Você concluiu os 8 capítulos. Seu certificado do guia está liberado.</p>
</section>
<section class="path-section" aria-labelledby="caminho">
  <div class="path-banner" data-path-banner hidden><span class="path-banner-logo" aria-hidden="true">{LOGO}</span><span class="path-banner-texto"><h2 id="caminho" class="index-title">Continue de onde parou</h2><span class="path-banner-apoio">8 capítulos, um passo por vez</span></span></div>
  <p class="trilha-nota">Capítulos abrem um por vez, ao concluir o anterior. Erros rápidos fica sempre aberto.</p><ol class="chapter-list">{''.join(rows)}</ol>
  <details class="antes-comecar"><summary>Antes de começar: pra quem é, pré-requisitos e tempo</summary>    <dl class="hero-orientacao">
      <div><dt>Pra quem é</dt><dd>concursado novo da Câmara de Goiânia que vai trabalhar com sistemas web</dd></div>
      <div><dt>Pré-requisito</dt><dd>noções de Python e HTML, computador com Windows</dd></div>
      <div><dt>Tempo</dt><dd>8 capítulos curtos, no seu ritmo</dd></div>
      <div><dt>Você constrói</dt><dd>um sistema acadêmico completo em Django, do zero ao cadastro com login</dd></div>
    </dl>
</details>
  <p class="home-note">Guia independente, sem vínculo oficial com o IF Goiano. Curso oficial na <a href="{CURSO}" target="_blank" rel="noopener noreferrer">plataforma do IF Goiano</a>.</p>
</section>"""
    return shell(title="Guia Django · IF Goiano no VS Code",
                 description="Guia de estudo para acompanhar o curso de Django do IF Goiano no Windows 11 com VS Code e Django 5.2 LTS: passo a passo, resultado esperado e erros rápidos.",
                 prefix="", current=None, main=main, body_class="home-page")


def certificate_page() -> str:
    main = """
<section class="cert-page">
  <h1 data-cert-title>Certificado ainda bloqueado — 0 de 8</h1>
  <p class="cert-previa-selo">PRÉVIA</p><p class="cert-status" data-cert-status>Conclua os 8 capítulos para liberar seu certificado.</p>
  <label class="cert-nome" data-cert-nome-wrap hidden>Nome no certificado<input type="text" data-cert-nome autocomplete="name" placeholder="Seu nome completo"><small>Digite seu nome e confira na prévia abaixo. Os botões liberam depois disso.</small></label>
  <div class="cert-wrap"><canvas id="certificado" width="2480" height="1754" aria-label="Certificado de conclusão do Guia Django"></canvas></div>
  <p class="cert-previa-nota">Prévia — o arquivo sai em tamanho real</p>
  <p class="cert-aviso"><strong>Este certificado é do guia. Não substitui o certificado oficial do IFG.</strong></p><p data-cert-comecar><a class="btn btn-primary btn-comecar btn-comecar-total" data-comecar href="capitulos/comecando.html">Começar: Antes de começar</a></p>
  <div class="login-actions">
    <button type="button" class="btn btn-primary" data-cert-download disabled>Baixar certificado (PNG)</button>
    <button type="button" class="btn" data-cert-pdf disabled>Baixar em PDF (A4)</button>
    <button type="button" class="btn" data-cert-share disabled>Compartilhar</button>
  </div>
  <p class="login-note">Complete os 8 capítulos para gerar seu certificado do guia.</p>
</section>"""
    return shell(title="Certificado · Guia Django", description="Certificado de conclusão do Guia Django.",
                 prefix="", current="certificado", main=main, body_class="cert-body")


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
    fonte_videos = FONTE / "videos"
    if fonte_videos.exists():
        out_videos = SAIDA / "videos"
        out_videos.mkdir(exist_ok=True)
        for video in fonte_videos.iterdir():
            if video.is_file():
                shutil.copyfile(video, out_videos / video.name)

    (SAIDA / "index.html").write_text(home_page(intro), encoding="utf-8")
    (SAIDA / "certificado.html").write_text(certificate_page(), encoding="utf-8")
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

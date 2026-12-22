#!/usr/bin/env python3
"""Valida o mini site gerado em docs/: links/âncoras internos, IDs
duplicados, índice de busca, dados de minigames e manifesto de vídeos.

Uso, na raiz do repositório (depois de gerar): python3 site/validar_site.py
Sai com código 1 se algo estiver quebrado.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
FONTE = ROOT / "fonte"
DOCS = ROOT.parent / "docs"

problems: list[str] = []
pages = sorted(DOCS.rglob("*.html"))
ids_by_page: dict[Path, set[str]] = {}
hrefs: list[tuple[Path, str]] = []

for page in pages:
    text = page.read_text(encoding="utf-8")
    ids = re.findall(r'\bid="([^"]+)"', text)
    dup = sorted({i for i in ids if ids.count(i) > 1})
    if dup:
        problems.append(f"{page.relative_to(DOCS)}: IDs duplicados {dup}")
    ids_by_page[page.resolve()] = set(ids)
    for href in re.findall(r'\bhref="([^"]+)"', text):
        hrefs.append((page, href))
    for src in re.findall(r'\bsrc="([^"]+)"', text):
        hrefs.append((page, src))

checked = 0
for page, url in hrefs:
    if re.match(r"^(https?:|mailto:|data:|javascript:)", url):
        continue
    target, _, anchor = url.partition("#")
    target = target.split("?")[0]
    dest = (page.parent / target).resolve() if target else page.resolve()
    checked += 1
    if target and not dest.is_file():
        problems.append(f"{page.relative_to(DOCS)}: link quebrado {url}")
        continue
    if anchor and dest.suffix == ".html" and anchor not in ids_by_page.get(dest, set()):
        problems.append(f"{page.relative_to(DOCS)}: âncora quebrada {url}")

# Índice de busca: toda URL interna precisa existir (arquivo + âncora).
index_js = (DOCS / "assets" / "search-index.js").read_text(encoding="utf-8")
entries = json.loads(index_js.removeprefix("window.GUIA_SEARCH_INDEX = ").rstrip().rstrip(";"))
for entry in entries:
    target, _, anchor = entry["url"].partition("#")
    dest = (DOCS / target).resolve()
    checked += 1
    if not dest.is_file():
        problems.append(f"busca: arquivo inexistente {entry['url']}")
    elif anchor and anchor not in ids_by_page.get(dest, set()):
        problems.append(f"busca: âncora inexistente {entry['url']}")

# Minigames: JSON válido, tipos conhecidos, quiz com exatamente 1 correta.
for data_file in sorted((FONTE / "minigames").glob("*.json")):
    data = json.loads(data_file.read_text(encoding="utf-8"))
    for game in data.get("jogos", []):
        tipo = game.get("tipo")
        if tipo not in {"flashcards", "ordenar", "caca-erro", "quiz"}:
            problems.append(f"{data_file.name}: tipo desconhecido {tipo}")
        if tipo == "quiz":
            correct = sum(1 for o in game.get("opcoes", []) if o.get("correta"))
            if correct != 1:
                problems.append(f"{data_file.name}/{game.get('id')}: quiz com {correct} corretas")
        if tipo == "caca-erro":
            idx = game.get("linha_errada", -1)
            if not (0 <= idx < len(game.get("linhas", []))):
                problems.append(f"{data_file.name}/{game.get('id')}: linha_errada fora do intervalo")
        if tipo == "ordenar" and len(game.get("passos", [])) < 3:
            problems.append(f"{data_file.name}/{game.get('id')}: ordenar com menos de 3 passos")

# Vídeos: manifesto x marcadores nos capítulos (1 marcador por vídeo).
manifest = json.loads((FONTE / "videos.json").read_text(encoding="utf-8"))["videos"]
markers: list[str] = []
for chapter in sorted(FONTE.glob("0*.md")):
    markers += re.findall(r"\[\[video:([\w.-]+)\]\]", chapter.read_text(encoding="utf-8"))
manifest_files = [v["arquivo"] for v in manifest]
if sorted(markers) != sorted(manifest_files):
    problems.append(f"vídeos: marcadores {sorted(markers)} != manifesto {sorted(manifest_files)}")
present = [v["arquivo"] for v in manifest if (DOCS / "videos" / v["arquivo"]).is_file()]

print(f"Páginas: {len(pages)} · referências internas conferidas: {checked} · "
      f"trechos de busca: {len(entries)} · vídeos no manifesto: {len(manifest)} "
      f"({len(present)} com arquivo em docs/videos/, {len(manifest) - len(present)} em preparação)")
if problems:
    print(f"\n{len(problems)} problema(s):")
    for problem in problems:
        print(" -", problem)
    sys.exit(1)
print("Validação OK: 0 links/âncoras quebrados, 0 IDs duplicados.")

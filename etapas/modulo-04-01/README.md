# Módulo 4.1 — Herança, partials, contexto e URLs nomeadas

## Objetivo

A ideia aqui é parar de repetir o mesmo HTML em toda página. Você cria um
`base.html` com blocos, separa o cabeçalho e o rodapé em partials, liga o
menu pelos nomes das rotas e manda dados da view para o template. Esses
dados são o contexto.

## Arquivos envolvidos

- `templates/base.html` — esqueleto comum com `{% block %}`
- `templates/partials/_header.html` e `_footer.html` — pedaços reutilizáveis
- `templates/edu/home.html` — página filha que estende a base
- `edu/views.py` — contexto com dados dinâmicos
- `edu/urls.py` — rotas nomeadas `home` e `cadastro`

## Passo a passo resumido

1. No menu, troque `href="#"`/`href="index.html"` por `{% url 'home' %}` e `{% url 'cadastro' %}` (aspas retas, sempre).
2. Crie a rota `cadastro/` (com barra no fim), a view e um template simples para ela.
3. Crie `templates/base.html` com tudo que é comum: `{% load static %}`, CSS, cabeçalho, rodapé e `{% block conteudo %}`.
4. Deixe `home.html` e `cadastro.html` como páginas filhas: `{% extends 'base.html' %}` + o bloco com o conteúdo de cada uma.
5. Separe o cabeçalho e o rodapé em `templates/partials/_header.html` e `_footer.html`, incluídos com `{% include %}`.
6. Na view, monte um dicionário de contexto e exiba os valores no template com `{{ variavel }}`.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

Home e cadastro abrem com o mesmo visual, o menu funciona pelos nomes das
rotas e um dado vindo da view aparece na página. Se você mudar o cabeçalho
num lugar só, o site inteiro muda junto.

## Erro comum: TemplateSyntaxError ou NoReverseMatch

Se der `TemplateSyntaxError`, geralmente são aspas curvas coladas do
material (`{% url ‘home’ %}`). Troque por aspas retas. Já o
`NoReverseMatch` quer dizer que o nome dentro de `{% url %}` não existe em
nenhum `urls.py`. Confira o `name=` da rota.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/templates/base.html`](codigo/templates/base.html)
- [`codigo/templates/partials/_header.html`](codigo/templates/partials/_header.html)
- [`codigo/templates/partials/_footer.html`](codigo/templates/partials/_footer.html)
- [`codigo/templates/edu/home.html`](codigo/templates/edu/home.html)
- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/urls.py`](codigo/edu/urls.py)

## Relação com o projeto final

O `base.html` com os partials é a base de todas as páginas do projeto
final. E ligar as páginas pelo nome da rota (`home`, `cadastro`, depois
`login`, `dashboard`...) vira o jeito padrão de trabalhar.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

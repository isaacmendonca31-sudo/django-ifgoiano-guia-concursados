# Módulo 3 — Templates e arquivos estáticos

## Objetivo

Aqui você troca o texto puro da view por uma página HTML de verdade, o
template. Você também liga o CSS e o JS próprios com a tag `{% static %}`.
Por enquanto, nada de `collectstatic`.

## Arquivos envolvidos

- `edu/views.py` — `home` passa a usar `render()`
- `edu/templates/edu/home.html` — página inicial (HTML próprio, simples)
- `edu/static/css/estilo.css` — folha de estilo própria
- `edu/static/js/main.js` — script próprio, mínimo

## Passo a passo resumido

1. Crie a pasta `edu/templates/edu/` e dentro dela o `home.html`, com `lang="pt-BR"` e título de verdade.
2. Na view `home`, troque o `HttpResponse` por `render(request, 'edu/home.html')`.
3. Não precisa mexer no `DIRS` do settings. Com o `APP_DIRS` ligado, o Django já encontra os templates dentro de cada app.
4. Coloque CSS/JS em `edu/static/css/` e `edu/static/js/`.
5. No template, carregue com `{% load static %}` no topo e referencie com `{% static 'css/estilo.css' %}`.
6. Não rode `collectstatic` agora. Ele é para produção. No `runserver`, os arquivos estáticos dos apps já são servidos sozinhos.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

A home abre com visual, com o CSS aplicado, e com o título certo na aba do
navegador. Na prática, o HTML fica no template e a view só escolhe qual
página mostrar.

## Erro comum: CSS não carrega (página "pelada")

Se a página abrir sem estilo, geralmente é um destes três motivos: faltou
`{% load static %}` no topo do template, o caminho dentro de `{% static %}`
não bate com a pasta real, ou o arquivo foi parar numa pasta
`static/static/` duplicada. Confira o caminho no Explorer e recarregue a
página com `Ctrl+F5`.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/templates/edu/home.html`](codigo/edu/templates/edu/home.html)
- [`codigo/edu/static/css/estilo.css`](codigo/edu/static/css/estilo.css)
- [`codigo/edu/static/js/main.js`](codigo/edu/static/js/main.js)

## Relação com o projeto final

No projeto final, os templates ficam em `templates/`, na raiz (com
`base.html` e partials, nas partes 4.1 e 4.6), e os estáticos ficam em
`static/`. Mesmo assim, a tag `{% static %}` continua a mesma.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

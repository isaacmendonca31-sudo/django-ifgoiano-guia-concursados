# Módulo 4.9 — Busca, mensagens e paginação

## Objetivo

Aqui você melhora o uso no dia a dia. Você cria a busca de cursos por GET,
com o termo na URL, para dar para compartilhar o link. Também liga as
mensagens de confirmação para a pessoa (o framework de messages) e quebra
a listagem em páginas.

## Arquivos envolvidos

- `edu/views.py` — `buscar`, paginação na `home`, mensagens nas ações
- `edu/urls.py` — rota `buscar`
- `templates/partials/_header.html` — campo de busca
- `templates/partials/_mensagens.html` — exibição das mensagens
- `templates/edu/home.html` — lista com navegação de páginas

## Passo a passo resumido

1. Adicione o campo de busca no cabeçalho como form GET para a rota `buscar`, com o campo `name="q"`.
2. Na view `buscar`, leia `request.GET.get('q', '')` e filtre cursos ativos com `nome__icontains`.
3. Nas ações (matricular/desmatricular/login), mostre um aviso com `messages.success(request, '...')`, em vez de não mostrar nada.
4. Exiba as mensagens num partial incluído no `base.html`, para aparecerem em qualquer página.
5. Pagine a home com `Paginator(cursos, 6)` e leia a página de `request.GET.get('pagina')`.
6. No template, monte os links Anterior/Próxima preservando os parâmetros da URL.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

Ao buscar "python", a lista mostra só os cursos que combinam, e o termo
fica na URL. Ao se matricular, aparece um aviso verde de confirmação. E a
home quebra a lista em páginas, com links para navegar entre elas.

## Erro comum: Mensagem não aparece (ou aparece duas vezes)

Se a mensagem não aparece, geralmente o partial não foi incluído no
`base.html`, ou o `messages` não está nos context processors. Lembre também
que a mensagem é de uso único: depois de aparecer uma vez, ela some. Se
parece que ela "não apareceu", talvez ela já tenha sido mostrada numa
recarga anterior.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/urls.py`](codigo/edu/urls.py)
- [`codigo/templates/partials/_header.html`](codigo/templates/partials/_header.html)
- [`codigo/templates/partials/_mensagens.html`](codigo/templates/partials/_mensagens.html)
- [`codigo/templates/edu/home.html`](codigo/templates/edu/home.html)

## Relação com o projeto final

Aqui fica pronto o comportamento das rotas `home` e `buscar` do projeto
final. As mensagens acompanham `matricular`, `desmatricular`, `login` e
`cadastro`.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

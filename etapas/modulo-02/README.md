# Módulo 2 — Apps, rotas e views

## Objetivo

Aqui você cria o primeiro app, o `edu` (que cuida das matrículas), registra
esse app no projeto e escreve a primeira view. No fim, a rota da raiz do
site chama a view, e a view devolve a resposta.

## Arquivos envolvidos

- `edu/views.py` — a view `home`
- `edu/urls.py` — rotas do app (arquivo criado por você)
- `academico/urls.py` — conecta as rotas do `edu` na raiz
- `academico/settings.py` — registra `edu` em `INSTALLED_APPS`

## Passo a passo resumido

1. Crie o app na pasta do `manage.py`: `python manage.py startapp edu`.
2. Registre `'edu'` em `INSTALLED_APPS`, no `academico/settings.py`.
3. Escreva a view `home` em `edu/views.py`, retornando um `HttpResponse` simples.
4. Crie `edu/urls.py` com a rota vazia `''` apontando para `views.home`, com `name='home'`.
5. Em `academico/urls.py`, conecte com `path('', include('edu.urls'))`.
6. Com o `runserver` ligado, atualize <http://127.0.0.1:8000/>.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

A raiz do site mostra o texto da view, sem erro 404. Vale guardar a
diferença: o projeto guarda as configurações; o app faz uma parte do
trabalho. Aqui, o `edu` cuida das matrículas.

## Erro comum: 404 na raiz ou "manage.py não é reconhecido"

Se der 404 na raiz, geralmente a rota foi registrada como `edu/` em vez de
`''` (vazia). Como a home fica na raiz, o `include` entra com o caminho
vazio. E se o PowerShell disser que `manage.py` não é reconhecido,
provavelmente faltou o `python` na frente do comando. Confira também se
você está na pasta do projeto.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/urls.py`](codigo/edu/urls.py)
- [`codigo/academico/urls.py`](codigo/academico/urls.py)
- [`codigo/academico/settings.py`](codigo/academico/settings.py)

## Relação com o projeto final

É aqui que nascem o app `edu` e a rota com nome `home`. No projeto final,
essa rota lista os cursos. Todas as outras rotas finais (`buscar`,
`curso_detalhe`, `cadastro`...) usam o mesmo jeito: rota com nome e
`include`.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

# Módulo 1 — Introdução e primeira aplicação

## Objetivo

Aqui você entende o que é o Django e como ele organiza o código no padrão
MVT (Model–View–Template). Você também cria o projeto `academico`, ajusta o
idioma e o fuso para o Brasil e liga o servidor de desenvolvimento pela
primeira vez.

## Arquivos envolvidos

- `academico/settings.py` — configurações do projeto (idioma, fuso, apps)
- `academico/urls.py` — rotas principais (por enquanto, só o admin)
- `manage.py` — o arquivo que roda os comandos do Django (ele já vem
  pronto, não precisa editar)

## Passo a passo resumido

1. Com o `.venv` ativo, crie o projeto: `django-admin startproject academico` e entre na pasta com `cd academico` (é onde fica o `manage.py`).
2. Em `academico/settings.py`, ajuste `LANGUAGE_CODE = 'pt-br'` e `TIME_ZONE = 'America/Sao_Paulo'`.
3. Crie as tabelas iniciais do Django: `python manage.py migrate`. Isso cria o arquivo `db.sqlite3`.
4. Suba o servidor de desenvolvimento: `python manage.py runserver`.
5. Abra <http://127.0.0.1:8000/> no navegador (http, sem o "s").

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

Você deve ver a página inicial do Django (a do foguete), em português. No
terminal, aparece a linha `Starting development server at http://127.0.0.1:8000/`.

## Erro comum: Aviso de "unapplied migration(s)" ou porta em uso

Na primeira vez, o aviso vermelho de migrações pendentes é normal. Rode
`python manage.py migrate` antes do `runserver` e ele some. Se aparecer
"That port is already in use", geralmente já há um servidor ligado em outro
terminal. Pare esse servidor com `Ctrl+C` ou use outra porta:
`python manage.py runserver 8001`.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/academico/settings.py`](codigo/academico/settings.py)
- [`codigo/academico/urls.py`](codigo/academico/urls.py)

## Relação com o projeto final

Tudo começa aqui. A pasta `academico/`, com o `settings.py` em pt-br, e o
`manage.py` na raiz de `projeto-final/` nascem nesta etapa.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

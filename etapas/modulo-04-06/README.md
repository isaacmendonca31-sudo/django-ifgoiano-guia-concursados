# Módulo 4.6 — Rotas de cadastro, login e dashboard

## Objetivo

Aqui você cria as páginas da área do aluno: cadastro, login e dashboard.
Cada uma ganha a sua rota e a sua view no app `comum`, e os templates ficam
na pasta de templates do projeto. Por enquanto, o formulário ainda não
envia nada.

## Arquivos envolvidos

- `comum/urls.py` — rotas `cadastro`, `login`, `dashboard`
- `comum/views.py` — uma view por página
- `templates/comum/cadastro.html`, `login.html`, `dashboard.html`
- `templates/partials/_header.html` — menu com as novas páginas

## Passo a passo resumido

1. Crie `comum/urls.py` com `cadastro/`, `login/` e `dashboard/`, cada uma com seu `name=`.
2. Conecte no `academico/urls.py` com `path('', include('comum.urls'))`.
3. Mova os templates para `templates/` na raiz do projeto e aponte `TEMPLATES['DIRS']` para lá.
4. Escreva as três views em `comum/views.py`, cada uma mostrando o seu template.
5. Adicione Cadastro e Entrar ao menu do `_header.html`, sempre com `{% url %}`.
6. Monte o template de login estendendo `base.html`, com os campos de e-mail e senha (o envio é a próxima parte).

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

As três páginas abrem pelo menu e também pelo endereço direto, todas com
o mesmo visual do `base.html`. Por enquanto são só telas. Enviar o
formulário é o assunto da parte 4.7 em diante.

## Erro comum: TemplateDoesNotExist depois de mover os templates

Depois de subir os templates para a raiz, o Django só encontra esses
arquivos se `TEMPLATES[0]['DIRS']` apontar para a pasta `templates/` do
projeto. Use `BASE_DIR / 'templates'`. Sem isso, ele procura só dentro dos
apps, e a página some.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/comum/urls.py`](codigo/comum/urls.py)
- [`codigo/comum/views.py`](codigo/comum/views.py)
- [`codigo/templates/comum/login.html`](codigo/templates/comum/login.html)
- [`codigo/templates/comum/cadastro.html`](codigo/templates/comum/cadastro.html)
- [`codigo/templates/comum/dashboard.html`](codigo/templates/comum/dashboard.html)
- [`codigo/templates/partials/_header.html`](codigo/templates/partials/_header.html)

## Relação com o projeto final

Estas são as mesmas rotas `cadastro`, `login` e `dashboard` do projeto
final. Nas próximas partes, você liga o comportamento nessas mesmas telas:
enviar por POST, fazer login de verdade e salvar os dados.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

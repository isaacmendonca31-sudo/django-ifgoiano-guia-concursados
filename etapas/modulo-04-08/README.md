# Módulo 4.8 — Autenticação, dashboard, matrícula e desmatrícula

## Objetivo

Aqui o login passa a funcionar de verdade. Você liga o login por e-mail,
o logout, o menu que muda conforme a pessoa está logada ou não, a
dashboard protegida com as matrículas do aluno e as ações de matricular e
desmatricular.

## Arquivos envolvidos

- `comum/views.py` — `login`, `logout` e `dashboard` protegida
- `edu/views.py` — `matricular` e `desmatricular`
- `edu/urls.py` — rotas das ações por curso
- `templates/partials/_header.html` — menu conforme a sessão
- `templates/comum/dashboard.html` — matrículas do aluno

## Passo a passo resumido

1. No login, ache o usuário pelo e-mail e autentique com `authenticate()` + `login()`. Se não der certo, mostre um aviso e continue na mesma página.
2. Crie a view `logout` (POST) que encerra a sessão e volta para a `home`.
3. No `_header.html`, use `{% if user.is_authenticated %}` para trocar Entrar/Cadastro por Minha área/Sair.
4. Proteja a `dashboard` com `@login_required` e liste `request.user.aluno.matriculas`.
5. Crie `matricular`: exige login, pega o curso pelo id e cria a matrícula com `get_or_create` (sem duplicar).
6. Crie `desmatricular`: apaga só a matrícula daquele aluno naquele curso, e volta para a dashboard.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

Você entra com e-mail e senha, vê o menu mudar, se matricula num curso, vê
esse curso na dashboard e consegue desmatricular. Quem não está logado e
tenta abrir a dashboard é mandado para a página de login.

## Erro comum: Login "não entra" mesmo com a senha certa

Por dentro, o Django faz login pelo `username`. Como o formulário pede
e-mail, a view precisa primeiro achar o usuário pelo e-mail. Só depois ela
chama `authenticate(username=..., password=...)`.
Pular essa busca é o erro mais comum desta parte. Confira também se o
usuário está ativo (`is_active`).

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/comum/views.py`](codigo/comum/views.py)
- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/urls.py`](codigo/edu/urls.py)
- [`codigo/templates/partials/_header.html`](codigo/templates/partials/_header.html)
- [`codigo/templates/comum/dashboard.html`](codigo/templates/comum/dashboard.html)

## Relação com o projeto final

Este é o coração do projeto final. As rotas `login`, `logout`,
`dashboard`, `matricular` e `desmatricular` funcionam exatamente assim.
Na parte 4.9, entram as mensagens de confirmação.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

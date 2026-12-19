# Curso original — IF Goiano

Curso **Desenvolvimento Web com Python e Framework Django**, do IF Goiano:
https://mooc.ifgoiano.edu.br/enrol/index.php?id=394

Proposta original de Mauro Soares de Lima (Edital 16/2021). Professores no
Moodle: Douglas de França Alves, Frederico do Carmo Leite e Dorgival
Fidellis de Souza. Material, vídeos e atividades são do curso oficial.

### O que o curso do IFG ensina, módulo a módulo

**Módulo 1 — Introdução e primeira aplicação.** O que é Django, como um
projeto nasce, servidor de desenvolvimento no ar e a primeira resposta na
tela. É a base de tudo: sem projeto rodando, nada depois encaixa.

**Módulo 2 — Apps, rotas e views.** O projeto se divide em apps; a rota
em `urls.py` chama a view, a view responde. Endereço primeiro: sem rota,
página não encontrada.

**Módulo 3 — Templates e arquivos estáticos.** A página sai do código
Python e vira HTML de verdade, com CSS próprio. Template desenha, view
entrega os dados.

**Parte 4.1 — Herança, partials, contexto e URLs nomeadas.** Cabeçalho e
rodapé moram no `base.html`, uma vez só; cada página herda. Contexto é o
pacote de dados que a view entrega ao template. URL nomeada evita endereço
quebrado quando a rota muda.

**Parte 4.2 — Admin, dados e página de detalhe.** O Admin do Django
cadastra e edita registros sem você escrever tela. Página de detalhe
mostra um registro por vez, pelo endereço.

**Parte 4.3 — Admin: colunas, busca, filtros e paginação.** Admin vira
ferramenta de trabalho: lista com colunas úteis, busca, filtro e páginas
de resultados.

**Parte 4.4 — App comum, model Aluno e relacionamentos.** Model guarda no
banco. Aluno ligado ao usuário mostra relacionamento entre tabelas, o
coração de um sistema acadêmico.

**Parte 4.5 — Model Curso, filtros e mídia (upload).** Curso com foto:
campo de imagem exige Pillow, arquivo enviado mora em `media/`, filtro
separa o que aparece na lista.

**Parte 4.6 — Rotas e telas de cadastro, login e dashboard.** As telas
nascem: cadastro, login e painel. Tela pronta ainda não é login
funcionando; autenticação vem na 4.8.

**Parte 4.7 — Requisições GET, POST e token CSRF.** GET pede, POST envia.
O token CSRF prova que o formulário veio da sua página, não de um site
estranho.

**Parte 4.8 — Autenticação, dashboard, matrícula e desmatrícula.** Login
de verdade confere usuário e senha no servidor. Aluno entra, vê o painel,
matricula e desmatricula em curso.

**Parte 4.9 — Busca, mensagens e paginação.** Lista encontra: busca por
nome, mensagem confirma a ação, paginação divide lista grande.

**Parte 4.10 — Django Forms e validação.** Formulário confere antes de
salvar: inválido volta com erro e mantém o que foi digitado.

**Parte 4.11 — ModelForms e salvando o cadastro.** Form ligado ao model
salva direto, com validação do Django. É o cadastro completo, do clique
ao banco.

**Banco de dados no curso:** PostgreSQL, como no SUAP. No nosso guia o
padrão de estudo é SQLite, sem servidor de banco, e PostgreSQL entra como
ponte opcional com parada sem administrador.

**Versões do material original:** antigas para o computador de hoje. O
conteúdo vale; as versões, não. Nosso guia traduz para Windows 11, VS
Code, Python 3.12 e Django 5.2 LTS.

### Estrutura completa do curso no Moodle

- **Bem-vindo:** boas-vindas, informações do curso e fórum de avisos.
- **Módulo I:** introdução ao Django, primeira aplicação, ambiente, projeto e servidor. Vídeo Introdução. Arquivo `2.zip`.
- **Módulo II:** app `edu`, rotas e views. Vídeo Rotas e Views. Arquivo `3.zip`.
- **Módulo III:** templates, views, modelos e arquivos estáticos, `index.html`. Vídeo Templates/Views/Modelos. Arquivo `static.zip`.
- **Módulo IV:** herança, partials, contexto, URLs nomeadas, Admin com colunas/busca/filtros/paginação, app comum, model Aluno, model Curso, mídia/upload, telas de cadastro/login/dashboard, GET/POST/CSRF, autenticação, matrícula/desmatrícula, busca/mensagens/paginação, Forms e ModelForms. Vídeos Admin e Formulários. ZIPs 4.1, 4.2, 5 e academico.
- **Material complementar Git:** instalação e configuração, commit, `.gitignore`, repositório remoto, GitHub, branches, merge/rebase, desfazer ações e tags.
- **Pesquisa de satisfação e certificado oficial:** condições da plataforma do curso, sem executar pelo aluno.
- **Versões antigas e inconsistências** do material original ficam declaradas, sem apagar a origem: o conteúdo vale, as versões não.

---

# Nosso guia

<p align="center">
  <img src="https://img.shields.io/badge/Django-5.2_LTS-2F9E41?style=for-the-badge&logo=django&logoColor=white" alt="Django 5.2 LTS">
  <img src="https://img.shields.io/badge/Python-3.12-2F9E41?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.12">
  <img src="https://img.shields.io/badge/Windows_11-VS_Code-2F9E41?style=for-the-badge&logo=visualstudiocode&logoColor=white" alt="Windows 11 e VS Code">
  <img src="https://img.shields.io/badge/Licen%C3%A7a-MIT-2F9E41?style=for-the-badge" alt="Licença MIT">
</p>

Guia de estudo para acompanhar o curso **Desenvolvimento Web com Python e
Framework Django** (IF Goiano) no computador de hoje: **Windows 11, VS Code,
Python 3.12 e Django 5.2 LTS** — sem instalar as versões antigas do material.
Cada passo mostra **o que o curso mostra → por que quebra hoje → a correção**,
com o resultado que deve aparecer na tela e o bloco **Se der errado** para
quando algo não sai como esperado. No fim, o guia liga o que você aprende ao
trabalho real com Python/Django, inclusive em sistemas como o SUAP.

**[Ler o guia no mini site](https://luisrenaato.github.io/django-ifgoiano-guia-concursados/)**
— capítulos com busca, progresso salvo no navegador, preferências pessoais, certificado de conclusão autodeclarada ao fechar os 8 capítulos e leitura confortável no
celular. O mesmo conteúdo está inteiro no [GUIA.md](GUIA.md).

> **Aviso:** guia de estudo **independente**. Não é material oficial do
> IF Goiano nem da Câmara Municipal de Goiânia e não substitui o
> [curso oficial](https://mooc.ifgoiano.edu.br/enrol/index.php?id=394).
> Aqui não há vídeos, slides nem arquivos do curso: texto, código e CSS são
> próprios, simples e comentados, sem depender de CDN.

## O guia em imagens

| Computador | Celular | Busca pelo sintoma |
|---|---|---|
| ![Página inicial do guia no computador](assets-readme/home-desktop.png) | ![Página inicial do guia no celular](assets-readme/home-mobile.png) | ![Busca por "senha" no celular](assets-readme/busca-mobile.png) |
| Capítulos na ordem de estudo, com tempo estimado | Um capítulo de cada vez, junto da aula | Procure pelo erro ou pela palavra simples |

## O que tem aqui

| Parte | Para quê |
|---|---|
| [Mini site](https://luisrenaato.github.io/django-ifgoiano-guia-concursados/) | Ler por capítulos, buscar pelo sintoma e marcar o progresso |
| [GUIA.md](GUIA.md) | Passo a passo completo, avaliação do curso e adaptações |
| [etapas/](etapas/README.md) | O código como fica ao fim de cada módulo e de cada parte do módulo 4 |
| [projeto-final/](projeto-final/) | Sistema completo, comentado e testado, para rodar e conferir |
| [site/](site/README.md) | Fonte e gerador do mini site (só biblioteca padrão do Python) |

## Como usar

1. **Abra a aula** do curso, na ordem.
2. **Siga o capítulo** correspondente no mini site ou no GUIA.md — mesma
   ordem, do jeito Windows e VS Code.
3. **Confira o resultado esperado.** Não apareceu? Pare e use o bloco
   **Se der errado** daquele passo antes de avançar.
4. Ao fim de cada módulo, compare seu código com a etapa em
   [etapas/](etapas/README.md). Para ver o sistema inteiro funcionando,
   rode o [projeto-final/](projeto-final/).

Antes de começar, você precisa de noções básicas de Python e HTML e de um
Windows 11. **Não precisa** saber Django, banco de dados ou Git.

## Estrutura

```text
.
├── README.md          # esta porta de entrada
├── GUIA.md            # passo a passo completo, avaliação e adaptações
├── LICENSE            # MIT para o material original deste repositório
├── docker-compose.yml # PostgreSQL opcional (Docker não é requisito)
├── assets-readme/     # prints reais do mini site
├── site/              # fonte e gerador do mini site
├── docs/              # mini site gerado, publicado no GitHub Pages
├── etapas/            # retrato didático do código em cada módulo/parte
│   ├── modulo-01/ ... modulo-03/
│   └── modulo-04-01/ ... modulo-04-11/
└── projeto-final/     # sistema completo e executável
    ├── manage.py
    ├── academico/     # configurações do projeto (settings, urls)
    ├── edu/           # cursos, busca, matrícula
    ├── comum/         # aluno, cadastro, login, dashboard
    ├── templates/     # base, partials e páginas
    └── static/        # CSS e imagem próprios, sem CDN
```

Rotas do projeto final: `home`, `buscar`, `curso_detalhe`, `matricular`,
`desmatricular`, `cadastro`, `login`, `logout` e `dashboard`.

## Como rodar o projeto final (Windows, PowerShell)

Você precisa do Python 3.12 instalado e do PowerShell aberto na raiz deste
repositório:

```powershell
cd projeto-final
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py criar_cursos_exemplo
python manage.py runserver
```

Depois, abra <http://127.0.0.1:8000/> no navegador. Para parar o servidor,
volte ao terminal e aperte `Ctrl+C`. Se der erro ao ativar o `.venv`,
geralmente é a política de execução do PowerShell: rode uma vez
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` e ative de novo — os
detalhes e o porquê estão no [GUIA.md](GUIA.md).

Para conferir se está tudo funcionando: `python manage.py test` dentro de
`projeto-final/`. No GitHub, a integração contínua roda a verificação do
projeto, a conferência das migrations e os testes a cada push ou pull
request.

## Dois "servidores" diferentes (não confunda)

- **Servidor de desenvolvimento (`runserver`)**: entrega as páginas em
  <http://127.0.0.1:8000/> enquanto você estuda. Só para testar no seu
  computador — **não é servidor de produção**.
- **Banco de dados**: por padrão, **SQLite**, um arquivo local criado pelo
  `migrate`. Não precisa instalar nem ligar servidor de banco nenhum.

**SQL** é a linguagem que o banco entende; na prática, quem gera esse SQL é
o **ORM** do Django, a partir dos seus `models` e consultas em Python. Se um
dia quiser **PostgreSQL** (como no curso e em sistemas maiores), o projeto
aceita `DB_ENGINE=postgresql`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`,
`DB_HOST` e `DB_PORT` — nunca commite a senha. Há também um
`docker-compose.yml` opcional, só com o PostgreSQL, para estudo local.
Docker **não** é requisito.

**Privacidade:** os dados de exemplo são fictícios e o CPF aparece só como
identificador de estudo. Não use CPF, e-mail ou senha reais em testes,
capturas de tela ou repositórios públicos. Banco local, mídia enviada,
`.env` e ambiente virtual ficam fora do Git, pelo `.gitignore`.

## Etapas

- [Módulo 1 — Introdução e primeira aplicação](etapas/modulo-01/)
- [Módulo 2 — Apps, rotas e views](etapas/modulo-02/)
- [Módulo 3 — Templates e arquivos estáticos](etapas/modulo-03/)
- [Módulo 4.1 — Herança, partials, contexto e URLs nomeadas](etapas/modulo-04-01/)
- [Módulo 4.2 — Admin, exibindo dados e página de detalhe](etapas/modulo-04-02/)
- [Módulo 4.3 — Admin: colunas, busca, filtros e paginação](etapas/modulo-04-03/)
- [Módulo 4.4 — App comum, Aluno e relacionamentos](etapas/modulo-04-04/)
- [Módulo 4.5 — Modelo Curso, filtros e mídia](etapas/modulo-04-05/)
- [Módulo 4.6 — Rotas de cadastro, login e dashboard](etapas/modulo-04-06/)
- [Módulo 4.7 — Requisições GET, POST e token CSRF](etapas/modulo-04-07/)
- [Módulo 4.8 — Autenticação, dashboard, matrícula e desmatrícula](etapas/modulo-04-08/)
- [Módulo 4.9 — Busca, mensagens e paginação](etapas/modulo-04-09/)
- [Módulo 4.10 — Django Forms e validações](etapas/modulo-04-10/)
- [Módulo 4.11 — ModelForms e salvando o cadastro](etapas/modulo-04-11/)

## Tecnologias

Python 3.12 · Django 5.2 LTS · SQLite (PostgreSQL opcional) · HTML e CSS
próprios, sem CDN · GitHub Pages

## Status

Fork de trabalho na branch `luis`: visual do mini site, web writing e
correções em andamento, para depois abrir pull request ao repositório de
origem. O conteúdo de estudo já está completo e utilizável.

## Origem e uso

O código e os textos originais deste repositório estão sob a
[licença MIT](LICENSE). Essa licença não cobre o curso do IF Goiano, os
vídeos e materiais do curso nem as marcas de terceiros citadas como
referência — tudo isso pertence aos seus respectivos titulares.

## Login e progresso salvo

A barra lateral pode ser minimizada (o estado fica lembrado) e o botão
**Entrar** cria um perfil local com nome e e-mail do IFG
(`@ifgoiano.edu.br`): capítulos concluídos ficam salvos por perfil neste
navegador, com exportação/importação do progresso em JSON. Sem senha —
o site é estático (GitHub Pages) e nada sai do navegador.

Login oficial do IFG (Google institucional ou SUAP) não dá para ligar
direto num site estático: exige um cliente OAuth registrado pela
instituição (Google Workspace do IFG ou SUAP) e um servidor pequeno
para validar o retorno e guardar o progresso por usuário. Com esse
registro e um backend (o próprio Django do guia serve), o botão Entrar
passa a autenticar de verdade e o progresso sincroniza entre aparelhos.

## Site inteiro, capítulo a capítulo

Site: https://luisrenaato.github.io/django-ifgoiano-guia-concursados/

Home: **Guia Django** — “Aprenda fazendo, um passo por vez.” Botão **Começar**, busca, lista vertical de capítulos com nó modular, progresso e XP salvos no navegador, identificação local (não é login do IFG, sem verificação), tema claro/escuro, certificado do guia ao completar 8/8. Recolher capítulos pela setinha ao lado de Guia Django, sempre visível, abre e fecha a aba no celular.

### 01 · Antes de começar
Objetivo: Curso de um lado, guia do outro. O conteúdo vale. Use as versões deste guia.
Pergunta: A tela do curso não bate com a sua. Primeiro passo? Conferir a versão que o guia manda usar. Feedback: Versão diferente muda a tela. Confira antes de mexer.
Faça sozinho: abrir curso e guia lado a lado, achar um “se der errado” e dizer público e pré-requisitos sem olhar.

### 02 · Preparar o computador
Objetivo: Instale VS Code, Python 3.12 e Git. Sem (.venv) no terminal, não rode comando nenhum.
Comandos: `winget install Microsoft.VisualStudioCode`, `winget install Python.Python.3.12`, `winget install Git.Git`, `py -3.12 -m venv .venv`, `.venv\Scripts\Activate.ps1`, `python -m pip install --upgrade pip`, `pip install "Django==5.2.*" pillow`.
Sem admin: Pediu senha de administrador? Pare e chame o TI/GSOF.
Pergunta: O terminal não mostra (.venv). Você roda o comando? Não. Ativo a .venv primeiro.
Faça sozinho: reabrir o VS Code, abrir terminal novo e provar o ambiente ativo sem olhar o passo a passo.

### 03 · Primeira página
Objetivo: Rota chama, view responde, página aparece.
Pergunta: Você abriu / e deu página não encontrada. Onde olha primeiro? Na rota em urls.py.
Faça sozinho: criar uma rota nova, explicar o caminho em voz alta e trocar a resposta sozinho.

### 04 · Templates e Admin
Objetivo: Template desenha, contexto entrega, Admin cadastra.
Pergunta: O cabeçalho aparece igual em toda página. Ele mora onde? No base.html, uma vez só.
Faça sozinho: alterar o cabeçalho uma vez e provar a mudança em duas páginas.

### 05 · Modelos, cadastro e login
Objetivo: Model guarda, tela mostra, login entra no próximo capítulo.
Pergunta: A tela de login abre, mas entrar não funciona. Isso é defeito? Não. Login entra no próximo capítulo.
Faça sozinho: abrir o formulário, alterar um campo seguro, conferir e desfazer o teste.

### 06 · Formulários e listas
Objetivo: Formulário confere, lista encontra, matrícula confirma.
Pergunta: O formulário foi enviado com erro. O que a página deve fazer? Voltar com o erro e manter o que foi digitado.
Faça sozinho: cadastrar, errar de propósito, corrigir e provar mensagem + redirecionamento.

### 07 · Avaliação e SUAP
Objetivo: Curso ensina, guia traduz, SUAP é o próximo passo.
PostgreSQL opcional, SQLite padrão. Sem admin: parar, seguir em SQLite e chamar o TI. Senha nunca no código. Checklist de produção: publicar só com TI/GSOF.
Pergunta: O instalador pediu senha de administrador e você não tem. E agora? Parar, seguir em SQLite e chamar o TI.
Faça sozinho: juntar 3 evidências do que construiu e dizer o próximo estudo, com motivo.

### 08 · Erros rápidos
Objetivo: Leia o erro, ache a linha, corrija uma coisa.
Busca por sintoma, causa e correção. PATH: Modify → Optional Features → Next → Advanced Options → Add Python to environment variables → Install. Sem admin no PostgreSQL: SQLite segue, PostgreSQL espera o TI.
Pergunta: Deu NoReverseMatch. O que você copia pra buscar ajuda? Só o nome: NoReverseMatch.
Faça sozinho: provocar um erro, registrar sintoma e causa, desfazer e provar que voltou.

### Todo capítulo
Faça agora → comando → Resultado esperado → Se der errado. Quiz com gabarito só depois de responder, botão Ver resposta, Faça sozinho concreto, cola falada, XP uma vez por capítulo, concluir só após quiz tentado e Faça sozinho marcado.

### Certificado
Complete os 8 capítulos para gerar seu certificado do guia. Não substitui o certificado oficial do IFG. Baixar PNG, PDF A4 ou compartilhar, com nome da identificação local e data, sem código de verificação e sem carga horária inventada.

### Adaptações declaradas do nosso guia

VS Code no lugar do editor do material, Python 3.12, Django 5.2 LTS,
SQLite primeiro e PostgreSQL como ponte opcional com parada sem
administrador e chamada ao TI/GSOF, templates na raiz do projeto,
`SECRET_KEY` lida do ambiente e nunca escrita no código, perfil e
confirmação de cadastro reorganizados. Cada capítulo tem objetivo, cola
falada, comandos copiáveis, resultado esperado, bloco Se der errado,
pergunta com gabarito só depois de responder, Faça sozinho concreto e
certificado do guia não oficial ao completar 8/8.

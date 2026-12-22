# Guia Django

Site: https://luisrenaato.github.io/django-ifgoiano-guia-concursados/

---

## Curso antigo do IFG — completo, separado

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


---

## Nosso conteúdo — completo, sem resumir



<!-- inicio.md -->

# Guia do curso de Django do IF Goiano no Windows 11 com VS Code

**O curso:** **Desenvolvimento Web com Python e Framework Django**
(IF Goiano, 40 horas).

**Aqui, você faz no seu computador de hoje:** Windows 11, Visual
Studio Code, Python 3.12 e **Django 5.2 LTS** (versão de suporte longo).

**A ordem é a mesma** dos vídeos e do material — com os trechos que
não funcionam mais nas versões atuais corrigidos no caminho.

**Você constrói um sistema de matrículas completo:**

- cursos e cadastro de aluno;
- login e dashboard;
- matrícula e desmatrícula;
- busca, mensagens e paginação;
- formulários com validação.

> **Não instale as versões do material.** O curso usa Python 3.9.7,
> Django 3.2.7, Ubuntu 18.04, PostgreSQL 13 e PyCharm Edu — tudo fora
> de suporte. Use as versões indicadas aqui. O que as aulas ensinam
> continua valendo; só mudam as versões e o lugar dos cliques.

O método é sempre o mesmo: **o curso mostra** do jeito antigo,
este guia explica **por que aquilo quebra hoje** e entrega **a
correção** para Windows, VS Code e Django 5.2 LTS. Se travar,
procure pelo nome do erro na busca do site ou na tabela de erros
rápidos do último capítulo.

> Este guia acompanha o repositório público de referência
> `django-ifgoiano-guia-concursados`. Os links daqui são relativos à
> raiz desse repositório: em `projeto-final/` está o sistema pronto e
> comentado, e em `etapas/` está o código como ele fica ao fim de
> cada módulo ou parte.

> **Aviso:** este é um guia de estudo **independente**. Não é material
> oficial do IF Goiano nem da Câmara Municipal de Goiânia, e não
> substitui o curso. O curso oficial, com vídeos, material e
> certificação, está na plataforma do IF Goiano:
> [Desenvolvimento Web com Python e Framework Django](https://mooc.ifgoiano.edu.br/enrol/index.php?id=394).
> O texto, o código e o visual deste guia e do repositório são
> originais, escritos para acompanhar o curso. Nenhum arquivo, imagem
> ou trecho do material do curso é redistribuído aqui. O sistema de
> referência usa CSS próprio e leve, sem bibliotecas visuais de fora
> nem CDN, para funcionar sozinho, sem depender de arquivos de
> terceiros.


## Grava jogando

Flashcard: qual comando roda o Django? Toque em **manage.py** no capítulo e confira a cola.


<!-- 01-comecando.md -->

## 1. Público, objetivo e pré-requisitos

### Público

Este guia é para você se:

- acabou de entrar no **serviço público** e vai fazer o curso do
  IF Goiano no Windows 11, com o VS Code;
- vai trabalhar com sistemas web em **Python e Django** — em especial
  com o **SUAP** (Sistema Unificado de Administração Pública);
- já programa em outra linguagem e quer uma primeira experiência
  prática e completa com Django.

### Objetivo

No fim do caminho, você deve conseguir:

- preparar o ambiente de desenvolvimento no Windows (Python, VS Code,
  ambiente virtual, dependências e Git);
- criar um projeto Django e explicar o papel de projeto, app, rota,
  view, model, migration e template;
- construir telas com templates, herança, partials e arquivos
  estáticos;
- modelar dados com relacionamentos, usar o Admin e consultar o banco
  pelo ORM do Django;
- implementar cadastro, login, logout, área do usuário, matrícula e
  desmatrícula;
- implementar busca, mensagens de sucesso e erro e paginação;
- validar formulários com Django Forms e ModelForms, salvando o
  cadastro com senha protegida por hash;
- reconhecer o que o curso tem em comum com o SUAP e saber o que
  estudar depois.

### Pré-requisitos

- Noções básicas de Python (variáveis, funções, classes, listas e
  dicionários). O curso não ensina Python do zero.
- Noções básicas de HTML. CSS e JavaScript aparecem só como arquivos
  prontos do material.
- Um computador com Windows 11 e permissão para instalar programas.
- Conta no ambiente do curso do IF Goiano, para ver os vídeos e o
  material. Este guia não substitui o curso: ele anda junto com ele.

Você não precisa saber Django, banco de dados ou Git para começar.

## 2. Como usar este guia

1. Deixe a aula (vídeo ou texto) de um lado e este guia do outro.
2. Siga as seções 4 e 6 — elas acompanham a ordem das aulas.
3. Quando a aula fizer algo no PyCharm ou no Ubuntu, procure o passo
   correspondente aqui e faça do jeito **Windows/VS Code**.

Na prática, a ideia é a mesma; só mudam o lugar do clique e o
comando.

### Como ler cada passo

Cada passo deste guia segue a mesma ordem, para você nunca ficar no
escuro:

1. **O curso mostra** — o que a aula faz, no PyCharm, no Ubuntu ou
   nas versões antigas.
2. **Por que quebra hoje** — versão fora de suporte, comando de outro
   sistema ou clique que não existe no VS Code.
3. **A correção** — o comando ou o código certo para Windows, VS Code
   e Django 5.2 LTS, com o **resultado esperado** logo depois.

Se o resultado esperado não apareceu, pare ali e abra o bloco **Se
der errado** do próprio passo. Não avance com o ambiente quebrado:
erro de ambiente ignorado vira erro misterioso três aulas à frente.

### O que há no repositório de referência

| Pasta | Conteúdo | Quando usar |
|---|---|---|
| `projeto-final/` | Sistema completo e comentado, com `manage.py` na raiz | Conferir o resultado final, comparar arquivos e rodar o sistema pronto |
| `etapas/modulo-01/` a `etapas/modulo-03/` | `README.md` da etapa e pasta `codigo/` com o projeto como ele fica no fim do módulo | Conferir o código esperado ao terminar cada módulo |
| `etapas/modulo-04-01/` a `etapas/modulo-04-11/` | Idem, uma pasta para cada parte do módulo 4 | Conferir o código esperado ao terminar cada parte |

**Digite o código junto com a aula e com este guia.**

- Use `etapas/` e `projeto-final/` para **conferir** o resultado.
- Use os dois para **destravar** quando algo não sair.
- Não copie tudo sem ler: os arquivos do projeto final são comentados
  justamente para essa conferência.

### Segurança, privacidade e licença do material de referência

- **Nenhum dado real.** Os cursos de exemplo criados por
  `criar_cursos_exemplo` são inventados, e nenhum dado pessoal real
  acompanha o repositório. O CPF aparece só como identificador de
  estudo, do jeito que o curso desenha: **não use CPF, e-mail, senha
  ou foto reais** em testes, capturas de tela ou repositórios
  públicos. Para testar, invente os dados.
- **Arquivos fora do Git.** Banco local (`db.sqlite3`), uploads
  (`media/`), segredos (`.env`) e ambiente virtual (`.venv/`) ficam
  ignorados pelo `.gitignore` (seção 4.8).
- **Chave do Django.** A `SECRET_KEY` que acompanha a referência é
  uma chave de desenvolvimento, marcada como tal no código, e serve
  só para estudo no seu computador. Em qualquer uso real, a chave e
  as outras credenciais têm que vir de variáveis de ambiente, nunca
  do código versionado. O mesmo vale para a senha do PostgreSQL
  opcional (seção 4.11).
- **Licença.** O material original deste guia e do repositório
  (texto, código e CSS próprios) é distribuído sob a licença MIT,
  conforme o arquivo `LICENSE` do repositório. O curso, seus vídeos,
  seu material e as marcas do IF Goiano e da Câmara pertencem aos
  respectivos titulares e **não** estão cobertos por essa licença.
- **Testes automatizados.** O repositório tem integração contínua no
  GitHub Actions (`.github/workflows/testes.yml`): a cada push ou
  pull request, ela verifica o projeto, confere as migrations e roda
  os testes do `projeto-final/`. Docker não é requisito para seguir
  o guia. O `docker-compose.yml` da raiz é só um caminho opcional
  para subir um PostgreSQL de estudo (seção 4.11).

### Regras de tradução válidas para o curso inteiro

- **Prints do PyCharm:** os itens External Libraries, Scratches and
  Consoles e `.idea` não existem no VS Code. Ignore os três. A árvore
  de arquivos é o **Explorer**, primeiro ícone da barra esquerda do
  VS Code.
- **Comandos de Linux viram Windows:** `python3` vira `python`;
  `source venv/bin/activate` vira `.venv\Scripts\Activate.ps1`;
  `sudo apt-get` não se aplica. No terminal do Windows, os caminhos
  usam `\`; dentro do código Python, usam `/` ou o operador `/` sobre
  `BASE_DIR`.
- **O código do material pode vir com erros** (aspas curvas,
  `lang="en"`, rota sem barra final, nomes trocados). Aqui e no
  repositório, o código já vem corrigido para o Django 5.2. Copie
  daqui, não do PDF da aula.
- Cada etapa da seção 6 traz **objetivo**, **arquivos**, **passos
  numerados**, **resultado esperado** e um bloco **Se der errado**.
  Se o resultado esperado não apareceu, pare e resolva ali mesmo.
  Erro de ambiente que você deixa para depois vira um erro misterioso
  três aulas à frente.

### Como executar o projeto final pronto

Se você só quer ver o sistema funcionando, sem montar etapa por etapa:

1. Abra a pasta do repositório no VS Code e prepare o ambiente como
   mostra a seção 4 (ambiente virtual e dependências).
2. No terminal, entre na pasta do projeto final:
   `cd projeto-final`
3. Crie as tabelas e os cursos de exemplo:

   ```powershell
   python manage.py migrate
   python manage.py criar_cursos_exemplo
   ```

4. Crie um usuário administrador, se quiser acessar o Admin:
   `python manage.py createsuperuser`
5. Suba o servidor de desenvolvimento:
   `python manage.py runserver`
6. Abra `http://127.0.0.1:8000/` no navegador.

**Resultado esperado:** a página inicial lista os cursos de exemplo,
com busca e paginação. O cadastro em `/comum/cadastro/` cria uma
conta de aluno e, depois do login, a dashboard mostra as
matrículas.

## 3. Conceitos: venv, rota, view, model, migration e template

Aqui vão definições curtas, em linguagem simples. Cada conceito
volta a aparecer na etapa em que ele entra em cena pela primeira
vez.

| Conceito | O que é |
|---|---|
| **Ambiente virtual (venv)** | Uma pasta (`.venv`) com uma cópia isolada do Python e das bibliotecas do projeto. Cada projeto tem a sua, para a versão de um não quebrar o outro. Não é código do projeto e nunca vai para o Git. |
| **Projeto Django** | A configuração geral do sistema: `settings.py` (as opções), `urls.py` principal e `wsgi.py`/`asgi.py` (a entrada do servidor). |
| **App** | Um módulo do projeto que cuida de uma área. Aqui são dois: `edu`, para cursos e matrículas, e `comum`, para aluno e autenticação. Um projeto pode ter vários apps. |
| **Rota (URL)** | O endereço de uma página e a ligação dele com uma view, registrada com `path(...)`. Cada rota tem um **nome** (`name='home'`), usado nos links. Assim, o endereço pode mudar sem quebrar os templates. |
| **View** | A função Python que recebe o pedido do navegador, busca ou salva dados e devolve uma resposta — em geral, um template já preenchido. |
| **Model** | Uma classe Python que representa uma tabela do banco. Cada atributo é uma coluna; cada objeto é uma linha. |
| **Migration** | O arquivo de receita que traduz mudanças nos models para mudanças nas tabelas. O `makemigrations` escreve a receita; o `migrate` aplica no banco. |
| **ORM** | A camada do Django que transforma código Python (`Curso.objects.filter(ativo=True)`) em comandos SQL no banco. Quem escreve o SQL é o Django; no seu código, você trabalha com objetos. |
| **Template** | O arquivo HTML com marcações da linguagem de template do Django (`{{ variavel }}`, `{% for %}`, `{% url %}`). Repare: não é Python dentro do HTML. É uma linguagem própria, com regras próprias. |
| **Contexto** | O dicionário de dados que a view entrega ao template para ele preencher a página. |
| **Arquivos estáticos** | CSS, JavaScript, imagens e fontes que acompanham as páginas. Ficam em `static/` e você aponta para eles com `{% static %}`. |
| **Mídia** | Arquivos enviados por usuários, como a foto do aluno e o PPC do curso. Ficam em `media/`, separados dos estáticos. No banco vai só o caminho do arquivo. |
| **GET** | Tipo de pedido que coloca os dados na URL. Serve para ler: buscar, filtrar, paginar. A URL pode ser salva e compartilhada. |
| **POST** | Tipo de pedido que envia os dados no corpo da requisição, fora da URL. Serve para criar ou mudar algo: login, cadastro, matrícula. Senha nunca vai por GET. |
| **CSRF** | Proteção contra um site malicioso que tenta enviar um formulário fingindo ser você, usando a sua sessão. Todo formulário POST no Django leva `{% csrf_token %}`; sem o token, o servidor responde 403. |
| **Autenticação** | Confirmar quem a pessoa é (login e senha). O Django guarda a senha com **hash** (resumo irreversível), nunca em texto puro. |
| **Sessão** | O registro, no servidor, de que aquela pessoa já fez login. O navegador guarda só um cookie com o identificador da sessão. É a sessão que permite ao menu mostrar "Olá" e à dashboard saber de quem são as matrículas. |
| **Form** | Uma classe que define um formulário, seus campos e suas validações. Ela valida no servidor e devolve os dados já limpos em `cleaned_data`. |
| **ModelForm** | Um form gerado a partir de um model. Tipo, tamanho e opções dos campos vêm do model, sem você repetir as definições. |
| **Paginação** | Dividir uma lista longa em páginas (por exemplo, 3 cursos por página) e navegar entre elas. A lista precisa estar ordenada antes de paginar. |
| **Admin** | O painel administrativo pronto do Django (`/admin/`), para cadastrar, editar, buscar e apagar registros dos models registrados. |

O caminho de uma página, do clique até a tela, é sempre o mesmo:
**rota → view → model/banco → template → navegador**. Esse é o
padrão MVT (Model-View-Template), que o módulo 1 apresenta. É ele
que organiza também sistemas grandes, como o SUAP.


## Palavras que você vai ver (sempre com o mesmo nome)

- **VS Code** — o editor onde você escreve o código.
- **Django** — o molde (framework) em Python que organiza o sistema web.
- **PATH** — a lista de pastas que o Windows consulta pra achar um programa pelo nome.
- **.venv** — a mochila do projeto: pasta com as bibliotecas só deste projeto.
- **ORM** — a ponte que transforma classes Python em tabelas do banco.
- **SUAP** — o sistema administrativo usado na Câmara; este guia prepara você pra ele.

## No computador da Câmara

- Se o Windows pedir **senha de administrador** pra instalar, não tente adivinhar: chame o **TI** e mostre esta página.
- O erro de **ExecutionPolicy** no terminal tem correção completa no capítulo de ambiente, com comando copiável — não precisa de admin pra ela.
- Travou em qualquer tela? Anote o texto exato do erro e busque em **Erros rápidos**: sintoma, causa e correção no mesmo cartão.

## Créditos do curso original

- Proposta original Python/Django: **Mauro Soares de Lima** (Edital 16/2021).
- Professores listados no Moodle: **Douglas de França Alves**, **Frederico do Carmo Leite** e **Dorgival Fidellis de Souza**.
- Este guia é material de apoio independente, feito a partir do curso — não substitui o curso nem o certificado dele.


<!-- 02-ambiente.md -->

## 4. Ambiente no Windows 11 com VS Code


**Faça agora:** instale VS Code, Python 3.12 e Git, nesta ordem. Um caminho só: os instaladores oficiais ou o comando abaixo.

### Instalar as ferramentas

No PowerShell, um comando por vez, nesta ordem:

```powershell
winget install Microsoft.VisualStudioCode
winget install Python.Python.3.12
winget install Git.Git
```

| Ferramenta | Versão recomendada | Para quê |
|---|---|---|
| VS Code | Última | Editor (substitui o PyCharm Edu do curso) |
| Python | **3.12 (64 bits)** — é o padrão deste guia e dos vídeos; use esta versão | Linguagem do curso |
| Git | Última | Versionamento (opcional, recomendado) |
| PostgreSQL | 16 ou 17, com pgAdmin 4 | **Opcional.** Só para a subseção 4.11; o padrão deste guia é SQLite (seção 4.10) |

**Caminho recomendado (um só, para não misturar):** baixe o Python
3.12 no site oficial (python.org). Na **primeira tela** do
instalador, antes de clicar em qualquer botão, marque a caixinha
**"Add python.exe to PATH"** no rodapé da janela — PATH é a lista
de pastas onde o Windows procura programas pelo nome; sem essa
caixinha, o comando `python` não é encontrado depois. Só então
clique em **Install Now**. Instale também o VS Code e o Git pelos
sites oficiais.

**Alternativa, só se você já usa terminal:** o comando `winget` acima instala os três. Escolha um caminho ou outro, não os dois.

**Resultado esperado:** em um terminal novo, `python --version`
responde `Python 3.12.x`.

**Se der errado:** você digita `python` e abre a Microsoft Store, ou
aparece "python não é reconhecido". Em geral, o Python ficou fora do
PATH ou nem foi instalado. Reinstale marcando "Add python.exe to
PATH", feche e reabra o VS Code e teste de novo.

### Extensões do VS Code

**Ação:** no VS Code, clique no ícone de blocos (Extensões) na barra
esquerda, busque e instale: **Python** (Microsoft), **Pylance** (vem
junto com a extensão Python) e **Django** (Baptiste Darthenay).

**Resultado esperado:** as três extensões aparecem como instaladas.

### Criar a pasta de trabalho e abrir no VS Code

**Decida a pasta agora (uma das duas):**

- **Acompanhando o curso (recomendado):** crie a pasta
  `Documentos\curso-django`. É nela que você digita tudo.
- **Só conferindo o código pronto:** abra a raiz do repositório de
  referência, clonado ou descompactado. Não misture os dois: o
  projeto que você digita não vai dentro do repositório de
  referência.

No VS Code, vá em **Arquivo > Abrir Pasta** e selecione a pasta
escolhida. Se ele perguntar se você confia nos autores, confirme.

**Resultado esperado:** o nome da pasta aparece no topo do Explorer,
à esquerda.

### Criar o ambiente virtual (.venv)

Um **ambiente virtual** é uma pasta com uma cópia isolada do Python
e das bibliotecas de um projeto. Na prática, é ali que o Django
deste curso vai morar, sem mexer com outros projetos nem com o
Python do sistema. A pasta se chama `.venv`, com ponto no início.

**Ação:** abra o terminal integrado com **Ctrl + `** (a tecla do
acento grave, acima do Tab) ou em **Terminal > Novo Terminal**.
Confira se o terminal abriu dentro da pasta de trabalho — o caminho
aparece na linha do prompt — e crie o ambiente:

```powershell
py -3.12 -m venv .venv
```

**Resultado esperado:** aparece uma pasta `.venv` nova no Explorer,
com milhares de arquivos dentro. Isso é normal: é a cópia isolada do
Python. Essa pasta não é código do projeto e nunca vai para o Git
(seção 4.8).

### Ativar o ambiente virtual

Criar não basta. Cada terminal novo começa **sem** o ambiente
ativo, então ativar faz parte do início de cada sessão (seção 4.7).

**Ação:**

```powershell
.venv\Scripts\Activate.ps1
```

**Resultado esperado:** `(.venv)` aparece no começo da linha do
terminal. Sem esse sinal, nenhum comando de instalação vale para o
projeto: o `pip` instala fora do ambiente isolado.

**Se der errado:** erro de **ExecutionPolicy** ("a execução de
scripts foi desabilitada neste sistema"). O PowerShell barrou o
script de ativação, mas o seu `.venv` está certo. Libere a política
uma única vez para o seu usuário e ative de novo:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.venv\Scripts\Activate.ps1
```

**O que esse comando faz, sem susto:** o Windows bloqueia scripts
por segurança. `RemoteSigned`, só para o seu usuário
(`-Scope CurrentUser`), permite rodar scripts criados no seu
computador — como o de ativar o `.venv` — e continua exigindo
assinatura de scripts baixados da internet. Não desliga antivírus
nem abre o computador inteiro. Você não precisa trocar para o
Command Prompt; liberar uma vez resolve de vez.

### Instalar as dependências

**Ação:** com `(.venv)` visível no terminal:

**Decida pelo seu caso (um caminho só):** pasta própria do curso,
use o comando direto abaixo. Clonou o repositório de referência,
use o `requirements.txt` dele, mais abaixo. Não rode os dois.

```powershell
python -m pip install --upgrade pip
pip install "Django==5.2.*" pillow
```

- **Django 5.2 LTS** é a versão atual de suporte longo. Não instale
  o Django 3.2.7 do material, que nem roda no Python 3.12, nem o 5.1
  de alguns manuais, que já saiu de suporte.
- **psycopg** é o driver de PostgreSQL para Python (substitui o
  `psycopg2` do material). Ele é **opcional** e só entra na seção
  4.11, se você for usar PostgreSQL. Para estudar com SQLite, não
  instale agora.
- **Pillow** é exigido pelo campo de imagem (`ImageField`) da foto do
  aluno (parte 4.5).

**Resultado esperado:** linhas `Successfully installed Django-5.2.x`
e `pillow-...`. Confira com
`python -m django --version`, que responde `5.2.x`.

Se a sua pasta já tem um `requirements.txt`, como no repositório de
referência, o caminho equivalente é:

```powershell
pip install -r requirements.txt
```

Registre manualmente no `requirements.txt` só as linhas curadas:

```text
Django>=5.2,<5.3
psycopg[binary]>=3.2,<4
```

É o `requirements.txt` que permite a outra pessoa recriar o seu
ambiente: ela cria o próprio `.venv` e roda
`pip install -r requirements.txt`. Por isso o `.venv` em si nunca é
compartilhado nem versionado.

**Se der errado:** `django-admin` não é reconhecido depois da
instalação. Se der errado assim, geralmente é porque o `.venv` não
estava ativo na hora de instalar. Confira o `(.venv)`, ative e
instale de novo.

### Interpretador do VS Code e início de cada sessão

**Ação:** pressione **Ctrl+Shift+P**, digite
`Python: Select Interpreter` e escolha a opção com `.venv` no caminho
(algo como `.\.venv\Scripts\python.exe`).

**Resultado esperado:** o canto inferior direito do VS Code mostra a
versão do Python com `('.venv': venv)`. É isso que faz o editor
enxergar o Django instalado. Sem isso, os imports aparecem
sublinhados mesmo com tudo certo no terminal.

**Ritual de cada sessão de estudo**, sempre nesta ordem:

1. Abra a pasta de trabalho no VS Code.
2. Abra o terminal com **Ctrl + `**.
3. Ative o ambiente: `.venv\Scripts\Activate.ps1` e confira o
   `(.venv)`.
4. Entre na pasta onde fica o `manage.py` do projeto em que vai
   trabalhar (por exemplo, `cd projeto-final`).
5. Suba o servidor quando a aula pedir:
   `python manage.py runserver` e abra `http://127.0.0.1:8000/` no
   navegador.

Enquanto roda, o `runserver` ocupa o terminal. Para rodar outro
comando, abra um segundo terminal no botão **+** do painel e ative o
`.venv` nele também. **Ctrl+C** encerra o servidor.

Guarde esta frase: comando do Django é sempre
`python manage.py <comando>`, de dentro da pasta do `manage.py`, com
o `(.venv)` ativo. Metade dos erros do curso é essa frase quebrada.

### Git sem enviar o ambiente virtual

**Ação:** antes do primeiro commit, crie um arquivo `.gitignore` na
raiz da pasta de trabalho, **com o ponto no nome**:

```gitignore
.venv/
__pycache__/
*.pyc
db.sqlite3
.env
media/
staticfiles/
```

Cada linha tem um motivo. O `.venv/` é o ambiente isolado, que dá
para recriar pelo `requirements.txt`. `__pycache__/` e `*.pyc` são
arquivos que o Python gera sozinho. `db.sqlite3` é o banco local de
estudo. O `.env` guarda segredos. `media/` guarda os uploads dos
usuários. E `staticfiles/` é a pasta que o `collectstatic` gera em
produção (seção 4.12): é cópia, não código.

**Resultado esperado:** o painel de Controle do Código-Fonte lista
apenas os arquivos do projeto, em número pequeno.

**Se der errado:** o painel mostra **milhares de arquivos** para
commitar. Isso quer dizer que o `.venv` inteiro entrou, porque o
`.gitignore` não existia ou foi criado sem o ponto — `gitignore`,
sem ponto, o Git simplesmente ignora. Não confirme esse commit.
Crie ou corrija o `.gitignore`, rode `git reset` no terminal para
desfazer a preparação e confira: a lista tem que cair para só os
arquivos do projeto.

### Dois servidores diferentes: aplicação e banco de dados

A palavra "servidor" aparece no curso com dois sentidos diferentes,
e confundir os dois é uma dúvida bem comum. São dois programas
diferentes, com papéis diferentes:

| | Servidor de desenvolvimento (Django) | Servidor de banco de dados |
|---|---|---|
| O que é | O comando `python manage.py runserver` | Um programa separado, como o PostgreSQL, que guarda os dados e responde consultas |
| Papel | Receber os acessos do navegador, executar as views e entregar as páginas | Guardar as tabelas e executar os comandos SQL que o Django envia |
| Endereço neste guia | `http://127.0.0.1:8000/` (o próprio computador, porta 8000) | No PostgreSQL local, em geral `127.0.0.1`, porta 5432 |
| Precisa instalar algo a mais? | Não: vem com o Django | Depende do banco escolhido (seções 4.10 e 4.11) |

Resumindo: o **runserver entrega páginas** e o **banco guarda
dados**. Quando uma view precisa de dados, o Django conversa com o
banco, recebe o resultado e monta a página que o runserver entrega
ao navegador.

A conversa com o banco acontece em **SQL**, a linguagem padrão dos
bancos relacionais (`SELECT`, `INSERT`, `UPDATE`, `DELETE`). No
Django, em geral, você não escreve SQL na mão: os **models**
descrevem as tabelas em Python e o **ORM** gera o SQL de cada
operação. Por exemplo, `Curso.objects.filter(ativo=True)` vira uma
consulta SQL que seleciona os cursos ativos. Saber que existe SQL
por baixo ajuda a ler mensagens de erro e, mais tarde, a investigar
consulta lenta. Mas escrever o SQL na mão não é preciso neste
curso.

### Banco padrão: SQLite, sem servidor de banco

A referência deste guia usa **SQLite por padrão**. Repare que o
SQLite não é um servidor: é um único arquivo local (`db.sqlite3`,
criado na raiz do projeto), que o próprio Django lê e escreve com
uma biblioteca que já vem no Python.

Na prática, isso quer dizer:

- **Você não precisa instalar nem iniciar servidor de banco
  nenhum.**
- Basta o ambiente da seção 4, as dependências instaladas,
  `python manage.py migrate` para criar as tabelas no arquivo e
  `python manage.py runserver` para entregar as páginas.
- O arquivo `db.sqlite3` é dado local de estudo: fica fora do Git
  (seção 4.8) e pode ser apagado e recriado com `migrate` quando um
  exercício pedir para começar do zero.

O SQLite dá conta do curso inteiro. A troca para PostgreSQL, a
seguir, é opcional e serve para deixar o estudo mais parecido com o
ambiente do curso original e com o do SUAP.

### Opcional: PostgreSQL, como no curso e no SUAP

O curso original e o SUAP usam **PostgreSQL**, que é um servidor de
banco de verdade: um programa separado, que precisa estar instalado
e rodando para o Django conseguir conectar. Esta subseção é
opcional. Se você ficar no SQLite, acompanha o curso inteiro sem
perder conteúdo. O caminho abaixo é o previsto pela referência, mas
**foi testado** em 20/12/2026 (PostgreSQL 16.2, Django 5.2,
`psycopg[binary]`): banco e usuário criados, `migrate` criou as
tabelas, `createsuperuser` cadastrou o administrador e o login no
admin funcionou. Se algo sair diferente na sua máquina, confira a
documentação do PostgreSQL e do Django para a sua versão.

**Passo 1 — Instalar o PostgreSQL.** Instale a versão 16 ou 17 com o
pgAdmin 4 (seção 4.1). Durante a instalação, defina e guarde a senha
do usuário administrador `postgres`. No fim, o serviço do PostgreSQL
fica rodando no Windows.

**Passo 2 — Criar banco e usuário do projeto.** No pgAdmin, ou pela
ferramenta de linha de comando `psql`, crie um banco e um usuário
próprios para o projeto (não use o usuário `postgres` no dia a dia):

```sql
CREATE DATABASE db_academico;
CREATE USER academico WITH PASSWORD 'defina-uma-senha';
GRANT ALL PRIVILEGES ON DATABASE db_academico TO academico;
\c db_academico
GRANT ALL ON SCHEMA public TO academico;
```

A última linha é necessária no PostgreSQL 15 ou mais novo: sem ela, o `migrate` falha com `permission denied for schema public` (testado em 20/12/2026, PostgreSQL 16.2 + Django 5.2).

**Alternativa com Docker (opcional).** Se você já usa Docker, dá
para subir só o PostgreSQL pelo `docker-compose.yml` da raiz do
repositório, sem instalar o banco no Windows. Na raiz,
`docker compose up -d` cria o banco e o usuário a partir das
variáveis `DB_NAME`, `DB_USER` e `DB_PASSWORD` (com valores de
estudo como padrão) e expõe a porta `5432`. Nesse caso, o contêiner
substitui os passos 1 e 2, e o resto é igual. Docker continua
**não** sendo requisito: é só um caminho a mais para quem já tem.

**Passo 3 — Configurar as variáveis de ambiente.** A referência lê a
configuração do banco de variáveis de ambiente, para nenhuma senha
ficar escrita no código nem ir parar no Git. Os nomes são exatamente
estes:

| Variável | Significado | Exemplo |
|---|---|---|
| `DB_ENGINE` | Qual banco usar: `sqlite` ou `postgresql` | `postgresql` |
| `DB_NAME` | Nome do banco | `db_academico` |
| `DB_USER` | Usuário do banco | `academico` |
| `DB_PASSWORD` | Senha do usuário | (a senha definida no passo 2) |
| `DB_HOST` | Endereço do servidor de banco | `127.0.0.1` |
| `DB_PORT` | Porta do servidor de banco | `5432` |

Sem nenhuma variável definida, o padrão é `DB_ENGINE=sqlite`, ou
seja, o comportamento da seção 4.10. Para usar o PostgreSQL, defina
as variáveis no PowerShell **antes** de rodar os comandos do Django,
no mesmo terminal:

```powershell
$env:DB_ENGINE = 'postgresql'
$env:DB_NAME = 'db_academico'
$env:DB_USER = 'academico'
$env:DB_PASSWORD = 'defina-uma-senha'
$env:DB_HOST = '127.0.0.1'
$env:DB_PORT = '5432'
```

Variáveis definidas assim valem só para aquele terminal e somem
quando você fecha. Então é preciso repetir a cada sessão em que for
usar o PostgreSQL. **Nunca** escreva a senha em arquivo versionado
(`settings.py`, README, commit). Se você usar um arquivo `.env` para
guardar os valores, ele já está no `.gitignore` (seção 4.8).

**Passo 4 — Driver e criação das tabelas.** O driver é o **psycopg**
(ele substitui o `psycopg2` do material). Se você seguiu o guia com SQLite, ele ainda não está instalado: instale agora com `pip install "psycopg[binary]"` dentro do `.venv` ativo.
Com as variáveis definidas e o `(.venv)` ativo, na pasta do
`manage.py`:

```powershell
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

**Resultado esperado:** o `migrate` cria as tabelas no banco
`db_academico` (dá para ver no pgAdmin), o `createsuperuser`
cadastra o administrador nesse banco e o `runserver` entrega as
páginas em `http://127.0.0.1:8000/`, como sempre. Repare na divisão
de papéis: quem guarda os dados agora é o PostgreSQL; quem entrega
as páginas continua sendo o runserver.

**Se der errado:** confira nesta ordem, sem chutar:

1. **Serviço ligado?** `could not connect` na porta 5432 quase
   sempre é o serviço do PostgreSQL parado (ou o contêiner do Docker
   desligado). Ligue o serviço e tente de novo.
2. **Variáveis neste terminal?** As variáveis `DB_*` valem só para o
   terminal em que foram definidas. Terminal novo, variáveis novas.
3. **Banco, usuário e senha batem?** `password authentication
   failed` quer dizer que o servidor respondeu, mas recusou a
   combinação usuário e senha. Confira o que foi criado no passo 2 —
   a senha é a do usuário do projeto, não a do `postgres`.
4. **Driver instalado?** `No module named 'psycopg'` quer dizer que
   o driver não está no `.venv` ativo. Ative o `.venv` e instale as
   dependências de novo (seção 4.6).
5. **Tabelas criadas neste banco?** Trocar de banco não leva as
   tabelas junto: o PostgreSQL novo começa vazio, mesmo com as
   migrations antigas no projeto. Rode `python manage.py migrate`
   com as variáveis definidas. Se aparecer `relation "..." does not
   exist`, é exatamente isso: falta migrar neste banco. Os dados do
   SQLite também não migram sozinhos — crie o superusuário e os
   dados de exemplo de novo neste banco.

### Desenvolvimento e produção são ambientes diferentes

Tudo neste guia é **desenvolvimento**: o `runserver` serve as
páginas e também os arquivos estáticos e de mídia, com
`DEBUG = True` mostrando páginas de erro bem detalhadas. Isso é de
propósito, para estudar. **Não** é o ambiente de um sistema no ar.

Em **produção**, como no SUAP:

- o `runserver` não é usado. Um **servidor de aplicação** roda o
  Django e um **servidor web** recebe os acessos e entrega os
  arquivos estáticos e de mídia;
- `DEBUG = False` e `ALLOWED_HOSTS` lista apenas os domínios reais do
  sistema;
- `python manage.py collectstatic` junta os arquivos estáticos na
  pasta `STATIC_ROOT` para o servidor web entregar. É por isso que
  você não roda esse comando durante o estudo: ele criaria uma cópia
  e você não saberia mais qual pasta editar;
- a pasta de mídia (os uploads) fica em um lugar adequado, com cópia
  de segurança, servida pelo servidor web, e não pelo Django;
- segredos (chave do Django, senha do banco) vêm de variáveis de
  ambiente, nunca do código versionado.

O curso não cobre publicação em produção. O ponto aqui é você
reconhecer essa fronteira: comando e configuração de estudo não se
copiam para um servidor real sem essa troca de ambiente.

### Confira: o ambiente está pronto?

Antes de ir para o módulo 1, confira estes cinco sinais. Se algum
faltar, volte à subseção indicada:

- [ ] `python --version` responde 3.12.x.
- [ ] A pasta `.venv` existe e o terminal mostra `(.venv)` (4.4 e 4.5).
- [ ] `python -m django --version` responde `5.2.x` (4.6).
- [ ] O canto do VS Code mostra o interpretador com `.venv` (4.7).
- [ ] Você sabe em qual pasta está trabalhando: o prompt do
  terminal mostra `Documentos\curso-django` (ou a raiz do
  repositório de referência) (4.3).

O `runserver` ainda **não** entra aqui: o projeto Django só é
criado no módulo 1. Lá, o sinal de que deu certo é o servidor subir
e o navegador abrir `http://127.0.0.1:8000/`.

Com os cinco sinais, o ambiente está pronto. PostgreSQL continua
opcional: ele é a ponte para o ambiente do curso original e do
SUAP, não um requisito para estudar.


> SQLite primeiro para você destravar. PostgreSQL é a ponte depois, com admin/TI ou máquina própria. Sem senha de administrador, para antes de baixar, segue em SQLite e chama o TI/GSOF. Não existe PostgreSQL portable de iniciante.


> SECRET_KEY mora no ambiente/cofre, nunca no código nem no Git. Se vazar, gera outra e troca no cofre; sessões antigas podem cair.


<!-- 03-modulos-1-a-3.md -->

## 5. Projeto final: apps, pastas e rotas

Esta é a estrutura em que o passo a passo termina. Ela é um pouco
diferente da que aparece nas aulas — templates e estáticos na raiz,
nomes de rota padronizados — e as diferenças estão listadas na
seção 9. Se você construir acompanhando este guia, chega exatamente
nesta arquitetura. Se preferir só conferir, o mesmo desenho está em
[`projeto-final/`](projeto-final/).

```text
projeto-final/
├── manage.py                  # entrada de todos os comandos
├── academico/                 # pacote de configuração do projeto
│   ├── settings.py
│   ├── urls.py                # rotas principais
│   ├── wsgi.py
│   └── asgi.py
├── edu/                       # app de cursos e matrículas
│   ├── models.py              # Curso e Matricula
│   ├── views.py
│   ├── urls.py
│   ├── admin.py
│   └── management/commands/criar_cursos_exemplo.py
├── comum/                     # app de aluno e autenticação
│   ├── models.py              # Aluno
│   ├── views.py
│   ├── urls.py
│   ├── forms.py
│   ├── validations.py
│   └── admin.py
├── templates/                 # templates na raiz, compartilhados
│   ├── base.html
│   ├── partials/
│   │   ├── _header.html
│   │   └── _alertas.html
│   ├── edu/
│   │   ├── home.html
│   │   ├── curso_detail.html
│   │   ├── buscar.html
│   │   └── matricular.html
│   └── comum/
│       ├── login.html
│       ├── cadastro.html
│       └── dashboard.html
├── static/                    # CSS, JavaScript e imagens do projeto
└── media/                     # uploads (criada ao primeiro envio)
```

Algumas decisões valem para o projeto inteiro:

- O `manage.py` fica na raiz de `projeto-final/`, e todos os
  comandos rodam de lá.
- O pacote de configuração se chama `academico`, em minúsculas e sem
  acento, como manda a convenção de pacotes Python.
- Templates e estáticos ficam na raiz, compartilhados pelos dois
  apps, configurados no `settings.py` com `DIRS` apontando para
  `templates/` e `STATICFILES_DIRS` para `static/`. É um desenho só,
  sem template duplicado dentro dos apps.
- Idioma `pt-br` e fuso `America/Sao_Paulo` desde o início.

### Rotas e nomes

| Nome da rota | Caminho | View | Template |
|---|---|---|---|
| `home` | `''` (raiz) | lista de cursos ativos, paginada | `edu/home.html` |
| `buscar` | `buscar/` | busca de cursos por termo (GET) | `edu/buscar.html` |
| `curso_detalhe` | `cursos/<int:curso_id>/` | detalhe do curso e situação da pessoa | `edu/curso_detail.html` |
| `matricular` | `cursos/<int:curso_id>/matricular/` | confirmação e criação da matrícula (POST) | `edu/matricular.html` |
| `desmatricular` | `cursos/<int:curso_id>/desmatricular/` | cancelamento da matrícula (POST) | — (redireciona) |
| `cadastro` | `comum/cadastro/` | cadastro de usuário e aluno | `comum/cadastro.html` |
| `login` | `comum/login/` | entrada com e-mail e senha | `comum/login.html` |
| `logout` | `comum/logout/` | saída (somente POST) | — (redireciona) |
| `dashboard` | `comum/dashboard/` | matrículas do aluno logado | `comum/dashboard.html` |
| `admin` | `admin/` | painel administrativo do Django | — |

Todas as rotas terminam com barra. Nos templates, você aponta para
elas pelo nome (`{% url 'curso_detalhe' curso.id %}`), nunca pelo
caminho escrito na mão.

### Comando de dados de exemplo

```powershell
python manage.py criar_cursos_exemplo
```

Ele cria cursos de exemplo para a página inicial, a busca e a
paginação já terem conteúdo no primeiro acesso. O comando fica em
[`projeto-final/edu/management/commands/criar_cursos_exemplo.py`](projeto-final/edu/management/commands/criar_cursos_exemplo.py)
e você pode rodar mais de uma vez sem duplicar os cursos.

## 6. Passo a passo por módulo

Cada etapa mostra o objetivo, os arquivos envolvidos, os passos, o
resultado esperado e os erros conhecidos. Os trechos de código aqui
são só os essenciais. O código completo e comentado de cada estado
está na pasta da etapa, em `etapas/`, e na versão final, em
`projeto-final/`.

### Módulo 1 Introdução e primeira aplicação

**Objetivo:** entender o padrão MVT, criar o projeto Django e subir
o servidor de desenvolvimento pela primeira vez.

**Arquivos:** estrutura gerada pelo Django (`manage.py`,
`academico/settings.py`, `academico/urls.py`). Conferência:
[`etapas/modulo-01/README.md`](etapas/modulo-01/README.md) e
[`etapas/modulo-01/codigo/`](etapas/modulo-01/codigo/).

**Passos:**

1. Com o ambiente da seção 4 pronto e o `(.venv)` ativo, dentro da
   pasta de trabalho, crie o projeto **com o ponto no fim**. É o
   ponto que faz o `manage.py` nascer na raiz da pasta atual:

   ```powershell
   django-admin startproject academico .
   ```

   Sem o ponto, o Django cria uma pasta a mais e o `manage.py` fica
   um nível abaixo. Os dois jeitos funcionam, mas aqui e no projeto
   final o `manage.py` fica na raiz.
2. Abra `academico/settings.py` e ajuste idioma e fuso:

   ```python
   LANGUAGE_CODE = 'pt-br'
   TIME_ZONE = 'America/Sao_Paulo'
   ```

   Repare que esse arquivo é código Python: comentário só com `#` na
   frente, e nenhum texto solto.
3. Crie as tabelas iniciais (usuários, sessões e as outras tabelas do
   próprio Django) e suba o servidor:

   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

4. Abra `http://127.0.0.1:8000/` no navegador. É `http`, sem "s"; o
   endereço com `https://localhost:8000` que aparece no material não
   abre.

**Resultado esperado:** no terminal, a linha
`Starting development server at http://127.0.0.1:8000/`. No
navegador, a página inicial padrão do Django, a tela do foguete. E,
no Explorer, o `manage.py` na raiz e a pasta `academico/` com
`settings.py`, `urls.py`, `wsgi.py` e `asgi.py`.

**Se der errado:**

- Aviso de migrações não aplicadas ("unapplied migration(s)"): rode
  `python manage.py migrate` antes do `runserver`.
- "That port is already in use": já tem um servidor rodando em outro
  terminal. Encerre lá com Ctrl+C ou use outra porta:
  `python manage.py runserver 8001`.
- Conexão recusada no navegador: o servidor está desligado. Suba de
  novo e deixe o terminal aberto enquanto você usa a página.
- `SyntaxError` ao subir: se der errado assim, geralmente é texto
  solto colado no `settings.py` junto do código.

### Módulo 2 Apps, rotas e views

**Objetivo:** criar o app `edu`, registrar uma rota e responder com
uma view sua, no lugar da página padrão do Django.

**Arquivos:** `edu/views.py`, `edu/urls.py` (novo),
`academico/urls.py`, `academico/settings.py`. Conferência:
[`etapas/modulo-02/README.md`](etapas/modulo-02/README.md) e
[`etapas/modulo-02/codigo/`](etapas/modulo-02/codigo/).

**Passos:**

1. Crie o app, na pasta do `manage.py`, com `(.venv)` ativo:

   ```powershell
   python manage.py startapp edu
   ```
2. Registre o app em `academico/settings.py`, dentro de
   `INSTALLED_APPS`, com a vírgula:

   ```python
   INSTALLED_APPS = [
       # ... apps do Django ...
       'edu',
   ]
   ```

   Não escreva `django.contrib.edu`. App do seu projeto entra só com
   o nome.
3. Escreva a primeira view em `edu/views.py`:

   ```python
   from django.http import HttpResponse


   def home(request):
       return HttpResponse('<h1>Matrículas</h1>')
   ```

   Montar HTML na mão dentro da view serve só para testar rápido. O
   caminho de verdade são os templates, no módulo 3.
4. Crie `edu/urls.py` com a rota da página inicial:

   ```python
   from django.urls import path

   from . import views

   urlpatterns = [
       path('', views.home, name='home'),
   ]
   ```

   O `name='home'` é o apelido da rota, que você usa depois nos
   links. O material chama isso de "namespace", o que confunde:
   namespace é outra coisa, um prefixo para agrupar os nomes de um
   app.
5. Conecte as rotas do app em `academico/urls.py`:

   ```python
   from django.contrib import admin
   from django.urls import include, path

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('', include('edu.urls')),
   ]
   ```

   Repare: rota fora de `urlpatterns`, ou import depois da lista,
   simplesmente não é lida.
6. Com o servidor rodando, atualize `http://127.0.0.1:8000/`.

**Resultado esperado:** o título "Matrículas" no lugar da tela do
foguete. Pronto: o ciclo rota → view → resposta está funcionando.

**Se der errado:**

- O PowerShell diz que `manage.py` não é reconhecido: faltou o
  `python` na frente — e estar na pasta do `manage.py`. Quem executa
  é o Python; o `manage.py` é o arquivo que ele roda.
- 404 na raiz, e a tela de erro lista `admin/` e `edu/`: a rota foi
  registrada com prefixo (`path('edu/', ...)`), então a página mora
  em `/edu/`. Para abrir na raiz, use `path('', include('edu.urls'))`.
  A própria tela de erro, com `DEBUG = True`, lista as rotas que o
  Django conhece. Leia essa lista antes de mexer no código.
- Código da view colado no terminal gera erro de PowerShell, porque
  terminal roda comando, não código do projeto. `def` e `return` vão
  em arquivo `.py`, aberto pelo Explorer. Confira a pasta, e não só
  o nome do arquivo.

### Módulo 3 Templates e arquivos estáticos

**Objetivo:** sair do HTML montado na mão, passar para template de
verdade e dar estilo à página com arquivos estáticos (CSS,
JavaScript, imagens).

**Arquivos:** `templates/edu/home.html` (novo), `static/` (novo),
`edu/views.py`, `academico/settings.py`. Conferência:
[`etapas/modulo-03/README.md`](etapas/modulo-03/README.md) e
[`etapas/modulo-03/codigo/`](etapas/modulo-03/codigo/); versão final
em [`projeto-final/templates/edu/home.html`](projeto-final/templates/edu/home.html).

**Passos:**

1. Crie as pastas `templates/edu/` e `static/` na raiz do projeto e
   configure os caminhos em `academico/settings.py`:

   ```python
   TEMPLATES = [
       {
           # ...
           'DIRS': [BASE_DIR / 'templates'],
           'APP_DIRS': True,
           # ...
       },
   ]

   STATIC_URL = '/static/'
   STATICFILES_DIRS = [BASE_DIR / 'static']
   ```

   Templates e estáticos na raiz são compartilhados por todos os
   apps. O que não pode é misturar dois desenhos sem saber qual
   arquivo está em uso. Com o mesmo nome em dois lugares, o Django
   usa o primeiro que encontra, e a sua edição no outro parece não
   salvar.
2. Crie `templates/edu/home.html` com HTML válido e em português:

   ```html
   <!DOCTYPE html>
   <html lang="pt-BR">
   <head>
       <meta charset="UTF-8">
       <meta name="viewport" content="width=device-width, initial-scale=1">
       <title>Sistema de Matrículas</title>
   </head>
   <body>
       <h1>Matrículas</h1>
       <h2>Boas-vindas ao site</h2>
       <table>
           <thead>
               <tr>
                   <th>Nome do aluno</th>
                   <th>Matrícula</th>
               </tr>
           </thead>
           <tbody>
               <tr>
                   <td>João Batista</td>
                   <td>123456</td>
               </tr>
           </tbody>
       </table>
   </body>
   </html>
   ```

   Correções em relação ao material: `lang="pt-BR"` (o curso usa
   `"en"`), sem a meta `X-UA-Compatible`, que era para o Internet
   Explorer, com `</html>` no fim e cabeçalho de tabela com `<th>`,
   que é o elemento certo para título de coluna.
3. Renderize o template na view, em `edu/views.py`:

   ```python
   from django.shortcuts import render


   def home(request):
       return render(request, 'edu/home.html')
   ```
4. Coloque os arquivos estáticos do material dentro de `static/`
   (`css/`, `img/`, `js/` e assim por diante). Dois cuidados:
   - arquivo HTML de página **não** mora em `static/`, mora em
     `templates/`. Não copie para dentro de `static/` o HTML que vem
     junto no pacote de estáticos;
   - não crie `static/static/`. Se, ao descompactar, nasceu uma pasta
     dentro da outra, mova o conteúdo um nível para cima. Pasta
     duplicada é a causa clássica do "o favicon não carrega".
5. **Não rode `collectstatic` agora.** Ele e o `STATIC_ROOT` são
   para produção (seção 4.12). Em desenvolvimento, o `runserver`
   serve os estáticos direto. Se você coletar agora, cria uma cópia
   e depois ninguém sabe qual das duas editar.
6. Ligue os estáticos no template: `{% load static %}` no topo do
   arquivo, antes de qualquer uso, e `{% static '...' %}` em cada
   referência:

   ```html
   {% load static %}
   <!DOCTYPE html>
   <html lang="pt-BR">
   <head>
       <link rel="icon" href="{% static 'img/core-img/favicon.ico' %}">
       <link rel="stylesheet" href="{% static 'css/site.css' %}">
   ```

   O material chama `{% %}` de "instrução Python no HTML". Não é
   Python, não: é a linguagem de template do Django.

**Resultado esperado:** a página inicial com o template e o estilo
aplicados, e o favicon na aba do navegador. No terminal do
`runserver`, linhas como `GET /static/css/... 200` confirmam cada
arquivo carregado. Se aparecer um `404` nessa linha, ele mostra
exatamente o caminho que não foi encontrado.

**Se der errado:**

- `TemplateDoesNotExist`: o template está fora do caminho procurado
  ou foi salvo como `.htm`, sem o "l". Confira
  `templates/edu/home.html` e o nome usado no `render`.
- O CSS não pinta ou o favicon não carrega: falta
  `{% load static %}` no topo, o caminho dentro de `{% static %}` não
  bate com a pasta real, ou nasceu a pasta duplicada
  `static/static/`. O log do runserver mostra o caminho procurado.
- `UnicodeDecodeError` em template com acento: o arquivo foi salvo
  sem UTF-8. Salve pelo VS Code conferindo a codificação no canto
  inferior direito, que deve ser UTF-8.


> No curso, templates podem aparecer dentro do app. Neste guia, templates ficam na raiz em `templates/`, para você achar tudo num lugar só. Se a tela do curso mostrar outro caminho, segue o caminho deste capítulo e confere o resultado esperado.


<!-- 04-modulo-4-partes-1-a-3.md -->

### Parte 4.1 Herança, partials, contexto e URLs nomeadas

O módulo 4 é o módulo grande do curso. Ele começa otimizando os
templates e segue por Admin, modelos e relacionamentos,
autenticação, busca, mensagens, paginação e formulários, até o
cadastro completo salvo no banco. Aqui, ele está dividido em partes
de 4.1 a 4.11, na ordem do material.

**Objetivo:** fazer os links pelo nome da rota, reaproveitar HTML
com herança e partials e mandar dados da view para o template, pelo
contexto.

**Arquivos:** `templates/base.html` (novo),
`templates/partials/_header.html` (novo), `templates/edu/home.html`,
`edu/views.py`, `edu/urls.py`. Conferência:
[`etapas/modulo-04-01/README.md`](etapas/modulo-04-01/README.md) e
[`etapas/modulo-04-01/codigo/`](etapas/modulo-04-01/codigo/); versão
final em [`projeto-final/templates/base.html`](projeto-final/templates/base.html)
e [`projeto-final/templates/partials/_header.html`](projeto-final/templates/partials/_header.html).

**Passos:**

1. No menu, nada de `href="index.html"` nem `href="#"`. Use a tag
   `url` com o nome da rota e aspas retas — o material traz aspas
   curvas, e elas quebram o template:

   ```html
   <li><a href="{% url 'home' %}">Início</a></li>
   ```
2. Crie `templates/base.html` com tudo que as páginas têm em comum:
   o `head` com os CSS, o cabeçalho, o rodapé, os scripts e, no meio,
   o bloco onde cada página entra:

   ```html
   {% load static %}
   <!DOCTYPE html>
   <html lang="pt-BR">
   <head>
       <meta charset="UTF-8">
       <title>{% block title %}Sistema de Matrículas{% endblock %}</title>
       <!-- CSS e favicon comuns -->
   </head>
   <body>
       {% include 'partials/_header.html' %}

       {% block content %}
       {% endblock %}

       <!-- rodapé e scripts comuns -->
   </body>
   </html>
   ```

   Aqui vai uma correção de rumo em relação à aula. No material, o
   `base.html` fica quase vazio e cada página inclui cabeçalho e
   rodapé dentro do bloco. O desenho que funciona bem quando o
   sistema cresce é o contrário, como acima: o que é comum mora no
   base, e a página filha só preenche o bloco. Do jeito da aula, cada
   página nova repete os mesmos includes.
3. Recorte o cabeçalho para `templates/partials/_header.html`. O
   sublinhado no nome indica que é um trecho reutilizável, não uma
   página. E repare: partial que usa arquivo estático começa com o
   próprio `{% load static %}`.
4. Transforme `templates/edu/home.html` em página filha:

   ```html
   {% extends 'base.html' %}

   {% block content %}
   <section>
       <div class="container">
           Conteúdo da página inicial
       </div>
   </section>
   {% endblock %}
   ```

   Para fixar o vocabulário: **herança** é `{% extends %}` com
   `{% block %}`; **partial** é `{% include %}` de um trecho. O
   material chama os dois de herança, mas são coisas diferentes, que
   se complementam.
5. Envie dados dinâmicos pelo contexto, o terceiro parâmetro do
   `render()`:

   ```python
   def home(request):
       dados = {'escola': 'IF Goiano', 'estado': 'Goiás'}
       return render(request, 'edu/home.html', dados)
   ```

   No template, `{{ escola }} - {{ estado }}` imprime os valores.
   Para vários itens, mande uma lista ou um dicionário e percorra com
   `{% for %}`. Em dicionário, `dados_dos_institutos.items` entrega
   cada par de chave e valor.

**Resultado esperado:** a página inicial com cabeçalho, menu e
rodapé vindos do base, o link do menu funcionando e os dados do
contexto impressos na página. Com isso, fecha o ciclo rota → view →
template com dados.

**Se der errado:** `NoReverseMatch` ao abrir a página geralmente é
`{% url %}` com um nome que não existe nas rotas, ou com aspas curvas
coladas do material. Confira o nome cadastrado em `edu/urls.py` e
troque as aspas por aspas retas.

### Parte 4.2 Admin, dados e página de detalhe

**Objetivo:** criar o primeiro model, cadastrar registros pelo
Admin, listar os dados na página inicial e abrir uma página de
detalhe para cada registro.

**Arquivos:** `edu/models.py`, `edu/admin.py`, `edu/views.py`,
`edu/urls.py`, `templates/edu/home.html`. Conferência:
[`etapas/modulo-04-02/README.md`](etapas/modulo-04-02/README.md) e
[`etapas/modulo-04-02/codigo/`](etapas/modulo-04-02/codigo/).

**Passos:**

1. Defina o model `Matricula` em `edu/models.py`, na forma inicial do
   curso (ele evolui nas partes 4.4 e 4.5):

   ```python
   from django.db import models


   class Matricula(models.Model):
       matricula = models.CharField('Matrícula', max_length=20, unique=True)
       nome_aluno = models.CharField('Nome do aluno', max_length=120)
       curso = models.CharField('Curso', max_length=120)
       data_matricula = models.DateField('Data da matrícula', auto_now_add=True)

       class Meta:
           verbose_name = 'Matrícula'
           verbose_name_plural = 'Matrículas'
           ordering = ('nome_aluno',)

       def __str__(self):
           return f'{self.matricula} - {self.nome_aluno}'
   ```

   O método `__str__` define como o objeto aparece nas listas e no
   Admin. Sem ele, o registro aparece como `Matricula object (1)`,
   que não diz nada para ninguém.
2. Gere e aplique a migration:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

   O `makemigrations` escreve a receita e o `migrate` cria a tabela
   (`edu_matricula`) no banco.
3. Registre o model no Admin, em `edu/admin.py`:

   ```python
   from django.contrib import admin

   from .models import Matricula


   admin.site.register(Matricula)
   ```
4. Crie o usuário administrador e teste o CRUD (criar, ler,
   atualizar, apagar) no painel:

   ```powershell
   python manage.py createsuperuser
   ```

   Informe nome de usuário, e-mail completo e senha. A senha que
   você digita não aparece na tela; é assim mesmo, não travou.
   Depois, com o servidor rodando, abra
   `http://127.0.0.1:8000/admin/`, cadastre uma matrícula em
   "+ Adicionar", salve, edite e apague uma de teste.
5. Liste os dados na página inicial. Em `edu/views.py`:

   ```python
   from .models import Matricula


   def home(request):
       matriculas = Matricula.objects.all()
       return render(request, 'edu/home.html', {'matriculas': matriculas})
   ```

   No template, proteja a lista com `{% if matriculas %}` e percorra
   com `{% for matricula in matriculas %}`, imprimindo
   `{{ matricula.nome_aluno }}`. Atenção aqui: o material fecha o
   `for` com `{% endif %}` por engano. O certo é `{% endfor %}`.
6. Crie a página de detalhe de cada matrícula. A rota vai em
   `edu/urls.py`. Repare que nome de rota é texto, entre aspas; o
   material escreve sem aspas, e isso quebra:

   ```python
   path('matriculas/<int:matricula_id>/', views.matricula_detalhe,
        name='matricula_detalhe'),
   ```

   A view vai em `edu/views.py`, com `get_object_or_404` para
   responder 404 quando o registro não existe, em vez de erro 500:

   ```python
   from django.shortcuts import get_object_or_404, render
   from django.utils import timezone


   def matricula_detalhe(request, matricula_id):
       matricula = get_object_or_404(Matricula, pk=matricula_id)
       dados = {'matricula': matricula, 'data_acesso': timezone.now()}
       return render(request, 'edu/matricula_detail.html', dados)
   ```

   No template da lista, o link leva o identificador:
   `<a href="{% url 'matricula_detalhe' matricula.id %}">`. Para a
   data formatada, use `{{ data_acesso|date:"d/m/Y H:i:s" }}`.
   Repare que minutos são `i`, e não `m` como no material: `H:m:s`
   imprime o mês no lugar dos minutos.

   Esta rota de detalhe da matrícula é o exercício desta parte. No
   projeto final, o detalhe passa a ser o do curso
   (`curso_detalhe`, parte 4.8), e esta rota sai.

**Resultado esperado:** o Admin com os blocos de autenticação e de
matrículas, o CRUD funcionando, a página inicial listando as
matrículas cadastradas e cada item abrindo a sua página de
detalhe.

**Se der errado:**

- O item salvo aparece como `Matricula object (1)`: falta o
  `__str__` do passo 1.
- `NoReverseMatch` em qualquer página: algum `{% url %}` ficou sem o
  identificador que a rota exige. Ou você passa o identificador, ou
  tira o link.
- O `makemigrations` responde "No changes detected": o model não foi
  salvo, o app está fora do `INSTALLED_APPS` ou o comando rodou fora
  da pasta do `manage.py`.

### Parte 4.3 Admin: colunas, busca, filtros e paginação

**Objetivo:** configurar a listagem do Admin com colunas, busca,
filtro e paginação.

**Arquivos:** `edu/admin.py`. Conferência:
[`etapas/modulo-04-03/README.md`](etapas/modulo-04-03/README.md) e
[`etapas/modulo-04-03/codigo/`](etapas/modulo-04-03/codigo/); versão
final em [`projeto-final/edu/admin.py`](projeto-final/edu/admin.py).

**Passos:**

1. Substitua o registro simples pela classe de configuração:

   ```python
   from django.contrib import admin

   from .models import Matricula


   @admin.register(Matricula)
   class AdminMatriculas(admin.ModelAdmin):
       list_display = ('id', 'matricula', 'nome_aluno')
       list_display_links = ('id', 'matricula')
       search_fields = ('nome_aluno', 'matricula')
       list_filter = ('curso',)
       list_per_page = 25
   ```

   O `list_display` escolhe as colunas, o `list_display_links` diz
   quais colunas viram link para o detalhe, o `search_fields` cria o
   campo de busca, o `list_filter` cria o filtro lateral e o
   `list_per_page` cuida da paginação. O decorador `@admin.register`
   é a forma atual de registrar e equivale a
   `admin.site.register(Matricula, AdminMatriculas)`.
2. Recarregue `http://127.0.0.1:8000/admin/` e confira a lista
   legível, a busca no topo e o filtro à direita. A paginação só
   aparece quando há mais itens do que o `list_per_page`. O material
   usa 2 por página para testar, mas no uso real isso é pouco; por
   isso, 25 acima.

**Resultado esperado:** listagem do Admin com colunas nomeadas, busca
funcionando e filtro por curso.

**Se der errado:** `search_fields = ('nome_aluno')`, sem vírgula,
não é tupla: é só o texto entre parênteses, e a busca quebra ou se
comporta mal. Tupla de um item só precisa da vírgula:
`('nome_aluno',)`. E o nome de campo em qualquer dessas listas
precisa ser exatamente o nome do campo no model, senão o Django
levanta `FieldError` ao subir.


<!-- 05-modulo-4-partes-4-a-7.md -->

### Parte 4.4 App comum, model Aluno e relacionamentos

**Objetivo:** criar o app `comum`, com o model `Aluno` ligado ao
usuário do Django, e relacionar `Matricula` com `Aluno`.

**Arquivos:** `comum/models.py`, `comum/admin.py`, `edu/models.py`,
`edu/admin.py`, `academico/settings.py`. Conferência:
[`etapas/modulo-04-04/README.md`](etapas/modulo-04-04/README.md) e
[`etapas/modulo-04-04/codigo/`](etapas/modulo-04-04/codigo/); versão
final em [`projeto-final/comum/models.py`](projeto-final/comum/models.py).

**Passos:**

1. Crie o app e registre em `INSTALLED_APPS`, ao lado de `'edu'`:

   ```powershell
   python manage.py startapp comum
   ```

   O material chama o app de "curso" em um trecho e de "comum" no
   resto. O nome certo aqui é `comum`.
2. Defina `Aluno` em `comum/models.py`. A ideia aqui é simples: nome
   e e-mail já existem no usuário do Django (`auth_user`), então
   `Aluno` não repete esses campos. Ele aponta para o usuário, numa
   relação de um para um, e guarda só o que é específico do aluno:

   ```python
   from django.contrib.auth.models import User
   from django.db import models


   class Aluno(models.Model):
       SEXO_CHOICES = [
           ('Masculino', 'Masculino'),
           ('Feminino', 'Feminino'),
           ('Outro', 'Outro'),
       ]

       user = models.OneToOneField(
           User, on_delete=models.CASCADE, related_name='aluno')
       data_nascimento = models.DateField(
           'Data de nascimento', null=True, blank=True)
       sexo = models.CharField(
           'Sexo', choices=SEXO_CHOICES, max_length=30,
           null=True, blank=True)
       telefone = models.CharField(
           'Telefone', max_length=15, null=True, blank=True)

       class Meta:
           verbose_name = 'Aluno'
           verbose_name_plural = 'Alunos'
           ordering = ('user__first_name',)

       def __str__(self):
           return f'{self.user.first_name} {self.user.last_name}'
   ```

   Correções importantes: campo opcional de verdade usa
   `null=True, blank=True` juntos. O `null` libera o banco e o
   `blank` libera o formulário; só `null=True` deixa o Admin
   exigindo o campo. A notação `modelo__campo`, com dois
   sublinhados, atravessa o relacionamento, como em
   `ordering = ('user__first_name',)`. E o `related_name='aluno'`
   cria o caminho de volta, `request.user.aluno`, que a dashboard usa
   depois.
3. Registre `Aluno` no Admin (`comum/admin.py`), com busca atravessando
   o relacionamento:
   `search_fields = ('user__username', 'user__first_name',
   'user__last_name')`.
4. Agora relacione a matrícula ao aluno. Em `edu/models.py`, tire o
   campo `nome_aluno` e adicione a chave estrangeira — um aluno pode
   ter várias matrículas:

   ```python
   aluno = models.ForeignKey(
       'comum.Aluno', verbose_name='Aluno',
       related_name='matriculas', on_delete=models.CASCADE)
   ```

   O `related_name='matriculas'` é o caminho de volta: a partir de
   um aluno, `aluno.matriculas.all()` lista as matrículas dele. O
   material usa um nome que não diz o que volta e mostra o acesso
   pela classe, o que está errado. Relação reversa se acessa pela
   instância, ou seja, por um aluno concreto. Ajuste também o Admin
   de matrículas, trocando `nome_aluno` por `aluno`, e o `__str__` e
   a ordenação do model.
5. Antes de migrar, apague as matrículas de teste pelo Admin. Depois:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

**Resultado esperado:** as tabelas `comum_aluno` e `edu_matricula`
relacionadas, com `user_id` apontando para `auth_user` e `aluno_id`
apontando para `comum_aluno`. E o Admin de alunos funcionando, com
busca por nome.

**Se der errado:** ao rodar `makemigrations`, o Django pergunta qual
valor padrão usar nas linhas que já existem. O material manda
informar texto vazio para um campo de chave estrangeira, o que não
faz sentido: `aluno_id` espera o identificador de um aluno que
existe. Em estudo, o caminho limpo é o do passo 5: apague os
registros de teste antes de migrar, e a pergunta nem aparece. Sobre
as opções de `on_delete`: `CASCADE` apaga junto, `PROTECT` impede
apagar quem tem relação, `SET_NULL` anula a referência (e exige
`null=True`), `SET_DEFAULT` usa um padrão e `DO_NOTHING` não faz
nada, o que pode gerar erro de integridade.

### Parte 4.5 Model Curso, filtros e mídia (upload)

**Objetivo:** transformar o curso em tabela própria (`Curso`),
filtrar e ordenar a listagem e trabalhar com upload de arquivo e de
foto, que é a mídia.

**Arquivos:** `edu/models.py`, `edu/admin.py`, `edu/views.py`,
`comum/models.py`, `academico/settings.py`, `academico/urls.py`.
Conferência:
[`etapas/modulo-04-05/README.md`](etapas/modulo-04-05/README.md) e
[`etapas/modulo-04-05/codigo/`](etapas/modulo-04-05/codigo/); versão
final em [`projeto-final/edu/models.py`](projeto-final/edu/models.py).

**Passos:**

1. Crie o model `Curso` em `edu/models.py`. Os campos essenciais:

   ```python
   from decimal import Decimal

   from django.core.validators import MaxValueValidator, MinValueValidator
   from django.db import models


   class Curso(models.Model):
       PERIODICIDADE_CHOICES = [(1, 'Anual'), (2, 'Semestral'), (3, 'Livre')]
       TIPO_HORA_AULA_CHOICES = [(45, '45 min'), (60, '60 min')]

       codigo = models.CharField(
           'Código do curso', max_length=10, unique=True,
           help_text='Código usado para composição de turmas e matrículas')
       descricao = models.CharField(
           'Descrição', max_length=500, null=True, blank=True)
       ativo = models.BooleanField('Ativo', default=True)
       ppc = models.FileField('PPC', upload_to='ppc/', null=True, blank=True)
       ch_total = models.PositiveIntegerField(
           'Carga horária total', null=True, blank=True)
       tipo_hora_aula = models.PositiveIntegerField(
           'Tipo de hora-aula', choices=TIPO_HORA_AULA_CHOICES,
           null=True, blank=True)
       periodicidade = models.PositiveIntegerField(
           'Periodicidade', choices=PERIODICIDADE_CHOICES,
           null=True, blank=True)
       media_aprovacao = models.DecimalField(
           'Média para aprovação', max_digits=5, decimal_places=2,
           null=True, blank=True, help_text='Valor entre 0 e 10.',
           validators=[MinValueValidator(Decimal(0)),
                       MaxValueValidator(Decimal(10))])
       conteudo = models.TextField('Conteúdo', null=True, blank=True)

       class Meta:
           verbose_name = 'Curso'
           verbose_name_plural = 'Cursos'
           ordering = ('codigo',)

       def __str__(self):
           return f'{self.codigo} - {self.descricao}'
   ```

   O que há de novo aqui: `unique` impede código repetido,
   `help_text` é o texto de ajuda que aparece sob o campo no Admin,
   `FileField` é upload de arquivo, `DecimalField` é número decimal
   de precisão fixa, com validadores de faixa, e `choices` limita os
   valores aceitos. Correção importante: upload **não** vai para
   `static/`, como manda o material. Arquivo enviado por usuário é
   mídia e vai para `ppc/`, dentro da pasta de mídia.
2. Troque o campo `curso` texto da matrícula por chave estrangeira:

   ```python
   curso = models.ForeignKey(
       Curso, verbose_name='Curso',
       related_name='matriculas', on_delete=models.CASCADE)
   ```

   Limpe as matrículas de teste e migre, com `makemigrations` e
   `migrate`.
3. Registre `Curso` no Admin com `list_editable = ('ativo',)`. Assim
   você liga e desliga o curso direto na listagem. Repare que campo
   em `list_editable` não pode estar em `list_display_links`. Corrija
   também o `search_fields` do Admin de matrículas, que o material
   mantém com `nome_aluno`, um campo que não existe mais:
   `('aluno__user__first_name', 'matricula')`.
4. Liste só cursos ativos, ordenados, na página inicial:

   ```python
   cursos = Curso.objects.filter(ativo=True).order_by('codigo')
   ```

   O `filter` seleciona, o `order_by` ordena e `-codigo` inverte a
   ordem. Cuidado com o link do material, que aponta o curso para a
   rota de detalhe da matrícula: identificador de curso em rota de
   matrícula abre o registro errado ou dá 404. O curso ganha a rota
   própria dele na parte 4.8.
5. Adicione a foto do aluno em `comum/models.py`:

   ```python
   foto_aluno = models.ImageField(
       'Foto do aluno', upload_to='fotos/%Y/%m/%d/', blank=True)
   ```

   O `ImageField` exige a biblioteca Pillow, que você já instalou na
   seção 4.6. Configure a mídia em `academico/settings.py`, separada
   dos estáticos:

   ```python
   MEDIA_ROOT = BASE_DIR / 'media'
   MEDIA_URL = '/media/'
   ```

   E, em `academico/urls.py`, sirva a mídia só em desenvolvimento:

   ```python
   from django.conf import settings
   from django.conf.urls.static import static

   urlpatterns = [
       path('admin/', admin.site.urls),
       path('', include('edu.urls')),
   ] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   ```

   Migre, suba o servidor, envie uma foto pelo Admin e mostre no
   template com uma verificação, caindo para uma imagem padrão quando
   não houver foto. Repare que o banco guarda o caminho do arquivo,
   não a imagem. E adicione `media/` ao `.gitignore`: upload de
   usuário não vai para o Git.
6. Popule cursos de exemplo para testar a listagem:

   ```powershell
   python manage.py criar_cursos_exemplo
   ```

   O comando está comentado em
   [`projeto-final/edu/management/commands/criar_cursos_exemplo.py`](projeto-final/edu/management/commands/criar_cursos_exemplo.py).
   Para usar no projeto que você está construindo etapa a etapa,
   copie a pasta `management/` da etapa ou do projeto final para
   dentro do app `edu`.

**Resultado esperado:** cursos cadastrados pelo Admin, a página
inicial listando só os ativos, em ordem de código, o curso podendo
ser ligado e desligado na listagem do Admin e a foto do aluno
aparecendo a partir da pasta de mídia.

**Se der errado:** a foto foi enviada, mas não aparece na página. Se
der errado assim, geralmente é `MEDIA_URL`/`MEDIA_ROOT` não
configurados, a linha `static()` faltando em `urls.py`, ou o
template imprimindo o campo sem `.url`
(`{{ aluno.foto_aluno.url }}`). Em produção, quem serve `media/` é o
servidor web; o `static()` acima só funciona com `DEBUG = True`.

### Parte 4.6 Rotas e telas de cadastro, login e dashboard

**Objetivo:** criar as rotas e as telas de cadastro, login, logout e
dashboard fora do Admin. A autenticação de verdade vem nas próximas
partes; aqui, você só prepara o terreno.

**Arquivos:** `comum/urls.py` (novo), `comum/views.py`,
`academico/urls.py`, `templates/comum/login.html`,
`templates/comum/cadastro.html`, `templates/comum/dashboard.html`,
`templates/partials/_header.html`. Conferência:
[`etapas/modulo-04-06/README.md`](etapas/modulo-04-06/README.md) e
[`etapas/modulo-04-06/codigo/`](etapas/modulo-04-06/codigo/).

**Passos:**

1. Crie `comum/urls.py` com as rotas do app, todas com barra no fim.
   O material escreve sem barra e ainda esquece o import do `path`:

   ```python
   from django.urls import path

   from . import views

   urlpatterns = [
       path('cadastro/', views.cadastrar, name='cadastro'),
       path('login/', views.entrar, name='login'),
       path('logout/', views.sair, name='logout'),
       path('dashboard/', views.dashboard, name='dashboard'),
   ]
   ```

   E inclua em `academico/urls.py`:
   `path('comum/', include('comum.urls'))`. Com isso, as páginas
   ficam em `/comum/cadastro/`, `/comum/login/` e assim por diante.
2. Dê às views os nomes `cadastrar`, `entrar` e `sair`, e não
   `cadastro`, `login` e `logout`. Chamar a view de `login` bate de
   frente com a função `login` de `django.contrib.auth`, que você
   importa na parte 4.8: uma sobrescreve a outra. É o erro clássico
   desta parte, e o material não avisa.
3. Crie os três templates em `templates/comum/`, estendendo
   `base.html`. Comece com um título em cada um, só para conferir se
   a rota abre, e crie as views correspondentes em `comum/views.py`,
   renderizando cada template. A view `sair` fica provisória até a
   parte 4.8.
4. Adicione Cadastro e Login ao menu em
   `templates/partials/_header.html`, com `{% url 'cadastro' %}` e
   `{% url 'login' %}`.
5. Monte o formulário de login já do jeito correto:

   ```html
   <form action="{% url 'login' %}" method="post">
       {% csrf_token %}
       <label for="email">E-mail</label>
       <input type="email" name="email" id="email" required>
       <label for="senha">Senha</label>
       <input type="password" name="senha" id="senha" required>
       <button type="submit">Entrar</button>
   </form>
   <a href="{% url 'cadastro' %}">Ainda não tem conta? Cadastre-se</a>
   ```

   Correções em relação ao HTML do material: sem `method="post"`, o
   formulário envia por GET e a senha vai parar na URL, no histórico
   e no log do servidor. Sem `{% csrf_token %}`, o POST volta 403. E
   o botão "Ainda não tem conta?" não precisa de JavaScript: um link
   comum faz o mesmo.

**Resultado esperado:** o menu com Início, Cadastro e Login, e as
três páginas abrindo em `/comum/cadastro/`, `/comum/login/` e
`/comum/dashboard/`, ainda sem autenticar ninguém.

**Se der errado:** 404 em `/comum/login/` geralmente é a inclusão
`path('comum/', include('comum.urls'))` faltando em
`academico/urls.py`, ou a rota cadastrada sem a barra final sendo
acessada com barra.

### Parte 4.7 Requisições GET, POST e token CSRF

**Objetivo:** entender a diferença entre GET e POST e para que serve
o token CSRF, recebendo o formulário de login na view.

**Arquivos:** `templates/comum/login.html`, `comum/views.py`.
Conferência:
[`etapas/modulo-04-07/README.md`](etapas/modulo-04-07/README.md) e
[`etapas/modulo-04-07/codigo/`](etapas/modulo-04-07/codigo/).

**A ideia:** o GET coloca os dados na URL e serve para ler: buscar,
filtrar, paginar. A URL pode ser salva e compartilhada. O POST envia
os dados no corpo da requisição, fora da URL, e serve para criar ou
mudar algo: login, cadastro, matrícula. Na prática, a regra é esta:
se a ação muda algo no sistema, é POST; se só lê, é GET. E senha
nunca vai por GET, porque a URL fica no histórico, no log e em
qualquer captura de tela.

**Passos:**

1. Confira o formulário de login com `method="post"` e
   `{% csrf_token %}` (passo 5 da parte 4.6). O material primeiro
   mostra a tag sem aspas no nome da rota (`{% url login %}`), e isso
   quebra: nome de rota em `{% url %}` é texto, com aspas. Ele também
   deixa o envio dar erro 403 de propósito, para ensinar o CSRF. O
   Django recusa POST sem token porque outro site poderia forjar um
   envio usando a sessão de quem está logado. O `{% csrf_token %}`
   gera um campo escondido que o servidor confere. Todo formulário
   POST no Django leva esse token, sem exceção.
2. Trate os dois métodos na view, em `comum/views.py`:

   ```python
   from django.shortcuts import redirect, render


   def entrar(request):
       if request.method == 'POST':
           email = request.POST.get('email')
           # A autenticação entra na parte 4.8.
           return redirect('home')
       return render(request, 'comum/login.html')
   ```

   Correções: use `request.POST.get('email')` em vez de
   `request.POST['email']`, que levanta erro se o campo não vier. E
   **nunca imprima a senha no terminal**, nem para testar. O material
   manda imprimir e-mail e senha para conferir, mas senha em log é
   vazamento: em sistema real, isso fica gravado. Para saber se o
   envio chegou, basta o redirecionamento acontecer.
3. Repare no padrão: depois do POST, vem um `redirect` para outra
   página. É o padrão Post/Redirect/Get. Ele evita que atualizar a
   página reenvie o formulário.

**Resultado esperado:** ao enviar o formulário de login, você é
redirecionado para a página inicial, sem erro 403 e sem a senha
aparecer na URL ou no terminal.

**Se der errado:** erro 403 ao enviar geralmente é o
`{% csrf_token %}` faltando ou fora do `<form>`. E senha visível na
barra de endereços quer dizer formulário sem `method="post"`.


> O curso tem telas chamadas `perfil` e `confirma_cadastro`. Neste guia, esse caminho foi reorganizado para cadastro, login e dashboard com nomes claros. Não procure a tela antiga pelo nome; siga a rota nomeada deste capítulo e confira o resultado esperado.


<!-- 06-modulo-4-partes-8-a-11.md -->

### Parte 4.8 Autenticação, dashboard, matrícula e desmatrícula

**Objetivo:** login por e-mail com sessão, menu que muda conforme a
sessão, dashboard protegida, página do curso, matrícula e
desmatrícula. É o sistema funcionando de ponta a ponta.

**Arquivos:** `comum/views.py`, `edu/views.py`, `edu/urls.py`,
`edu/models.py`, `templates/partials/_header.html`,
`templates/comum/dashboard.html`, `templates/edu/curso_detail.html`
(novo), `templates/edu/matricular.html` (novo). Conferência:
[`etapas/modulo-04-08/README.md`](etapas/modulo-04-08/README.md) e
[`etapas/modulo-04-08/codigo/`](etapas/modulo-04-08/codigo/); versão
final em [`projeto-final/comum/views.py`](projeto-final/comum/views.py)
e [`projeto-final/edu/views.py`](projeto-final/edu/views.py).

**Passos:**

1. **Login por e-mail.** O Django autentica por nome de usuário e
   senha, mas a tela pede e-mail. Então a view primeiro traduz o
   e-mail para o usuário, e só depois autentica:

   ```python
   from django.contrib import auth, messages
   from django.contrib.auth.models import User
   from django.shortcuts import redirect, render


   def entrar(request):
       if request.user.is_authenticated:
           return redirect('dashboard')
       if request.method == 'POST':
           email = request.POST.get('email')
           senha = request.POST.get('senha')
           usuario = User.objects.filter(email=email).first()
           if usuario is not None:
               user = auth.authenticate(
                   request, username=usuario.username, password=senha)
               if user is not None:
                   auth.login(request, user)
                   return redirect('dashboard')
           messages.error(request, 'E-mail ou senha inválidos.')
           return redirect('login')
       return render(request, 'comum/login.html')
   ```

   Correções: o `filter(...).first()` substitui a sequência do
   material, que faz duas consultas e quebra se houver dois usuários
   com o mesmo e-mail — repare que e-mail não é único no
   `auth_user`. Mensagem de falha por `print` no terminal não chega
   a quem está usando a tela; o jeito certo é o framework de
   mensagens (`messages.error`), exibido no template (parte 4.9). E
   não diga se foi o e-mail ou a senha que errou. Dizer "e-mail não
   cadastrado" entrega a qualquer pessoa quais e-mails têm conta no
   sistema.
2. **Menu conforme a sessão e logout.** Em `_header.html`, o
   `{% if user.is_authenticated %}` mostra Dashboard, o nome da
   pessoa e o botão de sair; senão, mostra Cadastro e Login. O
   material escreve uma vez `user.authenticated`, sem o `is_`. No
   template, isso falha em silêncio e o menu nunca muda. E repare: o
   sair é formulário POST, não link:

   ```html
   <form action="{% url 'logout' %}" method="post">
       {% csrf_token %}
       <button type="submit">Sair</button>
   </form>
   ```

   ```python
   def sair(request):
       if request.method == 'POST':
           auth.logout(request)
       return redirect('home')
   ```

   Logout por link GET é desencorajado nas versões atuais: um site
   de fora poderia deslogar a pessoa com uma imagem apontando para o
   endereço de logout. A view pronta `LogoutView` do Django, aliás,
   só aceita POST.
3. **Dashboard protegida.** Use o decorador `@login_required`, que
   manda para o login guardando o destino, e trate o caso de quem
   está logado, mas não é aluno — como o administrador:

   ```python
   from django.contrib.auth.decorators import login_required

   from edu.models import Matricula


   @login_required(login_url='login')
   def dashboard(request):
       aluno = getattr(request.user, 'aluno', None)
       if aluno is None:
           messages.warning(request, 'Este usuário não é um aluno.')
           return redirect('home')
       matriculas = (Matricula.objects
                     .filter(aluno=aluno)
                     .select_related('curso')
                     .order_by('-data_matricula'))
       return render(request, 'comum/dashboard.html',
                     {'matriculas': matriculas})
   ```

   O material primeiro renderiza um caminho de template que não
   existe e depois corrige. Confira sempre o caminho real:
   `comum/dashboard.html`.
4. **Página do curso.** Substitua a rota de detalhe da matrícula
   (parte 4.2) pela do curso, em `edu/urls.py`:

   ```python
   path('cursos/<int:curso_id>/', views.curso_detalhe, name='curso_detalhe'),
   path('cursos/<int:curso_id>/matricular/', views.matricular,
        name='matricular'),
   path('cursos/<int:curso_id>/desmatricular/', views.desmatricular,
        name='desmatricular'),
   ```

   A view `curso_detalhe` calcula a situação da pessoa e entrega ao
   template dois booleanos com nome claro, `pode_matricular` e
   `ja_matriculado`, em vez da variável de estados numerados do
   material (0, 1, 2, 3), que é difícil de ler e de manter. Para
   mostrar a periodicidade, use
   `{{ curso.get_periodicidade_display }}`, que o Django gera a
   partir do `choices`, em vez de comparar na mão com 1, 2 e 3. E
   datas no formato brasileiro: `d/m/Y`.
5. **Matricular.** A página `edu/matricular.html` confirma a
   matrícula, com observação e aceite, como na aula, e envia por
   POST. A view cria o registro e redireciona para a dashboard com
   mensagem de sucesso. Correções importantes:
   - o nome da rota é `dashboard`. O material grafa errado em um
     trecho, e o erro aparece justamente depois de salvar;
   - `Matricula.objects.create(...)` já salva. Um `.save()` logo em
     seguida é redundante;
   - nada pode deixar a pessoa se matricular duas vezes no mesmo
     curso. A trava fica no banco, com uma restrição de unicidade na
     `Meta` de `Matricula`:

     ```python
     class Meta:
         constraints = [
             models.UniqueConstraint(
                 fields=['aluno', 'curso'],
                 name='matricula_unica_por_aluno_curso'),
         ]
     ```

     E a view usa `get_or_create`, ou trata o caso de quem já está
     matriculado com uma mensagem, sem erro 500. Número de matrícula
     gerado a partir de ano e identificadores, como no material, pode
     colidir. Em sistema real, número oficial vem de uma sequência
     controlada, com `unique=True`.
6. **Desmatricular.** Ação que apaga ou cancela registro é POST com
   confirmação, nunca link GET. Qualquer visita ao endereço,
   inclusive a pré-busca do navegador, apagaria o registro. A view
   exige login, confere que a matrícula é do aluno logado e só então
   cancela, redirecionando com mensagem. O próprio material
   reconhece que o desenho mais adequado guarda histórico —
   desativar, em vez de apagar. Em sistema institucional, é o que se
   faz.

**Resultado esperado:** o login com e-mail e senha levando à
dashboard, o menu mudando conforme a sessão, a página do curso
mostrando a situação certa para quem está deslogado, para o aluno
sem matrícula e para o aluno matriculado, a matrícula aparecendo na
dashboard e a desmatrícula removendo o vínculo. Tudo com mensagens
de retorno.

**Se der errado:**

- O login sempre falha, mesmo com as credenciais certas: confira se
  o usuário tem e-mail cadastrado igual ao digitado e se a senha foi
  definida com hash — usuário criado pelo Admin, pelo
  `createsuperuser` ou pelo cadastro da parte 4.11. Senha gravada em
  texto puro não autentica.
- Erro ao acessar `request.user.aluno` logado como administrador:
  administrador não é aluno. Trate com `getattr`, como no passo 3.
- O menu não muda depois do login: confira o
  `user.is_authenticated` no template, com o `is_`.

### Parte 4.9 Busca, mensagens e paginação

**Objetivo:** busca de cursos por GET, mensagens de sucesso e de
erro para a pessoa — não para o terminal — e paginação ordenada da
listagem.

**Arquivos:** `edu/views.py`, `edu/urls.py`,
`templates/edu/buscar.html` (novo),
`templates/partials/_alertas.html` (novo), `templates/base.html`,
`templates/edu/home.html`, `academico/settings.py`. Conferência:
[`etapas/modulo-04-09/README.md`](etapas/modulo-04-09/README.md) e
[`etapas/modulo-04-09/codigo/`](etapas/modulo-04-09/codigo/); versão
final em [`projeto-final/templates/partials/_alertas.html`](projeto-final/templates/partials/_alertas.html).

**Passos:**

1. **Busca.** O campo de busca do cabeçalho envia por GET, então o
   termo vai na URL (`/buscar/?busca=engenharia`) e a página de
   resultado pode ser salva e compartilhada. A rota nova vai em
   `edu/urls.py`: `path('buscar/', views.buscar, name='buscar')`.
   View:

   ```python
   def buscar(request):
       cursos = Curso.objects.filter(ativo=True).order_by('codigo')
       termo = request.GET.get('busca')
       if termo:
           cursos = cursos.filter(descricao__icontains=termo)
       return render(request, 'edu/buscar.html', {'cursos': cursos})
   ```

   O `descricao__icontains` significa "contém, sem diferenciar
   maiúsculas de minúsculas". Correções: o material testa a própria
   função em vez do termo, o que é sempre verdadeiro, e imprime o
   termo e a lista no terminal — resto de depuração, que não vai para
   produção. Busca vazia lista todos os cursos ativos, sempre do
   mesmo jeito. Para buscar também pelo código, combine com `Q`:
   `filter(Q(descricao__icontains=termo) | Q(codigo__icontains=termo))`.
2. **Mensagens.** O framework de mensagens já vem instalado. Ligue
   os níveis às classes visuais em `academico/settings.py`:

   ```python
   from django.contrib.messages import constants as messages

   MESSAGE_TAGS = {
       messages.ERROR: 'danger',
       messages.SUCCESS: 'success',
   }
   ```

   Crie `templates/partials/_alertas.html`:

   ```html
   {% if messages %}
       {% for message in messages %}
           <div class="alert alert-{{ message.tags }}" role="alert">
               {{ message }}
           </div>
       {% endfor %}
   {% endif %}
   ```

   Inclua o partial uma única vez no `base.html`, para valer em todas
   as páginas. Nas views, troque cada `print` de retorno por
   `messages.success(request, '...')` ou
   `messages.error(request, '...')`. A mensagem sobrevive ao
   redirecionamento e aparece uma vez só, que é exatamente o padrão
   Post/Redirect/Get.
3. **Paginação.** Na view da página inicial:

   ```python
   from django.core.paginator import Paginator


   def home(request):
       cursos = Curso.objects.filter(ativo=True).order_by('codigo')
       paginator = Paginator(cursos, 3)
       pagina = request.GET.get('page')
       cursos_por_pagina = paginator.get_page(pagina)
       return render(request, 'edu/home.html',
                     {'cursos': cursos_por_pagina})
   ```

   O `get_page` trata página inválida ou fora do intervalo devolvendo
   a primeira ou a última, sem erro. **Ordene antes de paginar.** Sem
   `order_by`, a ordem entre as páginas não é garantida: um item pode
   repetir ou sumir quando você troca de página, e o Django avisa
   isso no terminal. No template, a navegação usa
   `cursos.has_other_pages`, `has_previous`,
   `previous_page_number`, `paginator.page_range`, `number`,
   `has_next` e `next_page_number`, com links `?page=N`. Em listas
   grandes, o `paginator.get_elided_page_range` resume os números com
   reticências. Repita o mesmo na dashboard, como o material propõe
   de exercício.

**Resultado esperado:** a busca retornando só os cursos que casam
com o termo, o alerta aparecendo depois de login errado, matrícula e
desmatrícula, e a página inicial paginada, com a navegação
funcionando.

**Se der errado:** se a busca retorna tudo sempre, geralmente é o
teste do termo errado (passo 1). Se a mensagem não aparece, o
partial não foi incluído no `base.html` ou o `messages` não foi
importado na view. E item repetido entre páginas é paginação sem
ordenação.

### Parte 4.10 Django Forms e validação

**Objetivo:** definir o formulário com uma classe `Form`, usar o
tipo certo em cada campo e validar no servidor, com o erro aparecendo
no próprio campo.

**Arquivos:** `comum/forms.py` (novo), `comum/validations.py` (novo),
`comum/views.py`, `templates/comum/cadastro.html`. Conferência:
[`etapas/modulo-04-10/README.md`](etapas/modulo-04-10/README.md) e
[`etapas/modulo-04-10/codigo/`](etapas/modulo-04-10/codigo/); versão
final em [`projeto-final/comum/forms.py`](projeto-final/comum/forms.py)
e [`projeto-final/comum/validations.py`](projeto-final/comum/validations.py).

**Passos:**

1. Crie `comum/forms.py`. Assim como uma classe model vira tabela,
   uma classe form vira formulário, já com validação embutida. Use o
   **tipo certo de cada campo**: ele já valida o formato e gera o
   controle adequado na tela. O material declara tudo como texto,
   inclusive data e sexo:

   ```python
   from django import forms


   class AlunoForm(forms.Form):
       data_nascimento = forms.DateField(
           label='Data de nascimento',
           widget=forms.DateInput(attrs={'type': 'date'}))
       sexo = forms.ChoiceField(
           label='Sexo',
           choices=[('Masculino', 'Masculino'),
                    ('Feminino', 'Feminino'),
                    ('Outro', 'Outro')])
       telefone = forms.CharField(max_length=15, label='Telefone')
   ```

   Repare no descompasso do material: ele inclui no formulário campos
   que não existem no model `Aluno` (RG, UF, data de expedição), e o
   template de confirmação tenta mostrar nome e e-mail que não estão
   no form. Eles saem vazios, sem erro nenhum, porque o template do
   Django falha em silêncio. É esse descompasso que motiva o
   ModelForm da parte 4.11.
2. Mostre e receba o formulário. A view de cadastro cria o form
   vazio no GET e o form preenchido no POST, na **mesma view**. Esse
   é o desenho mais comum, em vez de uma rota separada só para
   confirmar:

   ```python
   def cadastrar(request):
       if request.method == 'POST':
           form = AlunoForm(request.POST)
           if form.is_valid():
               dados = form.cleaned_data
               # O salvamento completo entra na parte 4.11.
               return redirect('login')
       else:
           form = AlunoForm()
       return render(request, 'comum/cadastro.html', {'form': form})
   ```

   No template, renderize campo a campo, com rótulo e erros. Dentro
   do laço de erros, imprima `{{ error }}`, e não
   `{{ field.errors }}` de novo, como faz o material, que repete a
   lista inteira a cada erro. Se o envio for inválido, o mesmo form
   volta preenchido, com os erros marcados.
3. Valide campo a campo e também o conjunto. O `clean_telefone()`
   valida um campo e levanta `forms.ValidationError` se reprovar. O
   `clean()` valida o conjunto e usa
   `self.add_error('campo', 'mensagem')`. Separar as regras em
   `comum/validations.py` é uma boa organização, como faz o material.
   Correções:
   - importe pelo nome (`from .validations import
     possui_apenas_numeros`). O `import *` importa tudo sem dizer o
     quê;
   - teste de dicionário de erros é `if lista_de_erros:`. Comparar
     com `is not None` é sempre verdadeiro, porque dicionário vazio
     não é `None`;
   - **a validação precisa sobreviver a campo vazio.** Conferir os
     caracteres de um valor que veio `None`, ou comparar `None` com
     uma data, levanta erro em vez de mostrar a mensagem. Confira
     antes: `if telefone and any(...)`;
   - telefone só com dígitos reprova o formato que a pessoa digita de
     verdade, com parênteses, espaço e traço. Limpe a pontuação antes
     de validar e guarde o valor limpo;
   - com `DateField` de verdade, `cleaned_data['data_nascimento']` já
     é um objeto de data, e a comparação com a data de hoje funciona.
     Com campo de texto, comparar texto com data quebra. É o preço de
     tratar data como texto.

**Resultado esperado:** o formulário de cadastro renderizado a
partir da classe, o envio inválido voltando com os erros marcados em
cada campo e o envio válido entregando os dados limpos em
`cleaned_data`.

**Se der errado:** erro 500 ao enviar campo vazio geralmente é
validação que não trata valor ausente (passo 3). E campo que não
aparece na tela é o template apontando para um nome que não existe
no form.

### Parte 4.11 ModelForms e salvando o cadastro

**Objetivo:** gerar os formulários a partir dos models, validar CPF,
e-mail e senha, e salvar usuário e aluno de forma segura e
completa.

**Arquivos:** `comum/forms.py`, `comum/validations.py`,
`comum/views.py`, `templates/comum/cadastro.html`. Conferência:
[`etapas/modulo-04-11/README.md`](etapas/modulo-04-11/README.md) e
[`etapas/modulo-04-11/codigo/`](etapas/modulo-04-11/codigo/); versão
final em [`projeto-final/comum/forms.py`](projeto-final/comum/forms.py)
e [`projeto-final/comum/views.py`](projeto-final/comum/views.py).

**Passos:**

1. Transforme `AlunoForm` em ModelForm, declarando os campos
   **explicitamente**:

   ```python
   from django import forms

   from .models import Aluno


   class AlunoForm(forms.ModelForm):
       class Meta:
           model = Aluno
           fields = ['data_nascimento', 'sexo', 'telefone']
           labels = {
               'data_nascimento': 'Data de nascimento',
               'sexo': 'Sexo',
               'telefone': 'Telefone',
           }
           widgets = {
               'data_nascimento': forms.DateInput(attrs={'type': 'date'}),
           }
   ```

   O `fields = '__all__'` com `exclude` funciona, mas é uma
   armadilha: campo novo no model entra no formulário sozinho,
   inclusive campo que quem se cadastra não deveria poder editar. O
   widget de data do material não existe sem biblioteca de fora; o
   controle nativo é o `DateInput` com `type: date`. Como o form
   nasce do model, tipo, tamanho e opções vêm dele, sem você repetir
   as definições. E atenção à palavra-chave: é
   `class AlunoForm(...)`. O material escreve `def` em um trecho, e
   isso quebra ao importar.
2. Crie o form do usuário, usando o nome de usuário como CPF, com um
   campo extra de confirmação de senha fora da `Meta`. Afinal,
   confirmação não é coluna do banco:

   ```python
   from django.contrib.auth.models import User


   class UserForm(forms.ModelForm):
       password2 = forms.CharField(
           required=True, label='Confirme a senha',
           widget=forms.PasswordInput())

       class Meta:
           model = User
           fields = ['first_name', 'last_name', 'username', 'email',
                     'password']
           labels = {
               'first_name': 'Nome',
               'last_name': 'Sobrenome',
               'username': 'CPF',
               'email': 'E-mail',
               'password': 'Senha',
           }
           widgets = {'password': forms.PasswordInput()}
   ```

   A senha precisa de `PasswordInput` nos dois campos, senão aparece
   enquanto a pessoa digita. Nunca mostre a senha em tela de
   confirmação, como sugere o material: senha não se imprime, não se
   registra em log e não se devolve à tela. Confira também os
   rótulos, porque a primeira versão do material troca nome e
   sobrenome.

   Uma alternativa pronta: o Django já traz o `UserCreationForm`, com
   confirmação de senha e validação de força embutidas. Vale conhecer
   antes de montar um cadastro na mão. O exercício do curso é
   justamente montar, mas, em sistema real, prefira o que o framework
   já entrega e testa.
3. Valide o cadastro no `clean()` do `UserForm`, com as funções de
   `comum/validations.py`: CPF, campo vazio, e-mail já cadastrado,
   CPF já cadastrado e senhas iguais. Correções:
   - a função de campo vazio precisa tratar o valor ausente antes de
     chamar métodos de texto. E campo obrigatório vazio o próprio
     form já reprova, então validar de novo é redundante;
   - a mensagem de senhas diferentes é "As senhas não são iguais.".
     No material, ela sai com o texto de campo vazio;
   - CPF só com dígitos não valida CPF: qualquer sequência de números
     passa. CPF tem dígitos verificadores, e validar de verdade é
     conferir esses dígitos. Decida também o formato que você guarda,
     só dígitos ou com pontuação, e use o mesmo formato na busca e no
     login;
   - telefone: limpe a pontuação antes de validar e de guardar, como
     na parte 4.10;
   - data de nascimento: com `DateField`, a comparação com hoje é
     entre datas. Trate o campo vazio antes de comparar;
   - e-mail duplicado: o `auth_user` não tem e-mail único, então a
     checagem no form é a única trava, e dois cadastros ao mesmo tempo
     passam os dois. A trava definitiva é uma restrição no banco.
4. Salve os dois registros juntos, em transação, com senha protegida
   por hash e redirecionamento ao final:

   ```python
   from django.db import transaction


   # Dentro da view, com os dois forms válidos:
   with transaction.atomic():
       user = User.objects.create_user(
           username=username, email=email, password=senha,
           first_name=first_name, last_name=last_name)
       Aluno.objects.create(
           data_nascimento=data_nascimento, sexo=sexo,
           telefone=telefone, user=user)
   messages.success(request, 'Usuário cadastrado com sucesso.')
   return redirect('login')
   ```

   O `create_user` guarda a senha com hash e já salva; um `.save()`
   logo em seguida é redundante. A transação garante que não sobra
   usuário sem aluno se a segunda criação falhar. Depois de
   cadastrar, redirecione. Se você renderizar a confirmação direto no
   POST, atualizar a página cadastra de novo. Uma alternativa a
   montar o objeto campo a campo é `form.save(commit=False)`, ajustar
   o que falta e salvar, que é o uso normal do ModelForm. Só lembre
   de aplicar o hash com `user.set_password(...)` nesse caminho.

**Resultado esperado:** o cadastro completo funcionando. A pessoa se
cadastra, recebe a mensagem de sucesso, faz login com e-mail e
senha, vê a dashboard, se matricula em um curso e desmatricula. É o
sistema inteiro, do módulo 1 à parte 4.11, trabalhando junto.

**Se der errado:**

- O formulário é válido, mas nada foi salvo: falta salvar dentro do
  `if form.is_valid():`, antes do redirecionamento.
- O usuário foi criado, mas o login falha: a senha foi gravada sem
  hash, atribuída direto ao campo `password`. Use `create_user` ou
  `set_password`.
- Erro de importação no `forms.py`: confira o `class` no lugar do
  `def` e se os widgets existem no Django.


<!-- 07-avaliacao-e-suap.md -->

## 7. Avaliação do curso

### Critérios de avaliação: nota de 1 a 5

Para esta avaliação não virar só uma impressão solta:

- cada módulo e cada parte do módulo 4 passou pelos **mesmos cinco
  critérios**;
- cada critério recebeu **nota de 1 a 5**.

Assim, você consegue ver de onde cada nota saiu:

| Critério | Pergunta que responde |
|---|---|
| **Pertinência** | Esse assunto aparece no trabalho de verdade com Django e com o SUAP? |
| **Clareza** | O texto e o vídeo explicam o porquê das coisas, ou só mandam copiar código? |
| **Prática** | Você digita, roda e quebra coisas, ou só assiste? |
| **Material** | O texto segura uma revisão depois, sem depender só do vídeo? E o código dá para copiar sem quebrar? |
| **Atualidade** | Quanto do módulo você precisa adaptar — versões, comandos e práticas — para o Django de hoje? |

### Notas por módulo e parte

| Módulo | Pertinência | Clareza | Prática | Material | Atualidade |
|---|---|---|---|---|---|
| 1 — Introdução e primeira aplicação | 4 | 3 | 5 | 3 | 2 |
| 2 — Apps, rotas e views | 5 | 4 | 5 | 4 | 5 |
| 3 — Templates e arquivos estáticos | 5 | 3 | 5 | 3 | 3 |
| 4.1 — Herança, partials, contexto e URLs nomeadas | 5 | 3 | 4 | 3 | 5 |
| 4.2 — Admin, dados e detalhe | 5 | 3 | 5 | 2 | 5 |
| 4.3 — Admin: colunas, busca, filtros e paginação | 4 | 4 | 4 | 4 | 5 |
| 4.4 — App comum, model Aluno e relacionamentos | 5 | 3 | 4 | 3 | 5 |
| 4.5 — Model Curso, filtros e mídia (upload) | 5 | 4 | 5 | 3 | 4 |
| 4.6 — Rotas e telas de cadastro, login e dashboard | 5 | 3 | 4 | 3 | 4 |
| 4.7 — GET, POST e CSRF | 5 | 4 | 4 | 3 | 5 |
| 4.8 — Autenticação, dashboard, matrícula e desmatrícula | 5 | 4 | 5 | 2 | 4 |
| 4.9 — Busca, mensagens e paginação | 5 | 4 | 5 | 4 | 5 |
| 4.10 — Django Forms e validação | 5 | 4 | 4 | 3 | 5 |
| 4.11 — ModelForms e salvando o cadastro | 5 | 4 | 5 | 2 | 4 |

E aqui vai o porquê de cada nota:

- **Módulo 1:** pertinência 4, porque MVT, projeto e servidor são a
  base de tudo, mas é o módulo menos ligado ao trabalho com o SUAP.
  Clareza 3: a parte dos conceitos é boa, mas o passo a passo parte
  do ambiente do material e não explica as escolhas de instalação.
  Prática 5, porque você já sobe um servidor na primeira sessão.
  Material 3: segura a revisão dos conceitos, mas traz endereços e
  versões que não funcionam do jeito que estão escritos. Atualidade
  2: é o módulo em que o atraso mais pesa, porque o assunto dele é
  justamente o ambiente. Python, Django, sistema operacional, editor
  e banco do material estão todos fora de suporte, e o Django 3.2.7
  nem instala no Python atual. O conceito de MVT continua válido —
  por isso não é 1 —, mas seguir o material ao pé da letra trava logo
  na instalação. Sem um guia de adaptação, esse módulo não se
  sustenta.
- **Módulo 2:** pertinência 5, porque apps, rotas e views são o
  esqueleto de qualquer sistema Django, inclusive o SUAP. Clareza 4:
  explica o porquê de registrar app e rota, mas chama o nome da rota
  de "namespace", o que confunde. Prática 5, porque você cria, roda e
  vê a sua própria página. Material 4: o texto segura a revisão e o
  código vem completo. Atualidade 5: nada mudou do Django 3.2 para o
  5.2, `path` e `include` são os mesmos.
- **Módulo 3:** pertinência 5, porque template e estáticos são a
  cara de qualquer tela do SUAP. Clareza 3: chama a linguagem de
  template de "instrução Python no HTML", o que ela não é, e indica
  o lugar errado para o `{% load static %}`. Prática 5, porque a
  página ganha estilo e favicon de verdade. Material 3: o código vem
  completo, mas com tropeços de HTML e de endereço. Atualidade 3: o
  conceito é o mesmo na 5.2, mas a configuração de pastas ensinada, e
  o `collectstatic` em desenvolvimento, são mais complicados do que
  precisa ser hoje.
- **Parte 4.1:** pertinência 5, porque herança, include, rota com
  nome e contexto são o dia a dia de qualquer tela Django. Clareza 3:
  a progressão é boa, mas mistura herança com partial e chama tag de
  template de instrução Python. Prática 4: você monta o menu e o
  reuso, mas boa parte é recortar e colar arquivo pronto. Material 3,
  por causa das aspas curvas, da rota sem barra e do rótulo de link
  trocado. Atualidade 5.
- **Parte 4.2:** pertinência 5, porque Admin, consulta, detalhe com
  `get_object_or_404` e rota com parâmetro são o coração de um
  sistema Django. Clareza 3: a progressão é boa, mas troca o nome do
  app no meio do caminho e usa termos que não existem. Prática 5, com
  CRUD completo e página de detalhe. Material 2: tem erros de
  digitação que quebram ao colar, como nome de rota sem aspas, função
  sem dois-pontos, laço fechado com a tag errada e formato de data
  errado. Atualidade 5.
- **Parte 4.3:** pertinência 4, porque configurar o Admin é útil,
  mas no SUAP ele é apoio, não a tela principal. Clareza 4: uma
  propriedade por vez, com resultado visível, e ainda avisa da
  vírgula da tupla. Prática 4: você mexe e recarrega, mas é só
  configuração. Material 4: o código está correto, só tropeça em
  alguns termos em inglês. Atualidade 5.
- **Parte 4.4:** pertinência 5, porque relacionamentos e não
  duplicar dado do usuário são o desenho de dados de sistemas como o
  SUAP. Clareza 3: a motivação é bem explicada, mas chama
  relacionamento de "herança" e erra o exemplo do caminho de volta.
  Prática 4: você cria app, model e Admin, e migra. Material 3: o
  código dá para aproveitar, mas tem tropeços e uma orientação
  errada de valor padrão para chave estrangeira. Atualidade 5.
- **Parte 4.5:** pertinência 5, porque entidade própria, campo
  único, validadores, upload e mídia são o trabalho de verdade, com
  vocabulário de instituição de ensino. Clareza 4: explica campo a
  campo o porquê de cada parâmetro, e é um dos melhores trechos de
  explicação do curso. Prática 5: você cadastra, filtra, ordena,
  envia foto e vê na página. Material 3: manda o upload para a pasta
  errada, mantém um campo que não existe mais e liga o curso na rota
  de matrícula. Atualidade 4.
- **Parte 4.6:** pertinência 5, porque cadastro, login e dashboard
  fora do Admin são o caminho, e autenticação é central no SUAP.
  Clareza 3: a sequência rota, template, view e menu é boa, mas não
  avisa da colisão de nomes com o módulo de autenticação nem do envio
  de senha por GET. Prática 4: você cria as telas e navega, ainda sem
  autenticar. Material 3, com formulário sem método e sem token,
  import faltando e rotas sem barra. Atualidade 4.
- **Parte 4.7:** pertinência 5, porque GET, POST e CSRF são a base
  de toda tela com formulário. Clareza 4: provocar o erro 403 para
  depois explicar o token é uma boa didática. Prática 4: você envia,
  vê o erro e corrige. Material 3, com tag sem aspas, acesso direto
  ao POST e impressão de senha ensinada como teste. Atualidade 5.
- **Parte 4.8:** pertinência 5, porque autenticação, sessão, área do
  usuário, matrícula e desmatrícula são o sistema de ponta a ponta,
  no mesmo desenho do SUAP. Clareza 4: a sequência é bem montada e os
  estados são explicados. Prática 5: você entra, se matricula, vê na
  dashboard e desmatricula. Material 2: nome de rota grafado errado,
  caminho de template errado, `print` como mensagem para o usuário,
  revelar e-mail cadastrado, apagar por GET e nenhuma trava contra
  matrícula duplicada. Atualidade 4, porque logout por GET e login
  totalmente manual são o jeito antigo.
- **Parte 4.9:** pertinência 5, porque busca, mensagem de sucesso e
  de erro e paginação aparecem em toda listagem administrativa.
  Clareza 4: cada recurso entra com um problema visível e a solução,
  e a troca do `print` por mensagem fecha bem o arco dos módulos
  anteriores. Prática 5: você busca, erra o login vendo o alerta e
  pagina. Material 4: o código dá para aproveitar, só tropeça no
  teste do termo e nos prints de depuração. Atualidade 5.
- **Parte 4.10:** pertinência 5, porque formulário com validação é
  toda tela de cadastro, e separar as regras em arquivo próprio é
  prática de equipe. Clareza 4: a comparação entre model e form
  ajuda, e a progressão das validações é bem montada. Prática 4: você
  cadastra, erra e vê o erro no campo. Material 3: formulário fora
  de sincronia com o model, campos exibidos que não existem,
  importação genérica, teste sempre verdadeiro e validação que
  quebra com campo vazio. Atualidade 5.
- **Parte 4.11:** pertinência 5, porque cadastro completo, com
  usuário, perfil, validação e senha com hash, é um fluxo central de
  qualquer sistema institucional. Clareza 4: a passagem de Form para
  ModelForm e o campo extra fora da `Meta` são bem motivados.
  Prática 5: você cadastra de verdade e confere no banco. Material 2:
  `def` no lugar de `class`, widget que não existe, rótulos trocados,
  mensagem de senha errada, sugestão de imprimir a senha e validação
  que quebra com campo vazio. Atualidade 4: o ModelForm é o mesmo na
  5.2, mas montar o cadastro na mão sem mencionar o
  `UserCreationForm` é reinventar o que o framework já entrega.

Olhando o conjunto: pertinência e prática ficam altas do começo ao
fim. A clareza melhora na segunda metade. O material oscila entre 2
e 4, com erros que quebram ao colar justamente nas partes mais
importantes. E a atualidade é alta no conteúdo, mas baixa no
ambiente.

### Pontos fortes

- **A progressão constrói um sistema de verdade.** Do servidor vazio
  ao cadastro completo com matrícula, cada módulo entrega algo
  visível, que você reaproveita depois. Não é uma coleção de exemplos
  soltos.
- **Os assuntos são os do trabalho real.** Rotas, templates,
  relacionamentos, Admin, autenticação, busca, paginação e
  formulários validados são exatamente o que um sistema
  administrativo em Django usa todo dia.
- **Tem prática o tempo todo.** Você digita, roda, erra e corrige em
  todas as etapas. É isso que fixa o vocabulário e o fluxo
  rota → view → model → template.
- **O vocabulário é o do mundo institucional.** Curso, matrícula,
  PPC, carga horária e aluno ligado ao usuário deixam os exemplos
  perto do domínio de sistemas como o SUAP.
- **Os conceitos envelheceram bem.** Fora o ambiente, quase tudo que
  o curso ensina continua igual e válido no Django 5.2 LTS.

### Limitações

- **O ambiente está defasado.** As versões, o sistema operacional e
  o editor do material estão fora de suporte. Se você seguir o
  material sem adaptação, trava na instalação. Este guia existe, em
  grande parte, por isso.
- **O material tem erros que quebram.** Aspas curvas, nomes trocados,
  tags fechadas erradas e trechos que não importam fazem quem copia
  do PDF perder tempo com um erro que não é seu, sobretudo nas partes
  4.2, 4.8 e 4.11.
- **Algumas práticas ensinadas são inseguras.** Imprimir senha no
  terminal, mostrar a senha para conferência, apagar registro por
  GET, logout por link e revelar se o e-mail existe são hábitos que
  não podem ir para um sistema real. Este guia corrige cada um no
  ponto em que ele aparece.
- **O vocabulário tropeça em pontos-chave.** Chamar nome de rota de
  namespace, partial de herança e linguagem de template de Python
  gera uma confusão que volta a aparecer quando você lê documentação
  e código de equipe.
- **Falta uma parte do trabalho em equipe.** O curso não trata de
  testes automatizados, de permissões por grupo em profundidade, de
  publicação em produção, nem de ler e manter um sistema grande que
  já existe — que é o trabalho de verdade sobre o SUAP.

### Quem deve fazer o curso — e quem não deve

- **Quem já programa e nunca fez web com Django:** é o perfil ideal.
  Aproveita a progressão inteira e sai com o mapa completo de um
  sistema Django.
- **Quem vem de outra linguagem ou de outro framework web:** também
  aproveita bem. Os conceitos se transferem, e o curso mostra o jeito
  Django de cada um.
- **Quem tem base de Python e está começando em web:** aproveita,
  desde que acompanhe com este guia e vá sem pressa nas partes 4.8 a
  4.11, que juntam os conceitos mais densos.
- **Quem nunca programou:** este curso não é o ponto de partida.
  Antes, você precisa de uma base de Python e de HTML. Sem ela, o
  ritmo de código novo por aula não se sustenta.

### Veredito

**Recomendo com ressalvas.**

Na minha avaliação, o curso **vale o tempo** de quem vai trabalhar
com Django:

- os assuntos escolhidos são os certos;
- a progressão é bem desenhada;
- você pratica o tempo todo.

**As ressalvas são duas** — e as duas têm contorno conhecido:

1. **Não use as versões e o ambiente do material.** Siga a seção 4
   deste guia.
2. **Não copie o código do material sem conferir.** Siga os trechos
   corrigidos da seção 6 e o código comentado do repositório.

Com esses dois cuidados, o curso entrega uma ambientação sólida e
honesta em Django. Sem eles, a experiência tende a ser de atrito com
a instalação e com erros de digitação dos outros.

## 8. Relação com o SUAP e estudos seguintes

O SUAP (Sistema Unificado de Administração Pública, criado no IFRN)
é feito em **Python com Django e banco PostgreSQL**, organizado em
módulos.

Ou seja: **a pilha do curso é a mesma do SUAP**, inclusive o
PostgreSQL.

- É por isso que a subseção opcional **4.11** existe.
- Vale fazê-la pelo menos uma vez, mesmo que no dia a dia você estude
  no SQLite.

A base do curso se transfere direto:

- **MVT e rotas:** qualquer tela do SUAP segue o fluxo rota → view →
  model → template que você aprendeu nos módulos 1 e 2.
- **Models e migrations:** é assim que as tabelas são criadas e
  alteradas no PostgreSQL, com relacionamentos como os das partes 4.4
  e 4.5.
- **Autenticação e permissões:** o SUAP usa os mecanismos do próprio
  Django, com permissões por papel e por grupo. As partes 4.6 a 4.8
  são o caminho mais direto para entender quem pode ver e fazer o
  quê no sistema.
- **Admin:** parte da administração interna usa esse painel. E busca,
  filtro e paginação do Admin, da parte 4.3, são o mesmo padrão das
  listagens administrativas.
- **Templates, busca, mensagens e paginação:** as páginas do SUAP
  reaproveitam cabeçalho, menu e rodapé, como na parte 4.1, e as
  listagens se comportam como na parte 4.9. Em produção, os
  estáticos são coletados e servidos pelo servidor web, e não pelo
  runserver (seção 4.12).
- **Formulários validados:** validação no servidor, erro mostrado no
  campo e regra separada em módulo próprio, como nas partes 4.10 e
  4.11, é como um formulário sério se comporta também no SUAP.
  Validação só no navegador não vale nada, porque qualquer pessoa
  pode enviar a requisição direto.

O que o curso **não** cobre, e que você ainda vai precisar:

- a arquitetura própria do SUAP: os módulos dele, os fluxos internos
  de cada área e as convenções da equipe que o mantém;
- a escala real do sistema. Um código grande, com anos de decisões
  acumuladas, se lê de outro jeito que um projeto de curso;
- a operação em produção: servidor de aplicação, servidor web,
  cópias de segurança, registros e monitoramento;
- testes automatizados, revisão de código e trabalho em equipe com
  Git, em fluxo compartilhado.

Uma observação sobre versão: **a versão do Django usada pelo SUAP
da Câmara não é pública**, e este guia não afirma qual é. Ela precisa
ser confirmada com a equipe responsável, porque pode mudar o quanto
das práticas atuais — por exemplo, logout somente por POST — já se
aplica ao ambiente de trabalho. Do mesmo jeito, este curso, sozinho,
**não prepara ninguém para manter o SUAP**. O que ele entrega é o
vocabulário, o fluxo e a prática inicial. O aprendizado do sistema
de verdade se constrói trabalhando nele, com o acompanhamento da
equipe.

### O que estudar depois

Depois de concluir o curso, esta é uma ordem que faz sentido:

1. **Tutorial oficial do Django**, na versão LTS atual, para rever
   os mesmos conceitos com a documentação de referência do lado.
2. **Python com mais profundidade:** classes, módulos, tratamento de
   erros e leitura de código dos outros.
3. **ORM e banco de dados:** consultas com relacionamentos,
   `select_related` e `prefetch_related`, restrições no banco e SQL
   básico para investigar o que o ORM gera.
4. **Autenticação e permissões:** grupos, permissões por model e por
   view, e as views prontas de login e logout.
5. **Testes automatizados** no Django: como escrever e rodar testes
   de view, de model e de formulário.
6. **Git em equipe:** ramificações, revisão de código e resolução de
   conflitos.
7. **HTML, CSS e JavaScript**, o suficiente para ler e ajustar as
   telas que já existem.
8. **Segurança web:** CSRF, XSS, injeção de SQL, gestão de segredos e
   configuração de produção.
9. **O SUAP em si:** a documentação interna dele, a estrutura de
   módulos e o acompanhamento de quem já o mantém. É essa etapa que
   transforma a base do curso em capacidade de trabalho.

# PostgreSQL ponte SUAP + Git complementar — trilha única executável


## Regra de parada
Sem senha de administrador: para antes de baixar PostgreSQL, segue em SQLite e chama TI/GSOF com a página aberta. Não existe PostgreSQL portable de iniciante. Com admin/TI ou máquina própria, segue.

## Termos traduzidos
Backup lógico = cópia dos dados em arquivo. Serviço = programa que roda sozinho no Windows. Porta 5432 = número onde o PostgreSQL escuta. Privilégio mínimo = permissão só do necessário. Driver = tradutor Django↔banco. Variável de ambiente = valor na sessão do terminal, fora do código. Commit = salvar uma versão no histórico.

## PostgreSQL com admin/TI
1. Antes: projeto em SQLite rodando, `(.venv)` no prompt, cópia da pasta. Resultado: servidor sobe e página abre.
2. Instalador oficial EDB com TI/admin, telas: Welcome → Installation Directory → Select Components → Data Directory → Password/Retype Password → Port 5432 → Advanced Options/Locale → Pre Installation Summary → Finish. Senha vale para superusuário e conta de serviço `postgres`; guardar no cofre da Câmara. Instalador não mexe no PATH. Provas: serviço em execução e pgAdmin conecta. Como o instalador não mexe no PATH, `psql` pode não responder no terminal: isso não prova falha; conferir por pgAdmin/serviço ou, com TI, pelo caminho completo do `psql.exe`.
3. pgAdmin clique a clique: abrir pgAdmin → conectar servidor local → Login/Group Roles → Create → Login/Group Role → Name `academico_estudo` → Definition: Password com TI/cofre → Privileges: Can login Yes; Superuser No; Create DB Yes (só para o Django criar o banco de teste separado no `python manage.py test`; sem isso ele para com `permission denied to create database` — testado em 22/12/2026); Create roles No → Save. Databases → Create → Database → Database `academico_estudo`, Owner `academico_estudo`, Encoding UTF8 → Save. Resultado: banco/usuário na árvore, conexão de estudo funciona, privilégio mínimo conferido.
4. Driver, terminal com `(.venv)`:
```powershell
python -m pip install "psycopg[binary]"
```
Registrar manualmente em `requirements.txt` só a linha curada `psycopg[binary]>=3.2,<4`. Nunca `Django>=5.2,<5.3`.
5. Variáveis só na sessão, senha mascarada:
```powershell
$env:DB_ENGINE="postgresql"
$env:DB_NAME="academico_estudo"
$env:DB_USER="academico_estudo"
$env:DB_HOST="localhost"
$env:DB_PORT="5432"
$segura = Read-Host "Senha do banco de estudo" -AsSecureString
$env:DB_PASSWORD = (New-Object System.Net.NetworkCredential("", $segura)).Password
$bytes = New-Object byte[] 50; [Security.Cryptography.RandomNumberGenerator]::Create().GetBytes($bytes); $env:DJANGO_SECRET_KEY = [Convert]::ToBase64String($bytes); Remove-Variable bytes
```
Resultado: digitar senha não mostra caracteres; SECRET_KEY de estudo é gerada nova na sessão, sem imprimir e sem reutilizar a do projeto; fechar terminal apaga variáveis. Se SECRET_KEY vazar: gerar outra, trocar no ambiente/cofre, invalidar sessões e nunca registrar o valor.
6. `settings.py`: no topo conferir `import os` e `BASE_DIR`; substituir o bloco `DATABASES` e a linha `SECRET_KEY` por leitura do ambiente, sem cair calado no SQLite quando PostgreSQL foi pedido:
```python
SECRET_KEY = os.environ["DJANGO_SECRET_KEY"]
if os.environ.get("DB_ENGINE") == "postgresql":
    DATABASES = {"default": {"ENGINE": "django.db.backends.postgresql", "NAME": os.environ["DB_NAME"], "USER": os.environ["DB_USER"], "PASSWORD": os.environ["DB_PASSWORD"], "HOST": os.environ.get("DB_HOST", "localhost"), "PORT": os.environ.get("DB_PORT", "5432")}}
else:
    DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
```
7. Prova segura do banco ativo, sem senha:
```powershell
python manage.py shell -c "from django.db import connection; print(connection.vendor, connection.settings_dict['NAME'], connection.settings_dict.get('HOST'))"
```
PostgreSQL esperado: `postgresql academico_estudo localhost`. Nunca imprimir `settings_dict` inteiro, porque contém PASSWORD.
8. Conferências e saídas literais:
```powershell
python manage.py check
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```
`check` → `System check identified no issues (0 silenced).` `migrate` → linhas `Applying ... OK`. `createsuperuser` → Username, Email address, Password, Password (again), `Superuser created successfully.` `test` → `OK` ao final. Admin abre, login funciona, registro criado continua após reiniciar.
9. Retorno ao SQLite:
```powershell
Remove-Item Env:DB_ENGINE,Env:DB_NAME,Env:DB_USER,Env:DB_PASSWORD,Env:DB_HOST,Env:DB_PORT -ErrorAction SilentlyContinue
python manage.py shell -c "from django.db import connection; print(connection.vendor, connection.settings_dict['NAME'], connection.settings_dict.get('HOST'))"
python manage.py check
```
Esperado: `sqlite ...db.sqlite3` (HOST vazio no SQLite) e check sem erro — conferido em 22/12/2026. Dados não migram sozinhos entre bancos.
Quiz: instalador pede admin e você não tem: A baixa zip; B para, segue SQLite e chama TI; C usa senha de outro. Confira depois de responder: permissão não se contorna.
Faça sozinho: provar troca SQLite→PostgreSQL→SQLite sem mostrar senha/caminho pessoal e explicar por que senha não vai no código.

## Erros sintoma → causa → correção
- `password authentication failed` → senha/usuário errados → conferir pgAdmin e redigitar com `Read-Host -AsSecureString`, nunca comum.
- `could not connect` → serviço parado/porta errada → Serviços e `DB_PORT=5432`; sem admin, TI.
- `database does not exist` → banco/nome errado → pgAdmin ou `DB_NAME`.
- `permission denied to create database` no `python manage.py test` → role sem Create DB → pgAdmin → role `academico_estudo` → Privileges → Create DB Yes (Superuser e Create roles continuam No).
- Variável some ao reabrir → era só da sessão → repetir bloco; esperado.
- Superusuário do SQLite não entra → bancos separados → criar no PostgreSQL.
- `KeyError: DJANGO_SECRET_KEY` → variável ausente → gerar outra na sessão pelo passo 5.

## Git complementar executável
Ordem VS Code → Python → Git. Sem admin: Portable ensinado ou TI. Nove páginas oficiais sem cortar: Instalando o Git; Enviando alterações; Ignorando arquivos; Repositórios remotos; GitHub; Branches; Merge e rebase; Desfazendo ações; Tags. Cada etapa: cola, comando copiável, resultado esperado, ponto de parada seguro e erro→correção.
1. Identidade:
```powershell
git --version
git config --global user.name "Troque Isto Pelo Seu Nome"
git config --global user.email "troque.isto@exemplo.invalid"
git config --global --list
```
Troque os dois placeholders pelos seus dados reais; exemplo preenchido sem dado pessoal: `git config --global user.name "Maria Exemplo"` e `git config --global user.email "maria.exemplo@exemplo.invalid"`. Esperado: versão, nome e e-mail reais no `--list`. Erro “not recognized” → PATH/terminal novo ou TI/Portable.
2. Iniciar e ignorar:
```powershell
git init
git status
```
`.gitignore` com `.venv/`, `__pycache__/`, `db.sqlite3`, `.env`. Esperado: status não lista `.venv` nem segredo.
3. Commit:
```powershell
git add troque_isto_pelo_arquivo.py
git status
git commit -m "mensagem clara"
git log --oneline -1
```
Troque `troque_isto_pelo_arquivo.py` pelo arquivo real mostrado no `git status`, por exemplo `git add edu/views.py`. Esperado: commit criado. Erro “nothing to commit” → conferir status/arquivo.
4. Remoto/GitHub e autenticação clique a clique: criar repositório no GitHub → copiar URL HTTPS → `git remote add origin troque-isto-pela-url-https-do-repositorio` (exemplo sem dado pessoal: `https://github.com/exemplo/projeto-estudo.git`) → `git branch -M main` → `git push -u origin main` → navegador/credential manager abre → entrar na conta → autorizar → voltar ao terminal. Nunca token colado no chat. Esperado: push termina e GitHub mostra commit. Erro autenticação → repetir login no navegador, não colar senha no terminal.
5. Branch/merge/rebase: `git switch -c troque-isto-pela-tarefa` (exemplo: `git switch -c ajuste-login`); trabalhar; `git status` limpo antes de merge; `git switch main`; `git merge troque-isto-pela-tarefa` (mesmo nome criado antes). Conflito → abrir arquivo, escolher trecho certo, `git add`, `git commit`. Rebase só com árvore limpa e explicação de reescrever histórico.
6. Desfazer com parada: dizer o que será perdido antes; `git restore troque-isto-pelo-arquivo` (exemplo: `git restore edu/views.py`) descarta alteração não commitada; `git revert HEAD` desfaz commit com novo commit seguro. Nunca `reset --hard` como primeira opção.
7. Tag: após commit conferido, `git tag estudo-1` e `git tag --list`. Esperado: tag listada.
Prova final sem exposição: branch, commit pequeno, PR ou simulação, conflito simples resolvido, desfazer seguro explicado e tag — prints sem senha/token/caminho pessoal.

# Checklist de produção — Isto não autoriza publicar

Cola: segredo fora do código, DEBUG desligado, host nomeado, check sem aviso, publicar só com TI.

## ESTUDO
**check --deploy, a conferência antes de publicar**
Onde: terminal do VS Code, pasta do projeto, `(.venv)` ativo.
Comando copiável:
```powershell
python manage.py check --deploy
```
Resultado literal esperado: `System check identified no issues (0 silenced).`
Se aparecer aviso: `security.W009` chave fraca, `W018` DEBUG ligado, `W020` ALLOWED_HOSTS vazio. HTTPS/cookies só depois de domínio real, com TI. Desfazer: nada muda, é só conferência. Check limpo não autoriza publicar.

**runserver fora de produção**
Onde: não se edita em `settings.py`; runserver é servidor de estudo local. Resultado: estudo local continua; publicação só com TI/GSOF. Desfazer: Ctrl+C encerra.

**TIME_ZONE e USE_TZ**
Onde: `settings.py`. Linhas exatas:
```python
TIME_ZONE = "America/Sao_Paulo"
USE_TZ = True
```
Resultado: datas/horas no fuso de Goiânia, guardadas com fuso. Desfazer no estudo: voltar linha anterior e rodar `python manage.py check`.

## ANTES DE PUBLICAR
**SECRET_KEY por ambiente**
Onde definir: variável `DJANGO_SECRET_KEY` na sessão/cofre; `settings.py` só lê `os.environ["DJANGO_SECRET_KEY"]`. Conferir sem imprimir: rodar `python manage.py check` e ver sem erro; nunca mostrar o valor. Desfazer/vazou: gerar outra, trocar no cofre; sessões antigas podem cair.
**DEBUG desligado**
Onde: ambiente de publicação com TI. Conferir sem expor: `check --deploy` sem `W018`. Desfazer limitado ao estudo local; fora dele, ligar DEBUG expõe bastidor.
**ALLOWED_HOSTS sem wildcard**
Onde: `settings.py`/ambiente com TI. Resultado: só host nomeado; `*` qualquer endereço proibido. Desfazer: corrigir nome com TI.
**STATIC_ROOT e collectstatic**
Onde: terminal com TI. Resultado: CSS/imagens reunidos. Desfazer no estudo: apagar pasta gerada.

## SÓ TI/GSOF
**Senha do banco como segredo**
Onde: cofre da Câmara. Resultado: concursado não vê, não copia, não fotografa. Desfazer: TI troca.
**Backup antes de publicar**
Onde: rotina TI/GSOF, `pg_dump` datado fora do código. Resultado: cópia restaurável confirmada. `dumpdata` não substitui backup. Desfazer/restaurar: TI.

Parada sem admin: pediu senha de administrador ou publicação real, para, segue estudo local e chama TI/GSOF com a página aberta.

# Web writing — fecho PostgreSQL/Git (pronto pra aplicar)

## Abertura do capítulo

> **Cola falada, repete em voz alta:** banco guarda, Git lembra — senha nunca no código.

- **PostgreSQL:** o banco de dados do curso e do SUAP, onde tabelas e dados ficam guardados.
- **Git:** o histórico das versões do seu código.
- **Commit:** salvar uma versão nesse histórico.

## Antes de fechar

Sem olhar pra cima: como você sabe qual banco está ativo agora, SQLite ou PostgreSQL?

[Botão visível: Ver resposta]

## Quiz rápido — 1 pergunta

O instalador do PostgreSQL pede senha de administrador e você não tem. O que você faz?

- A) Baixa um portable/zip de outro site
- B) Para, segue em SQLite e chama o TI/GSOF
- C) Tenta senhas até acertar

[Responder — gabarito só depois da tentativa]

## Faça sozinho — Câmara, concreto e verificável

1. **[Estudo — você]** Terminal novo do VS Code: roda `git --version`.
   Resultado esperado: a versão responde.
   Não respondeu? Fecha e reabre o VS Code, terminal novo, testa de novo.
   Ainda não? Para e chama o TI/GSOF — pode ser PATH sem admin.
2. **[Estudo — você]** Abre a pasta do projeto no VS Code.
   Arquivo → Abrir Pasta.
   Terminal novo: roda `git status`.
   Lê em voz alta o que mudou.
   Deu "not a git repository"? Ainda não é repositório.
   Volta pra etapa do Git e inicializa lá.
3. **[Antes de publicar — você]** Abre o `.gitignore`.
   Confere a linha `.env`.
   Roda `git status`.
   Nenhum arquivo de segredo listado.
   Apareceu algo sensível? Para.
   **[Só TI/GSOF]** Não abre, não fotografa, não procura senha na tela.
   Chama o TI/GSOF.

## Lembre amanhã

Amanhã, sem olhar: onde a senha do banco pode morar, e onde ela nunca pode aparecer?

[Botão visível: Ver resposta]

# Checklist — itens secos em web writing (frases curtas pra 320)

Isto não autoriza publicar.

## Fecho

> **Cola falada, de novo em voz alta:** banco guarda, Git lembra — senha nunca no código.



> Git complementar: o guia cobre instalação/configuração, commit, `.gitignore`, remoto, GitHub, branches, merge/rebase, desfazer ações e tags em texto executável. Ainda não há vídeo aprovado dessa trilha; não finja que viu vídeo, faça pelo passo escrito e confira `git status` antes de agir.


> Pesquisa de satisfação e certificado oficial são da plataforma do IF Goiano. Este guia não responde a pesquisa por você, não marca aula como feita e não substitui o certificado oficial. Quando for concluir no curso oficial, siga as condições da plataforma: pesquisa, checklist, prazo mínimo e percentual exigido.


<!-- 08-adaptacoes-e-erros.md -->

## 10. Erros rápidos: sintoma, causa e correção


Aqui você encontra o sintoma, a causa mais provável e a correção.
Para o passo completo, volte à etapa indicada.

| Sintoma | Causa provável | Correção |
|---|---|---|
| `python` abre a Microsoft Store ou "não é reconhecido" | Python fora do PATH | Modify → Optional Features → Next → Advanced Options → Add Python to environment variables, reabrir o VS Code |
| Erro de ExecutionPolicy ao ativar o `.venv` | PowerShell bloqueou o script | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` uma vez (4.5) |
| Sem `(.venv)` no terminal | Ambiente não ativado neste terminal | `.venv\Scripts\Activate.ps1` antes de qualquer comando (4.7) |
| `ModuleNotFoundError: No module named 'distutils'` ao instalar o Django do material | Django 3.2 não roda no Python atual | Instalar `Django==5.2.*` (4.6) |
| `django-admin` não reconhecido | Instalação fora do `.venv` ativo | Ativar o `.venv` e instalar de novo (4.6) |
| `manage.py` não reconhecido | Faltou `python` ou pasta errada | `python manage.py <comando>` na pasta do `manage.py` (4.7) |
| Conexão recusada no navegador | Servidor desligado | `python manage.py runserver` e manter o terminal aberto (módulo 1) |
| "That port is already in use" | Outro servidor rodando | Ctrl+C no outro terminal ou `runserver 8001` (módulo 1) |
| 404 na raiz listando `edu/` | Rota registrada com prefixo | `path('', include('edu.urls'))` (módulo 2) |
| `TemplateDoesNotExist` | Caminho ou nome do template errado | Conferir `templates/edu/home.html` e o nome no `render` (módulo 3) |
| CSS ou favicon não carrega | Falta `{% load static %}`, caminho errado ou `static/static/` | Conferir topo do template, caminho e log do runserver (módulo 3) |
| `NoReverseMatch` | `{% url %}` com nome inexistente, sem o identificador exigido ou com aspas curvas | Conferir nome e parâmetros da rota; aspas retas (4.1, 4.2) |
| Registro aparece como `Matricula object (1)` | Falta `__str__` no model | Adicionar `__str__` (4.2) |
| "No changes detected" no `makemigrations` | Model não salvo, app não registrado ou pasta errada | Salvar, conferir `INSTALLED_APPS` e rodar na pasta do `manage.py` (4.2) |
| Admin vazio ou `FieldError` ao subir | Registro fora do `admin.py` ou campo inexistente nas listas | Registrar no `admin.py` do app, só com campos reais (4.3) |
| Senha do `createsuperuser` não aparece | É o comportamento normal | Digite mesmo sem aparecer; e-mail completo (4.2) |
| Migração pede valor padrão para chave estrangeira | Registros de teste existentes | Apagar os registros de teste e migrar (4.4) |
| Foto enviada não aparece | Mídia não configurada ou campo sem `.url` | `MEDIA_ROOT`/`MEDIA_URL`, `static()` em `urls.py` e `{{ foto.url }}` (4.5) |
| Erro 403 ao enviar formulário | Falta `{% csrf_token %}` | Token dentro do `<form method="post">` (4.7) |
| Senha visível na barra de endereços | Formulário sem `method="post"` | Adicionar `method="post"` (4.6) |
| Login falha com credenciais certas | E-mail diferente do cadastrado ou senha sem hash | Conferir o cadastro; criar usuário pelo Admin, `createsuperuser` ou cadastro (4.8, 4.11) |
| Menu não muda após o login | `user.authenticated` sem o `is_` | `user.is_authenticated` (4.8) |
| Busca retorna tudo sempre | Teste da função em vez do termo | Testar o termo recebido (4.9) |
| Item repetido entre páginas | Paginação sem ordenação | `order_by` antes de paginar (4.9) |
| Erro 500 ao enviar campo vazio | Validação sem tratar valor ausente | Conferir ausência antes de validar (4.10) |
| Formulário válido mas nada salvo | Falta salvar antes de redirecionar | Salvar dentro do `if form.is_valid():` (4.11) |
| Milhares de arquivos para commitar | `.venv` entrou no Git | `.gitignore` com ponto na raiz e `git reset` (4.8) |
| Erro de conexão com PostgreSQL | Serviço parado, variáveis ausentes ou credenciais diferentes | Conferir serviço, variáveis `DB_*` neste terminal e banco/usuário criados (4.11) |
| `could not connect` na porta 5432 | Serviço do PostgreSQL parado ou contêiner desligado | Ligar o serviço (ou `docker compose up -d`) e tentar de novo (4.11) |
| `password authentication failed` | Servidor respondeu, mas usuário e senha não batem | Conferir usuário e senha criados no passo 2; não é a senha do `postgres` (4.11) |
| `relation "..." does not exist` ou `no such table` | Banco novo ou trocado, tabelas ainda não criadas nele | `python manage.py migrate` com as variáveis `DB_*` definidas neste terminal (4.11) |
| `No module named 'psycopg'` | Driver fora do `.venv` ativo | Ativar o `.venv` e instalar as dependências de novo (4.6) |
| `git push` recusado ou "nothing to commit" | Commit não feito, branch errada ou repositório à frente | Conferir `git status` (branch e arquivos) e fazer `git add` + `git commit` antes do `git push`; se recusar com "rejected / non-fast-forward", o repositório remoto tem commit que você não tem: rode `git pull --rebase`, resolva conflito se houver e envie de novo — nunca `git push --force` (4.8) |

---

Guia de estudo independente, sem vínculo oficial com o IF Goiano
nem com a Câmara Municipal de Goiânia. Curso oficial:
[Desenvolvimento Web com Python e Framework Django](https://mooc.ifgoiano.edu.br/enrol/index.php?id=394).
Material original sob licença MIT; curso, vídeos e marcas pertencem
aos respectivos titulares.

## 9. O que muda em relação ao material do curso

Aqui está, tema por tema, tudo que este guia e o repositório de
referência fazem de diferente em relação ao material do curso. Na
coluna "Material" vai o que a aula mostra. Na coluna "Referência",
o que você deve fazer.

### Ambiente e versões

| Tema | Material | Referência |
|---|---|---|
| Sistema e editor | Ubuntu 18.04 e PyCharm Edu | Windows 11 e VS Code, com extensões Python, Pylance e Django |
| Versões | Python 3.9.7, Django 3.2.7, PostgreSQL 13, todos fora de suporte | Python 3.12, Django 5.2 LTS, PostgreSQL 16 ou 17 quando usado |
| Driver de PostgreSQL | `psycopg2` | `psycopg[binary]`, o driver atual |
| Comandos | Linux: `python3`, `source venv/bin/activate`, `sudo apt-get` | PowerShell: `python`, `.venv\Scripts\Activate.ps1`, instaladores do Windows |
| Ambiente virtual | Supõe que o editor já criou | `.venv` criado por você, ativado a cada sessão, com liberação da ExecutionPolicy quando precisa |
| Dependências | Instaladas sem registro | `requirements.txt` com linhas curadas `Django>=5.2,<5.3` e `psycopg[binary]>=3.2,<4`, usado para recriar o ambiente; `.venv` nunca versionado |
| Banco padrão | PostgreSQL desde o início | SQLite por padrão, sem servidor de banco; PostgreSQL opcional, por variáveis de ambiente (`DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, `DB_PORT`), sem senha no código |
| Visual | Arquivos e estilo do pacote do curso | Material original: CSS próprio e leve, sem arquivos do curso e sem CDN |

### Estrutura e configuração

| Tema | Material | Referência |
|---|---|---|
| Estrutura do projeto | Projeto criado sem padronizar onde fica o `manage.py` | `manage.py` na raiz, pacote `academico` e apps `edu` e `comum` |
| Idioma e fuso | Padrão em inglês e UTC | `LANGUAGE_CODE = 'pt-br'` e `TIME_ZONE = 'America/Sao_Paulo'` desde o início |
| Templates | Dentro do app, depois movidos, com configuração repetida | `templates/` na raiz, compartilhado, com `DIRS` apontando para lá; um desenho só |
| Estáticos | Dentro do app, com `collectstatic` em desenvolvimento | `static/` na raiz; `collectstatic` e `STATIC_ROOT` só em produção |
| Mídia | Upload tratado junto dos estáticos | `media/` separado, com `MEDIA_ROOT`/`MEDIA_URL`; em desenvolvimento, servido pelo `static()`; em produção, pelo servidor web |
| Caminhos no settings | `os.path.join(BASE_DIR, ...)` | Operador `/` sobre `BASE_DIR`, forma atual |
| Segredos | Não tratados | `SECRET_KEY` de desenvolvimento marcada como tal; em uso real, variáveis de ambiente; `.env`, banco local e uploads fora do Git |
| Dados de exemplo | Cadastro manual pelo Admin | Comando `criar_cursos_exemplo`, com dados inventados, que você pode rodar de novo sem duplicar |

### Rotas, HTML e templates

| Tema | Material | Referência |
|---|---|---|
| Barra final das rotas | Rotas sem barra, que dão 404 com barra | Todas as rotas com barra no fim |
| Nomes de rota | Nomes variáveis e, em um trecho, sem aspas | Nomes padronizados e estáveis: `home`, `buscar`, `curso_detalhe`, `matricular`, `desmatricular`, `cadastro`, `login`, `logout`, `dashboard` |
| HTML | `lang="en"`, meta do Internet Explorer, tabela com `<td>` no cabeçalho, documento sem fechamento | HTML válido, `lang="pt-BR"`, `<th>` no cabeçalho, documento fechado |
| Herança e partials | Base quase vazio e cada página incluindo cabeçalho e rodapé; os dois mecanismos chamados de herança | O que é comum fica no `base.html` e a página filha preenche o bloco; herança (`extends`/`block`) é diferente de partial (`include`) |
| Linguagem de template | Chamada de "instrução Python no HTML" | Tratada pelo nome certo: linguagem de template do Django, com regras próprias |
| Links | Endereços escritos na mão e rótulo trocado em um exemplo | Links sempre por `{% url %}`, com o nome da rota e o rótulo conferido |

### Models e Admin

| Tema | Material | Referência |
|---|---|---|
| Representação do objeto | Sem `__str__`, a listagem mostra `Matricula object (1)` | `__str__` em todos os models |
| Admin | Registro simples, depois configuração | Classe de configuração com o decorador `@admin.register`, colunas, busca, filtro, paginação e `list_editable` onde cabe |
| Relacionamentos | Relação chamada de herança; caminho de volta mostrado pela classe e com nome pouco claro | `OneToOneField` e `ForeignKey` com o nome certo; `related_name` dizendo o que volta (`aluno`, `matriculas`), acessado pela instância |
| Campo opcional | Só `null=True`, e o formulário continua exigindo | `null=True, blank=True` juntos, para ser opcional de verdade |
| Upload | `upload_to` apontando para a pasta de estáticos | Upload em pasta de mídia (`ppc/`, `fotos/...`), fora de `static/` |
| Consultas | Listagem sem filtro nem ordem em alguns trechos | `filter(ativo=True).order_by('codigo')` como padrão de listagem |
| Valor padrão em migração | Texto vazio orientado para chave estrangeira | Limpar os registros de teste antes de migrar; chave estrangeira espera um identificador que existe |
| Matrícula duplicada | Sem trava | Restrição de unicidade no banco para o par aluno e curso, com tratamento na view |

### Autenticação e formulários de acesso

| Tema | Material | Referência |
|---|---|---|
| Login | Por e-mail, com consultas duplicadas e falha por `print` | E-mail traduzido para usuário em uma consulta só, mensagem genérica pelo framework de mensagens, sem revelar se o e-mail existe |
| Método e CSRF | Formulário de login sem `method="post"` e sem token em um trecho | POST com `{% csrf_token %}` desde que a tela é criada |
| Senha em registro | Imprimir e-mail e senha no terminal para conferir | Senha nunca impressa, mostrada ou registrada; a conferência é pelo comportamento da tela |
| Mensagens para o usuário | `print` no terminal | `messages.success`/`messages.error`, mostradas pelo partial `_alertas.html` |
| Logout | Por link GET | Somente POST, com token CSRF |
| Desmatrícula | Apagar por link GET, sem conferir autenticação | POST com confirmação, login exigido e conferência de que a matrícula é daquele aluno |
| Dashboard | Conferência manual e caminho de template errado em um trecho | `@login_required`, tratamento de quem não é aluno e caminho de template conferido |
| Nomes das views | `login` e `logout`, batendo de frente com o módulo de autenticação | `entrar`, `sair` e `cadastrar`, sem colisão |

### Busca, paginação, Forms e ModelForms

| Tema | Material | Referência |
|---|---|---|
| Busca | Teste da função em vez do termo; prints de depuração | Teste do termo, busca por descrição (e pelo código, com `Q`), sem prints |
| Paginação | Paginar sem garantir a ordem | Ordenar antes de paginar; `get_page` tratando página inválida |
| Tipos de campo | Tudo como texto, inclusive data e sexo | `DateField`, `ChoiceField` e os outros tipos próprios, com a validação e o controle certos |
| Validação com campo vazio | Quebra ao receber valor ausente | Conferência de ausência antes de validar, em telefone, data e nos outros campos |
| Importações de validação | `import *` | Importação pelo nome, a partir do módulo relativo |
| Campos do ModelForm | `__all__` com `exclude` | Lista explícita de campos |
| Senha no cadastro | Campo visível em um trecho e exibição para conferência sugerida | `PasswordInput` nos dois campos, confirmação conferida, senha guardada com hash e nunca mostrada |
| Salvamento | Criações separadas e confirmação renderizada no POST | Uma transação só para usuário e aluno, mensagem de sucesso e redirecionamento (Post/Redirect/Get) |
| Cadastro pronto | Não mencionado | `UserCreationForm` apresentado como a alternativa pronta do framework |
| CPF | Só dígitos, sem dígito verificador | Validação com os dígitos verificadores e um formato só para guardar; CPF só como identificador de estudo, sem dado real em testes |
| Telefone | Só dígitos, reprovando o formato digitado | Limpeza da pontuação antes de validar e de guardar |
| Data | Tratada como texto e mostrada em formato americano | `DateField`, com comparação entre datas e exibição em `d/m/Y` |

### Erros de digitação do material que quebravam o código

Estes foram corrigidos em todos os trechos deste guia e do
repositório, entre outros: aspas curvas em tags de template; nome de
rota sem aspas; função sem dois-pontos; laço `for` fechado com
`{% endif %}`; nome de rota grafado errado no redirecionamento
depois de salvar; caminho de template que não existe;
`user.authenticated` sem o `is_`; formato de data com o mês no lugar
dos minutos; `def` no lugar de `class` na definição do formulário;
widget de data que não existe; rótulos de nome e sobrenome trocados;
mensagem de senhas diferentes com texto de campo vazio; nomes de app
e de campo trocados no meio do texto; e endereço local escrito com
`https`, que não abre.

## `python` não é reconhecido ou abre a Microsoft Store

**Causa:** o Python ficou fora do PATH — a lista de pastas onde o Windows procura programas pelo nome.

**Correção, sem reinstalar:**

1. Fecha o VS Code.
2. Abre **Configurações → Aplicativos → Aplicativos instalados**, acha a entrada **Python 3.12** e clica nos três pontos → **Desinstalar/Alterar**. Calma: isso **não desinstala** — abre a tela de manutenção. Ou abre o instalador do Python 3.12 de novo.
3. Na tela de manutenção, clica em **Modify**.
4. Em **Optional Features**, confere o **Python Launcher** marcado. Clica em **Next**.
5. Em **Advanced Options**, marca **Add Python to environment variables**.
6. Antes de confirmar: instalação só pro seu usuário não deve pedir senha de administrador. Se pedir e você não tiver, **para e chama o TI/GSOF**.
7. Clica em **Install** pra confirmar a alteração.
8. Reabre o VS Code, abre um **terminal novo** (menu Terminal → Novo Terminal) e testa: `python --version`

**Resultado esperado:** `Python 3.12.x`.

> A caixinha **Add python.exe to PATH** só existe na primeira tela da instalação nova. No **Modify** ela não aparece igual — não procura ela lá. Não adianta só repetir o comando.

**Cola falada:** fora do PATH, Modify resolve — Optional Features, Next, Advanced Options.

[Voltar pra etapa: Preparar o computador](https://luisrenaato.github.io/django-ifgoiano-guia-concursados/capitulos/ambiente.html)

## PostgreSQL sem administrador: para aqui

**Sintoma:** o instalador do PostgreSQL — o banco de dados do curso e do SUAP — pede senha de administrador e você não tem.

**Causa:** PostgreSQL local precisa de instalação com permissão de administrador. Não existe PostgreSQL portable de iniciante.

**O que fazer:**

1. Para antes de baixar qualquer pacote.
2. Continua estudando em **SQLite** — o banco em arquivo local que já funciona sem instalar nada.
3. Chama o **TI/GSOF** mostrando esta página.
4. Não baixa zip/portable de outro site nem tenta contornar a permissão.

**Resultado esperado:** estudo segue em SQLite, sem travar, até o TI instalar o PostgreSQL com você.

> **Cola falada:** sem admin, SQLite segue — PostgreSQL espera o TI.

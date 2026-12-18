# Django (IF Goiano) — guia para concursados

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

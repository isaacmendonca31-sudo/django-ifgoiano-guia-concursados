# Guia Django

**Site: https://luisrenaato.github.io/django-ifgoiano-guia-concursados/**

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
o resultado que deve aparecer na tela e o bloco **Se der errado**. No fim, o
guia liga o que você aprende ao trabalho real com Python/Django, inclusive em
sistemas como o SUAP.

> **Aviso:** guia de estudo **independente**. Não é material oficial do
> IF Goiano nem da Câmara Municipal de Goiânia e não substitui o
> [curso oficial](https://mooc.ifgoiano.edu.br/enrol/index.php?id=394).
> Aqui não há vídeos, slides nem arquivos do curso: texto, código e CSS são
> próprios, sem depender de CDN.

| Computador | Celular | Busca pelo sintoma |
|---|---|---|
| ![Página inicial do guia no computador](assets-readme/home-desktop.png) | ![Página inicial do guia no celular](assets-readme/home-mobile.png) | ![Busca por "senha" no celular](assets-readme/busca-mobile.png) |

## O que tem aqui

| Parte | Para quê |
|---|---|
| [Mini site](https://luisrenaato.github.io/django-ifgoiano-guia-concursados/) | Ler por capítulos, buscar pelo sintoma, marcar progresso, certificado ao fechar os 8 capítulos |
| [GUIA.md](GUIA.md) | Passo a passo completo, avaliação do curso e adaptações |
| [etapas/](etapas/README.md) | O código como fica ao fim de cada módulo |
| [projeto-final/](projeto-final/) | Sistema completo, comentado e testado, para rodar e conferir |
| [site/](site/README.md) | Fonte e gerador do mini site (só biblioteca padrão do Python) |

## Capítulos

1. **Antes de começar** — curso de um lado, guia do outro; use as versões daqui.
2. **Preparar o computador** — VS Code, Python 3.12, Git e a `.venv` (a mochila do projeto).
3. **Primeira página** — rota chama, view responde, página aparece.
4. **Templates e Admin** — template desenha, contexto entrega, Admin cadastra.
5. **Modelos, cadastro e login** — model guarda no banco, tela mostra.
6. **Formulários e listas** — formulário confere, lista encontra, matrícula confirma.
7. **Avaliação e SUAP** — o curso ensina, o guia traduz, o SUAP é o próximo passo.
8. **Erros rápidos** — leia o erro, ache a linha, corrija uma coisa.

Todo capítulo segue o mesmo ritmo: **Faça agora → Resultado esperado → Se der
errado**, com quiz, cola falada e um "faça sozinho" concreto. Vídeos de código
real no VS Code entram nas seções certas de cada capítulo.

## Como usar

1. **Abra a aula** do curso, na ordem.
2. **Siga o capítulo** correspondente no mini site ou no GUIA.md.
3. **Confira o resultado esperado.** Não apareceu? Use o **Se der errado**
   daquele passo antes de avançar.
4. Ao fim de cada módulo, compare seu código com a etapa em
   [etapas/](etapas/README.md).

Você precisa de noções básicas de Python e HTML e de um Windows 11.
**Não precisa** saber Django, banco de dados ou Git.

## Como rodar o projeto final (Windows, PowerShell)

```powershell
cd projeto-final
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py criar_cursos_exemplo
python manage.py runserver
```

Abra <http://127.0.0.1:8000/>. Para parar: `Ctrl+C` no terminal. Erro ao
ativar a `.venv` geralmente é a política de execução do PowerShell:
`Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, uma vez, e ative de
novo. Para conferir tudo: `python manage.py test`.

O banco padrão é **SQLite** (arquivo local, sem servidor). **PostgreSQL** —
o banco do curso e do SUAP — é opcional: o projeto aceita `DB_ENGINE`,
`DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` e `DB_PORT`, e há um
`docker-compose.yml` só com ele. Nunca commite senha. Sem administrador para
instalar o PostgreSQL? Siga em SQLite e chame o TI — o passo a passo está no
[GUIA.md](GUIA.md).

## Estrutura

```text
├── GUIA.md          # passo a passo completo
├── site/            # fonte e gerador do mini site
├── docs/            # mini site gerado (GitHub Pages)
├── etapas/          # código ao fim de cada módulo/parte
└── projeto-final/   # sistema completo e executável
```

## Créditos e licença

Curso original **Desenvolvimento Web com Python e Framework Django**, do
IF Goiano — proposta de Mauro Soares de Lima (Edital 16/2021), professores
Douglas de França Alves, Frederico do Carmo Leite e Dorgival Fidellis de
Souza. Material, vídeos e atividades são do curso oficial. Este guia nasceu
do repositório do Isaac Mendonça e foi expandido com o mini site, os vídeos
por capítulo e as adaptações para Windows/VS Code.

Código e textos originais deste repositório sob [licença MIT](LICENSE) — ela
não cobre o curso do IF Goiano nem marcas de terceiros.

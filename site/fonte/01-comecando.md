## 1. Público, objetivo e pré-requisitos

[[video:cap1-antes-de-comecar.mp4]]

### Público

Este guia é para quem acabou de entrar no serviço público — e para
qualquer pessoa que vai trabalhar com sistemas web em Python e
Django, em especial com o SUAP (Sistema Unificado de Administração
Pública) — e vai fazer o curso do IF Goiano no Windows 11, com o VS
Code. Também serve se você já programa em outra linguagem e quer uma
primeira experiência prática e completa com Django.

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

Deixe a aula (vídeo ou texto) de um lado e este guia do outro. As
seções 4 e 6 seguem a ordem das aulas. Quando a aula fizer algo no
PyCharm ou no Ubuntu, procure o passo correspondente aqui e faça do
jeito Windows/VS Code. Na prática, a ideia é a mesma; só mudam o
lugar do clique e o comando.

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

A ideia aqui é você digitar o código junto com a aula e com este
guia. Use `etapas/` e `projeto-final/` para conferir e para
destravar quando algo não sair — não para copiar tudo sem ler. Os
arquivos do projeto final são comentados justamente para essa
conferência.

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

### Na Câmara: onde parar e chamar o TI

Se você está fazendo este guia num computador da Câmara, três regras
valem o curso inteiro:

- **Pediu senha de administrador? Para.** Não tente adivinhar, não
  use senha de colega e não baixe instalador alternativo de outro
  site. Chame o **TI/GSOF** e mostre a página em que você parou.
  Enquanto isso, o estudo segue em SQLite, que não pede instalação.
- **Bloqueio não se contorna.** Se a rede, o antivírus ou a política
  do computador barrar um download ou um site, isso é decisão da
  instituição, não um erro seu para driblar.
- **Segredo fora do Git.** `SECRET_KEY`, senha de banco e token
  nunca vão para o código versionado, print ou mensagem. Eles moram
  em variável de ambiente (`.env`, fora do Git) — e, em produção,
  quem cuida disso é a TI/GSOF.

E o limite mais importante: **estudo local não é produção**. O
`runserver` na sua máquina é para aprender. Publicar sistema,
mexer em banco real e fazer backup de verdade são rotinas da
equipe, com processo próprio.

## 3. Conceitos essenciais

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

### Palavras que você vai ver (sempre com o mesmo nome)

- **VS Code** — o editor onde você escreve o código.
- **Django** — o molde (framework) em Python que organiza o sistema web.
- **PATH** — a lista de pastas que o Windows consulta para achar um
  programa pelo nome.
- **Ambiente virtual (.venv)** — a mochila do projeto: pasta com as
  bibliotecas só deste projeto. É esse o nome usado no guia inteiro.
- **ORM** — a ponte que transforma classes Python em tabelas do banco.
- **SUAP** — o sistema administrativo usado na Câmara; este guia
  prepara você para ele.

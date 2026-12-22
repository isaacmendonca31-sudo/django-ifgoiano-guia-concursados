## 4. Ambiente no Windows 11 com VS Code


**Cola:** sem (.venv), não rodo comando do projeto.

[[video:cap2a-instalar-programas.mp4]]

**Faça agora:** instale o VS Code (User setup). No PowerShell, um comando por vez:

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

[[video:cap2b-mochila-conferir.mp4]]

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

Um **ambiente virtual (.venv)** — a mochila do projeto — é uma pasta com uma cópia isolada do Python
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

[[video:git-complementar.mp4]]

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

> **Seguindo na ordem? Pule esta subseção agora e volte depois do capítulo 3.** Os comandos `python manage.py ...` daqui só funcionam com o projeto já criado; antes disso, o padrão do guia é SQLite e nada aqui é necessário.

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
   SQLite também não migram sozinhos — crie o superuser (`createsuperuser`) e os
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

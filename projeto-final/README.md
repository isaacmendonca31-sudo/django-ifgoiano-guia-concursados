# Acadêmico — projeto final

Este é um sistema acadêmico simples, feito para estudo em Django 5.2. Ele
tem cursos, busca, cadastro de aluno (usuário + perfil), login por e-mail,
matrícula e desmatrícula, dashboard e admin. É a versão limpa e comentada do
projeto construído ao longo do curso, já com as correções aplicadas: logout
e desmatrícula só por POST, CPF com dígito verificador, mídia separada dos
arquivos estáticos e trava no banco contra matrícula duplicada.

## Como rodar

Abra o terminal na pasta deste projeto, que é a pasta onde fica o
`manage.py`, e rode:

```powershell
# Windows (PowerShell)
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py criar_cursos_exemplo
python manage.py runserver
```

```bash
# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py criar_cursos_exemplo
python manage.py runserver
```

Depois, abra http://127.0.0.1:8000/ no navegador. O
`criar_cursos_exemplo` cria 6 cursos ativos e 1 inativo, todos fictícios.
Se você rodar de novo, ele só atualiza os cursos, sem duplicar. Para entrar
no admin (`/admin/`), crie um administrador com
`python manage.py createsuperuser`.

Para rodar os testes: `python manage.py test`.

## Banco de dados: SQLite por padrão, PostgreSQL por ambiente

Sem você configurar nada, o projeto usa **SQLite**, num arquivo local
chamado `db.sqlite3`. Não precisa de servidor de banco. Para usar
**PostgreSQL**, defina as variáveis de ambiente abaixo antes de rodar os
comandos. O driver `psycopg` já está no `requirements.txt`:

| Variável      | Para quê                                             | Padrão          |
|---------------|------------------------------------------------------|-----------------|
| `DB_ENGINE`   | `sqlite` ou `postgresql`                             | `sqlite`        |
| `DB_NAME`     | Nome do banco (no SQLite, caminho do arquivo)        | `db.sqlite3` / `db_academico` |
| `DB_USER`     | Usuário do PostgreSQL                                | `postgres`      |
| `DB_PASSWORD` | Senha do PostgreSQL (só pelo ambiente, nunca no código) | vazio        |
| `DB_HOST`     | Endereço do servidor PostgreSQL                      | `localhost`     |
| `DB_PORT`     | Porta do PostgreSQL                                  | `5432`          |

Exemplo no PowerShell:

```powershell
$env:DB_ENGINE = "postgresql"
$env:DB_NAME = "db_academico"
$env:DB_USER = "postgres"
$env:DB_PASSWORD = "sua-senha"
$env:DB_HOST = "localhost"
$env:DB_PORT = "5432"
python manage.py migrate
```

Algumas ideias costumam se misturar. Vale separar:

- **SQL** é a linguagem que o banco entende (`SELECT`, `INSERT`...). Quem
  gera esse SQL é o Django, pelo ORM, a partir dos models. No dia a dia,
  você escreve `Curso.objects.filter(...)`, e não SQL na mão.
- **Banco** (SQLite ou PostgreSQL) é quem guarda os dados.
- **`runserver`** é o servidor de **desenvolvimento** do Django
  (http://127.0.0.1:8000/). Ele serve para você testar no seu computador.
  Ele não é o banco e não serve para produção.
- **Produção** não usa `runserver`. Ela usa um servidor de aplicação
  (ex.: Gunicorn/uWSGI) atrás de um servidor web (ex.: Nginx/Apache), com
  `DEBUG=False`, `ALLOWED_HOSTS` preenchido, `collectstatic` rodado e a
  pasta de mídia servida pelo servidor web. Neste projeto,
  `DJANGO_SECRET_KEY`, `DJANGO_DEBUG` e `DJANGO_ALLOWED_HOSTS` também vêm
  do ambiente.

## Estrutura

- `academico/` — as configurações do projeto (`settings.py`, `urls.py`).
- `edu/` — cursos e matrículas: home, busca, detalhe, matricular,
  desmatricular e o comando `criar_cursos_exemplo`.
- `comum/` — o aluno e a conta dele: cadastro, login, logout, dashboard e
  as validações de CPF e telefone.
- `templates/` — o HTML usado em várias páginas (`base.html`, `partials/`,
  `edu/`, `comum/`).
- `static/` — o CSS próprio e o avatar padrão. Arquivo enviado pela pessoa
  (foto, PPC) vai para `media/`, que fica fora do Git.

Rotas principais: `/` (home), `/buscar/`, `/cursos/<id>/`,
`/cursos/<id>/matricular/`, `/comum/cadastro/`, `/comum/login/`,
`/comum/logout/` (só POST), `/comum/dashboard/` e `/admin/`.

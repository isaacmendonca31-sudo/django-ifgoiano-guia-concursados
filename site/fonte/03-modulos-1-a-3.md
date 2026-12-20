**Cola:** rota chama, view responde, página aparece.

**Neste capítulo:** você cria o projeto `academico`, o app `edu` e a primeira página — o comando de criar o projeto está no Módulo 1, passo 1, rode ele uma vez só, lá.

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

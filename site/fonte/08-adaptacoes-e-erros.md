**Cola:** leia o erro, ache a linha, corrija uma coisa.

**Faça agora:** copie só o nome do erro e busque aqui.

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

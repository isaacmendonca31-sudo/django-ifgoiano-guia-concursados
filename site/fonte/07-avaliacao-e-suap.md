## 7. Avaliação do curso

### 7.1 Critérios de avaliação: nota de 1 a 5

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

### 7.2 Notas por módulo e parte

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

### 7.3 Pontos fortes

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

### 7.4 Limitações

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

### 7.5 Quem deve fazer o curso — e quem não deve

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

### 7.6 Veredito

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

Cola: “banco guarda, Git lembra — senha nunca no código; sem admin, não baixo”.

## Regra de parada
Sem senha de administrador: para antes de baixar PostgreSQL, segue em SQLite e chama TI/GSOF com a página aberta. Não existe PostgreSQL portable de iniciante. Com admin/TI ou máquina própria, segue.

## Termos traduzidos
Backup lógico = cópia dos dados em arquivo. Serviço = programa que roda sozinho no Windows. Porta 5432 = número onde o PostgreSQL escuta. Privilégio mínimo = permissão só do necessário. Driver = tradutor Django↔banco. Variável de ambiente = valor na sessão do terminal, fora do código. Commit = salvar uma versão no histórico.

## PostgreSQL com admin/TI
1. Antes: projeto em SQLite rodando, `(.venv)` no prompt, cópia da pasta. Resultado: servidor sobe e página abre.
2. Instalador oficial EDB com TI/admin, telas: Welcome → Installation Directory → Select Components → Data Directory → Password/Retype Password → Port 5432 → Advanced Options/Locale → Pre Installation Summary → Finish. Senha vale para superusuário e conta de serviço `postgres`; guardar no cofre da Câmara. Instalador não mexe no PATH. Provas: serviço em execução e pgAdmin conecta. Como o instalador não mexe no PATH, `psql` pode não responder no terminal: isso não prova falha; conferir por pgAdmin/serviço ou, com TI, pelo caminho completo do `psql.exe`.
3. pgAdmin clique a clique: abrir pgAdmin → conectar servidor local → Login/Group Roles → Create → Login/Group Role → Name `academico_estudo` → Definition: Password com TI/cofre → Privileges: Can login Yes; Superuser No; Create DB No; Create roles No → Save. Databases → Create → Database → Database `academico_estudo`, Owner `academico_estudo`, Encoding UTF8 → Save. Resultado: banco/usuário na árvore, conexão de estudo funciona, privilégio mínimo conferido.
4. Driver, terminal com `(.venv)`:
```powershell
python -m pip install "psycopg[binary]"
```
Registrar manualmente em `requirements.txt` só a linha curada `psycopg[binary]>=3.2,<4`. Nunca `pip freeze > requirements.txt`.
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
Esperado: `sqlite ...db.sqlite3 None` e check sem erro. Dados não migram sozinhos entre bancos.
Quiz: instalador pede admin e você não tem: A baixa zip; B para, segue SQLite e chama TI; C usa senha de outro. Gabarito B. Feedback: permissão não se contorna.
Faça sozinho: provar troca SQLite→PostgreSQL→SQLite sem mostrar senha/caminho pessoal e explicar por que senha não vai no código.

## Erros sintoma → causa → correção
- `password authentication failed` → senha/usuário errados → conferir pgAdmin e redigitar com `Read-Host -AsSecureString`, nunca comum.
- `could not connect` → serviço parado/porta errada → Serviços e `DB_PORT=5432`; sem admin, TI.
- `database does not exist` → banco/nome errado → pgAdmin ou `DB_NAME`.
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

# Checklist de produção — conteúdo executável

Fronteira: Isto não autoriza publicar. Cola: segredo fora do código, DEBUG desligado, host nomeado, check sem aviso, publicar só com TI.

## ESTUDO
- `python manage.py check --deploy` — onde: terminal com `(.venv)`, projeto de estudo. Resultado literal esperado: `System check identified no issues (0 silenced).` Se vier aviso, ler o nome do aviso e parar; desfazer: nada foi alterado.
- runserver fora de produção — onde: não se edita em `settings.py`; runserver é servidor de estudo local. Resultado: você continua estudando local; publicação só com TI/GSOF. Desfazer: Ctrl+C encerra o runserver.
- TIME_ZONE America/Sao_Paulo — onde: `settings.py`, linha `TIME_ZONE`. Resultado: datas/horas no fuso de Goiânia. Desfazer: voltar a linha anterior no estudo e rodar `check`.

## ANTES DE PUBLICAR
- SECRET_KEY por ambiente, fora do Git — onde: variável `DJANGO_SECRET_KEY` na sessão/cofre, `settings.py` só lê do ambiente. Resultado: nenhum valor no código/Git. Desfazer/vazou: gerar outra pelo passo do capítulo PG/Git e trocar no cofre.
- DEBUG desligado — onde: ambiente de publicação com TI, nunca no estudo local sem entender. Resultado: erro não mostra bastidor para visitante. Desfazer: só TI volta em ambiente controlado.
- ALLOWED_HOSTS sem wildcard — onde: `settings.py`/ambiente com TI. Resultado: só host nomeado entra; `*` qualquer endereço é proibido. Desfazer: corrigir o nome com TI.
- STATIC_ROOT e collectstatic — onde: terminal, com TI antes de publicar. Resultado: CSS/imagens reunidos na pasta gerada. Desfazer: apagar pasta gerada no estudo.

## SÓ TI/GSOF
- Senha do banco como segredo — onde: cofre da Câmara, nunca código/print/chat. Resultado: concursado não vê nem copia. Desfazer: TI troca a senha.
- Backup antes de publicar — onde: rotina da TI/GSOF. Resultado: cópia restaurável confirmada pela TI. Desfazer: TI restaura; concursado não apaga backup.

Detalhe Batedor: avisos possíveis `security.W009` chave fraca, `W018` DEBUG, `W020` ALLOWED_HOSTS vazio; HTTPS/cookies depois de domínio real. Saída limpa não autoriza publicar. Backup PostgreSQL é `pg_dump` datado fora do código, com TI; `dumpdata` não substitui backup.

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

## check --deploy — a conferência antes de publicar
**[Antes de publicar — você]**
- **O que é:** o Django conferindo as configurações.
- **Onde:** terminal, na pasta do projeto.
- **Primeiro ele aponta:** chave fraca, DEBUG ligado, host vazio.
- **Depois:** HTTPS e cookies, só com domínio real.
- **Resultado esperado:** `System check identified no issues (0 silenced).`
- **Check sem aviso é um item do checklist. Não autoriza publicar.**
- **Desfazer:** nada muda; é só conferência.

## TIME_ZONE — o fuso horário do sistema
**[Estudo — você]**
- **O que é:** o relógio que o sistema usa.
- **Onde:** `settings.py`, o arquivo de configurações.
- **Resultado esperado:** `America/Sao_Paulo`.
- **Desfazer:** volta a linha anterior e salva.

## SECRET_KEY — a chave secreta do sistema
**[Antes de publicar — você]**
- **O que é:** a chave que protege sessões e senhas.
- **Onde:** variável de ambiente, fora do código.
- **Resultado esperado:** nenhuma chave escrita no projeto.
- **Desfazer:** gera outra; a antiga não volta.

## DEBUG — o modo de mostrar erros
**[Antes de publicar — você]**
- **O que é:** ligado, mostra o erro pra qualquer um.
- **Onde:** variável de ambiente, fora do código.
- **Resultado esperado:** desligado fora do estudo.
- **Desfazer:** liga de novo só no seu computador.

## Senha do banco — o segredo do PostgreSQL
**[Antes de publicar — você]**
- **O que é:** a senha que abre o banco de dados.
- **Onde:** variável de ambiente e cofre.
- **Resultado esperado:** nunca no código nem no Git.
- **Desfazer:** troca a senha com o TI/GSOF.

## Backup — a cópia de segurança dos dados
**[Só TI/GSOF]**
- **O que é:** cópia pra recuperar se algo quebrar.
- **Onde:** lugar definido pelo TI/GSOF.
- **Resultado esperado:** cópia feita, restauração testada.
- **Backup sem restauração testada é promessa.**
- **Desfazer:** restaurar é com o TI/GSOF.

## Fecho

> **Cola falada, de novo em voz alta:** banco guarda, Git lembra — senha nunca no código.

## Só pro Construtor — respostas escondidas, nunca visíveis

- Antes de fechar: pela prova do banco ativo do capítulo: sem variáveis DB_* na sessão, é SQLite; com elas, PostgreSQL.
- Lembre amanhã: na variável de ambiente da sessão e no cofre; nunca no código, no Git, em print ou em arquivo do projeto.
- Regra: resposta só aparece depois do clique. Nada em título, tooltip ou texto visível.

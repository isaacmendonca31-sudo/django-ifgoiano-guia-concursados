**Cola:** model guarda, tela mostra, cadastro e login entram aqui (Parte 4.6).

**Neste capítulo:** você cria o app `comum` e liga aluno, curso e matrícula — o comando de criar o app está na Parte 4.4, passo 1, rode ele uma vez só, lá.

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

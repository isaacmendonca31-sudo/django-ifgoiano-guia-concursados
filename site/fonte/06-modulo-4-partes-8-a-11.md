### Parte 4.8 Autenticação, dashboard, matrícula e desmatrícula

[[video:cap6-formularios-listas.mp4]]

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

     Na view, confira antes se a pessoa já está matriculada e avise
     com uma mensagem, sem erro 500:

     ```python
     if aluno.matriculas.filter(curso=curso).exists():
         messages.warning(request, 'Você já está matriculado neste curso.')
         return redirect('curso_detalhe', curso_id=curso.pk)
     ```

     E crie a matrícula já com número gerado, como no projeto-final
     (função `gerar_numero_matricula`, que monta ano + id do aluno +
     id do curso e tenta um sufixo se colidir):

     ```python
     Matricula.objects.create(
         aluno=aluno, curso=curso,
         matricula=gerar_numero_matricula(aluno, curso),
         observacao=observacao)
     ```

     Cuidado com o atalho `get_or_create` sem `defaults`: ele cria o
     registro sem número, grava `matricula=''` e a segunda matrícula
     de qualquer pessoa estoura o `unique=True` do campo, com erro
     500. Em sistema real, número oficial vem de uma sequência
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

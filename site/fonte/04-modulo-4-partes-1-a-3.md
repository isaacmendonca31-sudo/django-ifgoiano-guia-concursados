**Cola:** template desenha, contexto entrega, Admin cadastra.

**Faça agora:** crie `templates/edu/home.html` na raiz.

[[video:cap4a-templates.mp4]]

### Parte 4.1 Herança, partials, contexto e URLs nomeadas

O módulo 4 é o módulo grande do curso. Ele começa otimizando os
templates e segue por Admin, modelos e relacionamentos,
autenticação, busca, mensagens, paginação e formulários, até o
cadastro completo salvo no banco. Aqui, ele está dividido em partes
de 4.1 a 4.11, na ordem do material.

**Objetivo:** fazer os links pelo nome da rota, reaproveitar HTML
com herança e partials e mandar dados da view para o template, pelo
contexto.

**Arquivos:** `templates/base.html` (novo),
`templates/partials/_header.html` (novo), `templates/edu/home.html`,
`edu/views.py`, `edu/urls.py`. Conferência:
[`etapas/modulo-04-01/README.md`](etapas/modulo-04-01/README.md) e
[`etapas/modulo-04-01/codigo/`](etapas/modulo-04-01/codigo/); versão
final em [`projeto-final/templates/base.html`](projeto-final/templates/base.html)
e [`projeto-final/templates/partials/_header.html`](projeto-final/templates/partials/_header.html).

**Passos:**

1. No menu, nada de `href="index.html"` nem `href="#"`. Use a tag
   `url` com o nome da rota e aspas retas — o material traz aspas
   curvas, e elas quebram o template:

   ```html
   <li><a href="{% url 'home' %}">Início</a></li>
   ```
2. Crie `templates/base.html` com tudo que as páginas têm em comum:
   o `head` com os CSS, o cabeçalho, o rodapé, os scripts e, no meio,
   o bloco onde cada página entra:

   ```html
   {% load static %}
   <!DOCTYPE html>
   <html lang="pt-BR">
   <head>
       <meta charset="UTF-8">
       <title>{% block title %}Sistema de Matrículas{% endblock %}</title>
       <!-- CSS e favicon comuns -->
   </head>
   <body>
       {% include 'partials/_header.html' %}

       {% block content %}
       {% endblock %}

       <!-- rodapé e scripts comuns -->
   </body>
   </html>
   ```

   Aqui vai uma correção de rumo em relação à aula. No material, o
   `base.html` fica quase vazio e cada página inclui cabeçalho e
   rodapé dentro do bloco. O desenho que funciona bem quando o
   sistema cresce é o contrário, como acima: o que é comum mora no
   base, e a página filha só preenche o bloco. Do jeito da aula, cada
   página nova repete os mesmos includes.
3. Recorte o cabeçalho para `templates/partials/_header.html`. O
   sublinhado no nome indica que é um trecho reutilizável, não uma
   página. E repare: partial que usa arquivo estático começa com o
   próprio `{% load static %}`.
4. Transforme `templates/edu/home.html` em página filha:

   ```html
   {% extends 'base.html' %}

   {% block content %}
   <section>
       <div class="container">
           Conteúdo da página inicial
       </div>
   </section>
   {% endblock %}
   ```

   Para fixar o vocabulário: **herança** é `{% extends %}` com
   `{% block %}`; **partial** é `{% include %}` de um trecho. O
   material chama os dois de herança, mas são coisas diferentes, que
   se complementam.
5. Envie dados dinâmicos pelo contexto, o terceiro parâmetro do
   `render()`:

   ```python
   def home(request):
       dados = {'escola': 'IF Goiano', 'estado': 'Goiás'}
       return render(request, 'edu/home.html', dados)
   ```

   No template, `{{ escola }} - {{ estado }}` imprime os valores.
   Para vários itens, mande uma lista ou um dicionário e percorra com
   `{% for %}`. Em dicionário, `dados_dos_institutos.items` entrega
   cada par de chave e valor.

**Resultado esperado:** a página inicial com cabeçalho, menu e
rodapé vindos do base, o link do menu funcionando e os dados do
contexto impressos na página. Com isso, fecha o ciclo rota → view →
template com dados.

**Se der errado:** `NoReverseMatch` ao abrir a página geralmente é
`{% url %}` com um nome que não existe nas rotas, ou com aspas curvas
coladas do material. Confira o nome cadastrado em `edu/urls.py` e
troque as aspas por aspas retas.

[[video:cap4b-admin.mp4]]

### Parte 4.2 Admin, dados e página de detalhe

**Objetivo:** criar o primeiro model, cadastrar registros pelo
Admin, listar os dados na página inicial e abrir uma página de
detalhe para cada registro.

**Arquivos:** `edu/models.py`, `edu/admin.py`, `edu/views.py`,
`edu/urls.py`, `templates/edu/home.html`. Conferência:
[`etapas/modulo-04-02/README.md`](etapas/modulo-04-02/README.md) e
[`etapas/modulo-04-02/codigo/`](etapas/modulo-04-02/codigo/).

**Passos:**

1. Defina o model `Matricula` em `edu/models.py`, na forma inicial do
   curso (ele evolui nas partes 4.4 e 4.5):

   ```python
   from django.db import models


   class Matricula(models.Model):
       matricula = models.CharField('Matrícula', max_length=20, unique=True)
       nome_aluno = models.CharField('Nome do aluno', max_length=120)
       curso = models.CharField('Curso', max_length=120)
       data_matricula = models.DateField('Data da matrícula', auto_now_add=True)

       class Meta:
           verbose_name = 'Matrícula'
           verbose_name_plural = 'Matrículas'
           ordering = ('nome_aluno',)

       def __str__(self):
           return f'{self.matricula} - {self.nome_aluno}'
   ```

   O método `__str__` define como o objeto aparece nas listas e no
   Admin. Sem ele, o registro aparece como `Matricula object (1)`,
   que não diz nada para ninguém.
2. Gere e aplique a migration:

   ```powershell
   python manage.py makemigrations
   python manage.py migrate
   ```

   O `makemigrations` escreve a receita e o `migrate` cria a tabela
   (`edu_matricula`) no banco.
3. Registre o model no Admin, em `edu/admin.py`:

   ```python
   from django.contrib import admin

   from .models import Matricula


   admin.site.register(Matricula)
   ```
4. Crie o usuário administrador e teste o CRUD (criar, ler,
   atualizar, apagar) no painel:

   ```powershell
   python manage.py createsuperuser
   ```

   Informe nome de usuário, e-mail completo e senha. A senha que
   você digita não aparece na tela; é assim mesmo, não travou.
   Depois, com o servidor rodando, abra
   `http://127.0.0.1:8000/admin/`, cadastre uma matrícula em
   "+ Adicionar", salve, edite e apague uma de teste.
5. Liste os dados na página inicial. Em `edu/views.py`:

   ```python
   from .models import Matricula


   def home(request):
       matriculas = Matricula.objects.all()
       return render(request, 'edu/home.html', {'matriculas': matriculas})
   ```

   No template, proteja a lista com `{% if matriculas %}` e percorra
   com `{% for matricula in matriculas %}`, imprimindo
   `{{ matricula.nome_aluno }}`. Atenção aqui: o material fecha o
   `for` com `{% endif %}` por engano. O certo é `{% endfor %}`.
6. Crie a página de detalhe de cada matrícula. A rota vai em
   `edu/urls.py`. Repare que nome de rota é texto, entre aspas; o
   material escreve sem aspas, e isso quebra:

   ```python
   path('matriculas/<int:matricula_id>/', views.matricula_detalhe,
        name='matricula_detalhe'),
   ```

   A view vai em `edu/views.py`, com `get_object_or_404` para
   responder 404 quando o registro não existe, em vez de erro 500:

   ```python
   from django.shortcuts import get_object_or_404, render
   from django.utils import timezone


   def matricula_detalhe(request, matricula_id):
       matricula = get_object_or_404(Matricula, pk=matricula_id)
       dados = {'matricula': matricula, 'data_acesso': timezone.now()}
       return render(request, 'edu/matricula_detail.html', dados)
   ```

   No template da lista, o link leva o identificador:
   `<a href="{% url 'matricula_detalhe' matricula.id %}">`. Para a
   data formatada, use `{{ data_acesso|date:"d/m/Y H:i:s" }}`.
   Repare que minutos são `i`, e não `m` como no material: `H:m:s`
   imprime o mês no lugar dos minutos.

   Esta rota de detalhe da matrícula é o exercício desta parte. No
   projeto final, o detalhe passa a ser o do curso
   (`curso_detalhe`, parte 4.8), e esta rota sai.

**Resultado esperado:** o Admin com os blocos de autenticação e de
matrículas, o CRUD funcionando, a página inicial listando as
matrículas cadastradas e cada item abrindo a sua página de
detalhe.

**Se der errado:**

- O item salvo aparece como `Matricula object (1)`: falta o
  `__str__` do passo 1.
- `NoReverseMatch` em qualquer página: algum `{% url %}` ficou sem o
  identificador que a rota exige. Ou você passa o identificador, ou
  tira o link.
- O `makemigrations` responde "No changes detected": o model não foi
  salvo, o app está fora do `INSTALLED_APPS` ou o comando rodou fora
  da pasta do `manage.py`.

### Parte 4.3 Admin: colunas, busca, filtros e paginação

**Objetivo:** configurar a listagem do Admin com colunas, busca,
filtro e paginação.

**Arquivos:** `edu/admin.py`. Conferência:
[`etapas/modulo-04-03/README.md`](etapas/modulo-04-03/README.md) e
[`etapas/modulo-04-03/codigo/`](etapas/modulo-04-03/codigo/); versão
final em [`projeto-final/edu/admin.py`](projeto-final/edu/admin.py).

**Passos:**

1. Substitua o registro simples pela classe de configuração:

   ```python
   from django.contrib import admin

   from .models import Matricula


   @admin.register(Matricula)
   class AdminMatriculas(admin.ModelAdmin):
       list_display = ('id', 'matricula', 'nome_aluno')
       list_display_links = ('id', 'matricula')
       search_fields = ('nome_aluno', 'matricula')
       list_filter = ('curso',)
       list_per_page = 25
   ```

   O `list_display` escolhe as colunas, o `list_display_links` diz
   quais colunas viram link para o detalhe, o `search_fields` cria o
   campo de busca, o `list_filter` cria o filtro lateral e o
   `list_per_page` cuida da paginação. O decorador `@admin.register`
   é a forma atual de registrar e equivale a
   `admin.site.register(Matricula, AdminMatriculas)`.
2. Recarregue `http://127.0.0.1:8000/admin/` e confira a lista
   legível, a busca no topo e o filtro à direita. A paginação só
   aparece quando há mais itens do que o `list_per_page`. O material
   usa 2 por página para testar, mas no uso real isso é pouco; por
   isso, 25 acima.

**Resultado esperado:** listagem do Admin com colunas nomeadas, busca
funcionando e filtro por curso.

**Se der errado:** `search_fields = ('nome_aluno')`, sem vírgula,
não é tupla: é só o texto entre parênteses, e a busca quebra ou se
comporta mal. Tupla de um item só precisa da vírgula:
`('nome_aluno',)`. E o nome de campo em qualquer dessas listas
precisa ser exatamente o nome do campo no model, senão o Django
levanta `FieldError` ao subir.

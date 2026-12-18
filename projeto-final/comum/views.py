"""
Views de conta: cadastro, login, logout e dashboard.

Os nomes das funções (cadastrar, entrar, sair) evitam colidir com
login/logout do django.contrib.auth importados aqui — chamar a view
de `login` faria uma função sobrescrever a outra. Os nomes das
rotas, esses sim, são cadastro/login/logout/dashboard.
"""

from django.contrib import messages
from django.contrib.auth import authenticate, get_user_model
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError, transaction
from django.shortcuts import redirect, render
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import AlunoForm, LoginForm, UserForm
from .models import Aluno

User = get_user_model()


def obter_aluno(user):
    """Devolve o Aluno do usuário, ou None se ele não tiver perfil.

    Nem todo usuário é aluno (o administrador, por exemplo), então
    acessar user.aluno direto pode dar erro. Deixando a checagem
    aqui, não precisa repetir try/except em cada view.
    """
    if not user.is_authenticated:
        return None
    try:
        return user.aluno
    except Aluno.DoesNotExist:
        return None


def cadastrar(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form_user = UserForm(request.POST)
        # request.FILES carrega a foto; sem ele, upload nenhum chega.
        form_aluno = AlunoForm(request.POST, request.FILES)
        if form_user.is_valid() and form_aluno.is_valid():
            dados = form_user.cleaned_data
            try:
                # Transação: ou cria usuário E aluno, ou não cria
                # nada. Sem isso, uma falha no meio deixaria um
                # usuário órfão, sem perfil de aluno.
                with transaction.atomic():
                    # create_user guarda a senha com hash, nunca em
                    # texto puro — e ela não é exibida em tela nenhuma.
                    user = User.objects.create_user(
                        username=dados['username'],
                        email=dados['email'],
                        password=dados['password'],
                        first_name=dados['first_name'],
                        last_name=dados['last_name'],
                    )
                    aluno = form_aluno.save(commit=False)
                    aluno.user = user
                    aluno.save()
            except IntegrityError:
                # Corrida entre dois cadastros simultâneos com o
                # mesmo CPF/e-mail: o banco barra o segundo.
                messages.error(
                    request,
                    'Não foi possível concluir o cadastro. '
                    'Confira os dados e tente novamente.',
                )
            else:
                messages.success(
                    request, 'Cadastro realizado. Agora faça login.'
                )
                # Redirect depois do POST (Post/Redirect/Get):
                # atualizar a página não cadastra de novo.
                return redirect('login')
    else:
        form_user = UserForm()
        form_aluno = AlunoForm()

    return render(
        request,
        'comum/cadastro.html',
        {'form_user': form_user, 'form_aluno': form_aluno},
    )


def entrar(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email'].strip().lower()
            senha = form.cleaned_data['password']
            # O Django autentica por username; a tela pede e-mail,
            # então traduzimos e-mail -> usuário antes de autenticar.
            usuario = (
                User.objects.filter(email__iexact=email).order_by('id').first()
            )
            user = None
            if usuario is not None:
                user = authenticate(
                    request, username=usuario.username, password=senha
                )
            if user is not None:
                auth_login(request, user)
                messages.success(
                    request,
                    f'Bem-vindo(a), {user.first_name or user.username}.',
                )
                # Respeita o ?next= do @login_required, mas só para
                # endereços do próprio site (nada de redirect aberto).
                destino = request.POST.get('next') or request.GET.get('next')
                if destino and url_has_allowed_host_and_scheme(
                    destino, allowed_hosts={request.get_host()}
                ):
                    return redirect(destino)
                return redirect('dashboard')
            # Erro genérico de propósito: dizer "e-mail não cadastrado"
            # entrega para qualquer pessoa quais e-mails têm conta.
            messages.error(request, 'E-mail ou senha inválidos.')
    else:
        form = LoginForm()

    return render(
        request,
        'comum/login.html',
        {'form': form, 'next': request.GET.get('next', '')},
    )


@require_POST
def sair(request):
    """Logout só por POST: um link GET poderia ser disparado por
    outro site (ex.: uma imagem apontando para a URL de logout)."""
    auth_logout(request)
    messages.success(request, 'Você saiu da sua conta.')
    return redirect('home')


@login_required
def dashboard(request):
    aluno = obter_aluno(request.user)
    matriculas = []
    if aluno is not None:
        # select_related traz o curso junto numa consulta só, em vez
        # de uma consulta extra por matrícula ao exibir a lista.
        matriculas = (
            aluno.matriculas.select_related('curso')
            .order_by('-data_matricula', '-id')
        )
    return render(
        request,
        'comum/dashboard.html',
        {'aluno': aluno, 'matriculas': matriculas},
    )

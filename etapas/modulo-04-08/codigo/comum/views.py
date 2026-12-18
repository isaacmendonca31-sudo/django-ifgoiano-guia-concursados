"""Autenticação por e-mail, logout e dashboard protegida."""

from django.contrib.auth import authenticate, get_user_model, login as auth_login
from django.contrib.auth import logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

User = get_user_model()


def login(request):
    erro = None
    if request.method == "POST":
        email = request.POST.get("email", "").strip()
        senha = request.POST.get("senha", "")
        # O Django autentica por username: primeiro a gente acha
        # quem é o dono do e-mail.
        usuario = User.objects.filter(email__iexact=email).first()
        if usuario is not None:
            autenticado = authenticate(
                request, username=usuario.username, password=senha
            )
            if autenticado is not None:
                auth_login(request, autenticado)
                return redirect("dashboard")
        erro = "E-mail ou senha inválidos."
    return render(request, "comum/login.html", {"erro": erro})


def logout(request):
    if request.method == "POST":
        auth_logout(request)
    return redirect("home")


@login_required(login_url="login")
def dashboard(request):
    matriculas = (
        request.user.aluno.matriculas.select_related("curso")
        .order_by("-criada_em")
    )
    return render(
        request, "comum/dashboard.html", {"matriculas": matriculas}
    )

"""Cadastro completo: salva User (senha com hash) e Aluno ligado."""

from django.contrib import messages
from django.db import transaction
from django.shortcuts import redirect, render

from .forms import AlunoForm, UserForm


def cadastro(request):
    if request.method == "POST":
        user_form = UserForm(request.POST)
        aluno_form = AlunoForm(request.POST, request.FILES)
        if user_form.is_valid() and aluno_form.is_valid():
            with transaction.atomic():
                usuario = user_form.save(commit=False)
                # O username interno sai do e-mail; o login continua sendo por e-mail.
                usuario.username = usuario.email
                usuario.set_password(user_form.cleaned_data["senha"])
                usuario.save()
                aluno = aluno_form.save(commit=False)
                aluno.usuario = usuario
                aluno.save()
            messages.success(
                request, "Cadastro concluído. Entre com seu e-mail e senha."
            )
            return redirect("login")
    else:
        user_form = UserForm()
        aluno_form = AlunoForm()
    contexto = {"user_form": user_form, "aluno_form": aluno_form}
    return render(request, "comum/cadastro.html", contexto)

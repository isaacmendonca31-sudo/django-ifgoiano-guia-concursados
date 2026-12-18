"""Views das páginas do aluno (ainda só exibem os templates)."""

from django.shortcuts import render


def cadastro(request):
    return render(request, "comum/cadastro.html")


def login(request):
    return render(request, "comum/login.html")


def dashboard(request):
    # A proteção (só entra logado) chega na parte 4.8.
    return render(request, "comum/dashboard.html")

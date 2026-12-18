"""Views que mandam dados para o template (isso é o contexto)."""

from django.shortcuts import render


def home(request):
    contexto = {
        "titulo_pagina": "Cursos disponíveis",
        "mensagem": "Escolha um curso para se matricular.",
    }
    return render(request, "edu/home.html", contexto)


def cadastro(request):
    # Nesta fase é só a página; o formulário de verdade vem em 4.6+.
    return render(request, "edu/cadastro.html")

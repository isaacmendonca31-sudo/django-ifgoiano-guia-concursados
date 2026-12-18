"""Home listando registros e página de detalhe por id."""

from django.shortcuts import get_object_or_404, render

from .models import Matricula


def home(request):
    matriculas = Matricula.objects.all().order_by("-criada_em")
    return render(request, "edu/home.html", {"matriculas": matriculas})


def matricula_detalhe(request, matricula_id):
    # get_object_or_404: se o id não existir, responde 404 (não quebra).
    matricula = get_object_or_404(Matricula, pk=matricula_id)
    return render(request, "edu/detalhe.html", {"matricula": matricula})


def cadastro(request):
    # Nesta fase é só a página; o formulário de verdade vem em 4.6+.
    return render(request, "edu/cadastro.html")

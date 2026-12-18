"""Home listando só cursos ativos, ordenados pelo nome."""

from django.shortcuts import get_object_or_404, render

from .models import Curso


def home(request):
    cursos = Curso.objects.filter(ativo=True).order_by("nome")
    return render(request, "edu/home.html", {"cursos": cursos})


def curso_detalhe(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    return render(request, "edu/curso_detalhe.html", {"curso": curso})

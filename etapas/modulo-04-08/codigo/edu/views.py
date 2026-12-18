"""Matricular e desmatricular (ações POST, só para quem está logado)."""

from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Curso, Matricula


@login_required(login_url="login")
@require_POST
def matricular(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    # get_or_create evita matrícula duplicada se clicar duas vezes.
    Matricula.objects.get_or_create(aluno=request.user.aluno, curso=curso)
    return redirect("dashboard")


@login_required(login_url="login")
@require_POST
def desmatricular(request, curso_id):
    # Filtra pelo aluno da sessão: ninguém desmatricula outra pessoa.
    Matricula.objects.filter(
        aluno=request.user.aluno, curso_id=curso_id
    ).delete()
    return redirect("dashboard")


def home(request):
    cursos = Curso.objects.filter(ativo=True).order_by("nome")
    return render(request, "edu/home.html", {"cursos": cursos})


def curso_detalhe(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    return render(request, "edu/curso_detalhe.html", {"curso": curso})

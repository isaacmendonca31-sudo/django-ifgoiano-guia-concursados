"""Busca por GET, paginação na home e mensagens nas ações."""

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Curso, Matricula


def home(request):
    cursos = Curso.objects.filter(ativo=True).order_by("nome")
    paginador = Paginator(cursos, 6)  # 6 cursos por página
    pagina = paginador.get_page(request.GET.get("pagina"))
    return render(request, "edu/home.html", {"pagina": pagina})


def buscar(request):
    termo = request.GET.get("q", "").strip()
    cursos = Curso.objects.filter(ativo=True)
    if termo:
        cursos = cursos.filter(nome__icontains=termo)
    contexto = {"cursos": cursos.order_by("nome"), "termo": termo}
    return render(request, "edu/buscar.html", contexto)


@login_required(login_url="login")
@require_POST
def matricular(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    _, criada = Matricula.objects.get_or_create(
        aluno=request.user.aluno, curso=curso
    )
    if criada:
        messages.success(request, f"Matrícula em {curso.nome} confirmada.")
    else:
        messages.info(request, f"Você já está matriculado em {curso.nome}.")
    return redirect("dashboard")


def curso_detalhe(request, curso_id):
    curso = get_object_or_404(Curso, pk=curso_id, ativo=True)
    return render(request, "edu/curso_detalhe.html", {"curso": curso})


@login_required(login_url="login")
@require_POST
def desmatricular(request, curso_id):
    # Filtra pelo aluno da sessão: ninguém desmatricula outra pessoa.
    apagadas, _ = Matricula.objects.filter(
        aluno=request.user.aluno, curso_id=curso_id
    ).delete()
    if apagadas:
        messages.success(request, "Matrícula cancelada.")
    return redirect("dashboard")

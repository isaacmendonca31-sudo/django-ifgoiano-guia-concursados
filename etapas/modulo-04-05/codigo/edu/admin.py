"""Admin de Curso (com edição na lista) e de Matricula."""

from django.contrib import admin

from .models import Curso, Matricula


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ("nome", "carga_horaria", "ativo")
    # Dá para ligar/desligar o curso direto na lista, sem abrir o item.
    list_editable = ("ativo",)
    search_fields = ("nome",)
    list_filter = ("ativo",)


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ("aluno", "curso", "criada_em")
    list_filter = ("curso",)

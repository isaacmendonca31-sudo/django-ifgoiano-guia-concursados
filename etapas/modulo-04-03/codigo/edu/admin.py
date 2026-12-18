"""Admin configurado: colunas, busca, filtros e ordenação."""

from django.contrib import admin

from .models import Matricula


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    # Colunas da lista (nomes de campos do model).
    list_display = ("aluno_nome", "curso_nome", "criada_em")
    # Caixa de busca procura nestes campos.
    search_fields = ("aluno_nome", "curso_nome")
    # Filtros na lateral da lista.
    list_filter = ("curso_nome", "criada_em")
    # Ordenação padrão: mais recentes primeiro.
    ordering = ("-criada_em",)

"""Admin de cursos e matrículas: busca, filtros e edição na lista."""

from django.contrib import admin

from .models import Curso, Matricula


@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = (
        'codigo',
        'descricao',
        'ativo',
        'periodicidade',
        'ch_total',
        'media_aprovacao',
    )
    list_display_links = ('codigo',)
    # Ligar/desligar o curso direto na listagem, sem abrir o registro.
    # Campo editável na lista não pode estar em list_display_links.
    list_editable = ('ativo',)
    search_fields = ('codigo', 'descricao')
    list_filter = ('ativo', 'periodicidade', 'tipo_hora_aula')
    list_per_page = 20


@admin.register(Matricula)
class MatriculaAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'aluno', 'curso', 'data_matricula')
    list_display_links = ('matricula',)
    search_fields = (
        'matricula',
        'aluno__user__username',
        'aluno__user__first_name',
        'aluno__user__last_name',
        'curso__codigo',
        'curso__descricao',
    )
    list_filter = ('curso', 'data_matricula')
    date_hierarchy = 'data_matricula'
    # Autocomplete em vez de lista suspensa gigante quando houver
    # muitos alunos/cursos (usa os search_fields dos outros admins).
    autocomplete_fields = ('aluno', 'curso')
    list_per_page = 20

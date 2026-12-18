"""Admin do aluno: busca atravessando a relação com o User."""

from django.contrib import admin

from .models import Aluno


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'telefone', 'data_nascimento', 'sexo')
    list_display_links = ('id', 'user')
    # user__campo atravessa o relacionamento: busca no nome, no
    # sobrenome e no CPF (username) guardados no User.
    search_fields = (
        'user__username',
        'user__first_name',
        'user__last_name',
        'user__email',
        'telefone',
    )
    list_filter = ('sexo',)
    list_per_page = 20

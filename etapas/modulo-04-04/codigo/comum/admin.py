"""Admin do Aluno."""

from django.contrib import admin

from .models import Aluno


@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ("user", "cpf", "telefone")
    search_fields = ("user__username", "user__email", "cpf")

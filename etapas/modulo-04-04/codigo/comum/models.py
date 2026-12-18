"""Model Aluno: dados de quem estuda, ligados ao usuário de login.

Nome, e-mail e senha moram no User do Django; aqui ficam só os dados
extras do aluno (CPF, telefone, nascimento).
"""

from django.conf import settings
from django.db import models


class Aluno(models.Model):
    usuario = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="aluno",
    )
    cpf = models.CharField("CPF", max_length=11, unique=True)
    telefone = models.CharField(max_length=20, blank=True)
    data_nascimento = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.usuario.get_full_name() or self.usuario.username

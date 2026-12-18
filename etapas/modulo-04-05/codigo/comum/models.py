"""Só o campo de foto do Aluno (mídia). Precisa do Pillow."""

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
    # Arquivo enviado pela pessoa: vai para media/alunos/.
    foto = models.ImageField(upload_to="alunos/", blank=True, null=True)

    def __str__(self):
        return self.usuario.get_full_name() or self.usuario.username

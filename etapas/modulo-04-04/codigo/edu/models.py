"""Matricula agora aponta para o Aluno (relacionamento, não texto)."""

from django.db import models

from comum.models import Aluno


class Matricula(models.Model):
    # Um aluno tem várias matrículas; apagar o aluno apaga as dele.
    aluno = models.ForeignKey(
        Aluno, on_delete=models.CASCADE, related_name="matriculas"
    )
    curso_nome = models.CharField("nome do curso", max_length=120)
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.aluno} em {self.curso_nome}"

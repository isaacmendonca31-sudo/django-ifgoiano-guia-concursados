"""Curso vira tabela própria; Matricula liga Aluno e Curso."""

from django.db import models

from comum.models import Aluno


class Curso(models.Model):
    nome = models.CharField(max_length=120)
    descricao = models.TextField(blank=True)
    carga_horaria = models.PositiveIntegerField("carga horária (h)", default=40)
    ativo = models.BooleanField(default=True)

    class Meta:
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Matricula(models.Model):
    aluno = models.ForeignKey(
        Aluno, on_delete=models.CASCADE, related_name="matriculas"
    )
    curso = models.ForeignKey(
        Curso, on_delete=models.CASCADE, related_name="matriculas"
    )
    criada_em = models.DateTimeField(auto_now_add=True)

    class Meta:
        # O mesmo aluno não se matricula duas vezes no mesmo curso.
        constraints = [
            models.UniqueConstraint(
                fields=["aluno", "curso"], name="matricula_unica_por_aluno_curso"
            )
        ]

    def __str__(self):
        return f"{self.aluno} em {self.curso}"

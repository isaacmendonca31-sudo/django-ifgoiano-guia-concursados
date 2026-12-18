"""Model inicial do app edu.

Nesta fase a matrícula ainda é um registro simples, com o nome do curso
em texto. Nas partes 4.4 e 4.5 ela ganha relacionamentos de verdade
(Aluno e Curso).
"""

from django.db import models


class Matricula(models.Model):
    aluno_nome = models.CharField("nome do aluno", max_length=120)
    curso_nome = models.CharField("nome do curso", max_length=120)
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.aluno_nome} em {self.curso_nome}"

"""
Model do aluno.

Nome, e-mail e senha já existem no User do Django (tabela auth_user),
então o Aluno não duplica esses dados: ele aponta para o User numa
relação um-para-um e guarda só o que é específico de aluno.
"""

from django.conf import settings
from django.db import models


class Aluno(models.Model):
    class Sexo(models.TextChoices):
        MASCULINO = 'Masculino', 'Masculino'
        FEMININO = 'Feminino', 'Feminino'
        OUTRO = 'Outro', 'Outro'

    # related_name='aluno' é o caminho reverso: request.user.aluno
    # devolve o perfil de aluno daquele usuário (se existir).
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='aluno',
        verbose_name='Usuário',
    )
    data_nascimento = models.DateField(verbose_name='Data de nascimento')
    sexo = models.CharField(
        verbose_name='Sexo',
        max_length=20,
        choices=Sexo.choices,
    )
    # Guardamos só os dígitos (DDD + número): 10 ou 11 caracteres.
    # Quem limpa e confere o número é o formulário.
    telefone = models.CharField(verbose_name='Telefone', max_length=11)
    # blank=True: foto é opcional; sem foto, o template mostra o
    # avatar padrão de static/img/avatar.svg. O banco guarda o
    # caminho do arquivo, não a imagem em si.
    foto_aluno = models.ImageField(
        verbose_name='Foto do aluno',
        upload_to='fotos/%Y/%m/%d/',
        blank=True,
    )

    class Meta:
        verbose_name = 'Aluno'
        verbose_name_plural = 'Alunos'
        ordering = ('user__first_name', 'user__last_name')

    def __str__(self):
        nome = self.user.get_full_name().strip()
        return nome or self.user.username

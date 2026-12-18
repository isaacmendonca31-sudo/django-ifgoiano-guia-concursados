"""
Models de curso e matrícula.

Curso tem tabela própria (não é texto solto na matrícula). Assim
o código é único, a descrição muda num lugar só e a matrícula só
aponta para o curso, com uma chave estrangeira.
"""

from decimal import Decimal

from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Curso(models.Model):
    class Periodicidade(models.IntegerChoices):
        ANUAL = 1, 'Anual'
        SEMESTRAL = 2, 'Semestral'
        LIVRE = 3, 'Livre'

    class TipoHoraAula(models.IntegerChoices):
        MIN_45 = 45, '45 min'
        MIN_60 = 60, '60 min'

    codigo = models.CharField(
        verbose_name='Código do curso',
        help_text='Código usado na composição de turmas e matrículas.',
        max_length=10,
        unique=True,
    )
    descricao = models.CharField(verbose_name='Descrição', max_length=500)
    ativo = models.BooleanField(verbose_name='Ativo', default=True)
    # Upload vai para a pasta de mídia (ppc/), nunca para static/:
    # static é arquivo do projeto; PPC é arquivo enviado por usuário.
    ppc = models.FileField(
        verbose_name='PPC',
        upload_to='ppc/',
        blank=True,
    )
    ch_total = models.PositiveIntegerField(
        verbose_name='Carga horária total',
        null=True,
        blank=True,
    )
    tipo_hora_aula = models.PositiveIntegerField(
        verbose_name='Tipo de hora-aula',
        choices=TipoHoraAula.choices,
        null=True,
        blank=True,
    )
    periodicidade = models.PositiveIntegerField(
        verbose_name='Periodicidade',
        choices=Periodicidade.choices,
        null=True,
        blank=True,
    )
    # DecimalField guarda o valor exato (dinheiro/nota não combinam
    # com float) e os validadores prendem a média entre 0 e 10.
    media_aprovacao = models.DecimalField(
        verbose_name='Média para aprovação',
        help_text='Valor entre 0 e 10.',
        max_digits=5,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[
            MinValueValidator(Decimal('0')),
            MaxValueValidator(Decimal('10')),
        ],
    )
    conteudo = models.TextField(verbose_name='Conteúdo', blank=True)

    class Meta:
        verbose_name = 'Curso'
        verbose_name_plural = 'Cursos'
        ordering = ('codigo',)

    def __str__(self):
        return f'{self.codigo} - {self.descricao}'


class Matricula(models.Model):
    # related_name='matriculas' dos dois lados: aluno.matriculas.all()
    # e curso.matriculas.all() são os caminhos reversos.
    aluno = models.ForeignKey(
        'comum.Aluno',
        on_delete=models.CASCADE,
        related_name='matriculas',
        verbose_name='Aluno',
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.CASCADE,
        related_name='matriculas',
        verbose_name='Curso',
    )
    # Número oficial da matrícula, único no banco. Quem gera o
    # valor é a view; o unique aqui é a trava se dois números
    # tentarem ser iguais.
    matricula = models.CharField(
        verbose_name='Número de matrícula',
        max_length=20,
        unique=True,
    )
    data_matricula = models.DateTimeField(
        verbose_name='Data da matrícula',
        auto_now_add=True,
    )
    observacao = models.TextField(verbose_name='Observação', blank=True)

    class Meta:
        verbose_name = 'Matrícula'
        verbose_name_plural = 'Matrículas'
        ordering = ('-data_matricula', '-id')
        constraints = [
            # Um aluno não se matricula duas vezes no mesmo curso.
            # A trava é no banco, não só na view: reenviar o
            # formulário ou duas requisições simultâneas não furam.
            models.UniqueConstraint(
                fields=['aluno', 'curso'],
                name='unique_matricula_aluno_curso',
            ),
        ]

    def __str__(self):
        return f'{self.matricula} - {self.aluno} em {self.curso.codigo}'

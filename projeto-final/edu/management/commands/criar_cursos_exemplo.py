"""
Cria cursos fictícios para testar home, busca e paginação.

Uso:
    python manage.py criar_cursos_exemplo

São 6 cursos ativos (duas páginas na home, que mostra 3 por página)
e 1 inativo, para conferir que curso inativo não aparece nas listas
públicas. Pode rodar de novo sem medo: ele atualiza os mesmos
cursos pelo código, sem duplicar nada (isso é ser "idempotente";
quem garante é o update_or_create).
"""

from decimal import Decimal

from django.core.management.base import BaseCommand

from edu.models import Curso

CURSOS = [
    {
        'codigo': 'INF101',
        'descricao': 'Introdução à Programação com Python',
        'ativo': True,
        'ch_total': 60,
        'tipo_hora_aula': 60,
        'periodicidade': 3,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Variáveis, condicionais, laços, funções e listas.',
    },
    {
        'codigo': 'INF102',
        'descricao': 'Desenvolvimento Web com Django',
        'ativo': True,
        'ch_total': 80,
        'tipo_hora_aula': 60,
        'periodicidade': 2,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Models, views, templates, formulários e autenticação.',
    },
    {
        'codigo': 'INF201',
        'descricao': 'Banco de Dados Relacional e SQL',
        'ativo': True,
        'ch_total': 60,
        'tipo_hora_aula': 45,
        'periodicidade': 2,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Modelagem, tabelas, chaves, consultas e junções.',
    },
    {
        'codigo': 'MAT101',
        'descricao': 'Matemática para Computação',
        'ativo': True,
        'ch_total': 40,
        'tipo_hora_aula': 45,
        'periodicidade': 1,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Lógica, conjuntos, funções e combinatória básica.',
    },
    {
        'codigo': 'POR101',
        'descricao': 'Comunicação e Escrita Técnica',
        'ativo': True,
        'ch_total': 40,
        'tipo_hora_aula': 45,
        'periodicidade': 3,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Leitura, resumo, relatório e apresentação de resultados.',
    },
    {
        'codigo': 'INF301',
        'descricao': 'Projeto Integrador de Software',
        'ativo': True,
        'ch_total': 120,
        'tipo_hora_aula': 60,
        'periodicidade': 1,
        'media_aprovacao': Decimal('7.00'),
        'conteudo': 'Planejamento, construção e entrega de um sistema completo.',
    },
    {
        'codigo': 'INF999',
        'descricao': 'Curso Descontinuado de Exemplo',
        'ativo': False,
        'ch_total': 20,
        'tipo_hora_aula': 45,
        'periodicidade': 3,
        'media_aprovacao': Decimal('6.00'),
        'conteudo': 'Curso inativo: não deve aparecer na home nem na busca.',
    },
]


class Command(BaseCommand):
    help = 'Cria/atualiza 7 cursos fictícios (6 ativos e 1 inativo).'

    def handle(self, *args, **options):
        criados = 0
        atualizados = 0
        for dados in CURSOS:
            codigo = dados['codigo']
            # defaults é o que muda se o curso já existir; o código,
            # que é único, é a chave de procura.
            _, criado = Curso.objects.update_or_create(
                codigo=codigo,
                defaults={k: v for k, v in dados.items() if k != 'codigo'},
            )
            if criado:
                criados += 1
            else:
                atualizados += 1
        self.stdout.write(
            self.style.SUCCESS(
                f'Cursos de exemplo prontos: {criados} criado(s), '
                f'{atualizados} atualizado(s).'
            )
        )

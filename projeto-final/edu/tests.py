"""Testes de home, busca, detalhe, matrícula e desmatrícula."""

from datetime import date
from io import StringIO

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse

from comum.models import Aluno

from .models import Curso, Matricula

User = get_user_model()


def criar_aluno(username='52998224725', email='maria@exemplo.com'):
    user = User.objects.create_user(
        username=username,
        email=email,
        password='Teste!2026xyz',
        first_name='Maria',
    )
    return Aluno.objects.create(
        user=user,
        data_nascimento=date(2000, 5, 10),
        sexo='Feminino',
        telefone='62999998888',
    )


class HomeEBuscaTest(TestCase):
    def setUp(self):
        for numero in range(1, 8):
            Curso.objects.create(
                codigo=f'INF10{numero}',
                descricao=f'Curso de Exemplo {numero}',
                ativo=numero <= 6,  # o 7º é inativo
            )

    def test_home_pagina_tres_por_vez_e_esconde_inativo(self):
        resposta = self.client.get(reverse('home'))
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(len(resposta.context['cursos']), 3)
        self.assertContains(resposta, 'INF101')
        self.assertNotContains(resposta, 'INF107')

        pagina2 = self.client.get(reverse('home'), {'page': 2})
        self.assertEqual(len(pagina2.context['cursos']), 3)
        self.assertContains(pagina2, 'INF106')

    def test_busca_por_descricao_e_codigo(self):
        Curso.objects.create(
            codigo='WEB200',
            descricao='Desenvolvimento com Django',
            ativo=True,
        )
        por_descricao = self.client.get(
            reverse('buscar'), {'busca': 'django'}
        )
        self.assertContains(por_descricao, 'WEB200')

        por_codigo = self.client.get(
            reverse('buscar'), {'busca': 'web2'}
        )
        self.assertContains(por_codigo, 'Desenvolvimento com Django')

        sem_resultado = self.client.get(
            reverse('buscar'), {'busca': 'nada-aqui'}
        )
        self.assertContains(sem_resultado, 'Nenhum curso encontrado')


class DetalheEMatriculaTest(TestCase):
    def setUp(self):
        self.curso = Curso.objects.create(
            codigo='INF102',
            descricao='Desenvolvimento Web com Django',
            ativo=True,
        )
        self.aluno = criar_aluno()
        self.url_detalhe = reverse('curso_detalhe', args=[self.curso.id])
        self.url_matricular = reverse('matricular', args=[self.curso.id])
        self.url_desmatricular = reverse(
            'desmatricular', args=[self.curso.id]
        )

    def test_detalhe_situacoes(self):
        # Não logado.
        resposta = self.client.get(self.url_detalhe)
        self.assertEqual(resposta.context['situacao'], 'nao_logado')

        # Logado, mas sem perfil de aluno.
        sem_perfil = User.objects.create_user(
            username='admin-exemplo', password='Teste!2026xyz'
        )
        self.client.force_login(sem_perfil)
        resposta = self.client.get(self.url_detalhe)
        self.assertEqual(resposta.context['situacao'], 'logado_nao_aluno')

        # Aluno ainda não matriculado.
        self.client.force_login(self.aluno.user)
        resposta = self.client.get(self.url_detalhe)
        self.assertEqual(resposta.context['situacao'], 'pode_matricular')
        self.assertTrue(resposta.context['pode_matricular'])

        # Já matriculado.
        Matricula.objects.create(
            aluno=self.aluno, curso=self.curso, matricula='20260000100001'
        )
        resposta = self.client.get(self.url_detalhe)
        self.assertEqual(resposta.context['situacao'], 'ja_matriculado')
        self.assertTrue(resposta.context['ja_matriculado'])

    def test_matricular_exige_login_e_aceite(self):
        resposta = self.client.get(self.url_matricular)
        self.assertEqual(resposta.status_code, 302)

        self.client.force_login(self.aluno.user)
        resposta = self.client.post(
            self.url_matricular, {'observacao': 'Quero muito.'}
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'aceitar os termos')
        self.assertEqual(Matricula.objects.count(), 0)

    def test_matricular_e_duplicidade(self):
        self.client.force_login(self.aluno.user)
        resposta = self.client.post(
            self.url_matricular,
            {'observacao': 'Turma da manhã.', 'aceite': 'on'},
        )
        self.assertRedirects(resposta, reverse('dashboard'))
        matricula = Matricula.objects.get(aluno=self.aluno, curso=self.curso)
        self.assertEqual(matricula.observacao, 'Turma da manhã.')
        self.assertTrue(matricula.matricula)

        # Segunda tentativa não duplica.
        resposta = self.client.post(
            self.url_matricular, {'aceite': 'on'}
        )
        self.assertRedirects(resposta, self.url_detalhe)
        self.assertEqual(Matricula.objects.count(), 1)

        # E o banco também barra duplicidade direta.
        with self.assertRaises(IntegrityError):
            with transaction.atomic():
                Matricula.objects.create(
                    aluno=self.aluno,
                    curso=self.curso,
                    matricula='outro-numero',
                )

    def test_desmatricular_so_post_e_so_a_propria(self):
        Matricula.objects.create(
            aluno=self.aluno, curso=self.curso, matricula='20260000100001'
        )
        self.client.force_login(self.aluno.user)

        resposta = self.client.get(self.url_desmatricular)
        self.assertEqual(resposta.status_code, 405)
        self.assertEqual(Matricula.objects.count(), 1)

        resposta = self.client.post(self.url_desmatricular)
        self.assertRedirects(resposta, reverse('dashboard'))
        self.assertEqual(Matricula.objects.count(), 0)


class ComandoExemploTest(TestCase):
    def test_criar_cursos_exemplo_idempotente(self):
        saida = StringIO()
        call_command('criar_cursos_exemplo', stdout=saida)
        self.assertEqual(Curso.objects.count(), 7)
        self.assertEqual(Curso.objects.filter(ativo=True).count(), 6)
        self.assertEqual(Curso.objects.filter(ativo=False).count(), 1)

        # Rodar de novo atualiza, não duplica.
        call_command('criar_cursos_exemplo', stdout=StringIO())
        self.assertEqual(Curso.objects.count(), 7)

"""Testes de cadastro, login, logout e dashboard."""

from datetime import date, timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Aluno
from .validations import cpf_valido, normalizar_telefone

User = get_user_model()

SENHA = 'Teste!2026xyz'


def dados_cadastro(**alteracoes):
    dados = {
        'first_name': 'Maria',
        'last_name': 'Silva',
        'username': '529.982.247-25',  # CPF válido de exemplo
        'email': 'maria@exemplo.com',
        'password': SENHA,
        'password2': SENHA,
        'data_nascimento': '2000-05-10',
        'sexo': 'Feminino',
        'telefone': '(62) 99999-8888',
    }
    dados.update(alteracoes)
    return dados


class ValidacoesTest(TestCase):
    def test_cpf_com_digito_verificador(self):
        self.assertTrue(cpf_valido('529.982.247-25'))
        self.assertFalse(cpf_valido('529.982.247-24'))
        self.assertFalse(cpf_valido('111.111.111-11'))
        self.assertFalse(cpf_valido('123'))
        self.assertFalse(cpf_valido(None))
        self.assertFalse(cpf_valido(''))

    def test_telefone_normalizado(self):
        self.assertEqual(normalizar_telefone('(62) 99999-8888'), '62999998888')
        self.assertEqual(normalizar_telefone('62 3333-4444'), '6233334444')
        self.assertIsNone(normalizar_telefone('99999-8888'))
        self.assertIsNone(normalizar_telefone(None))
        self.assertIsNone(normalizar_telefone(''))


class CadastroTest(TestCase):
    def test_cadastro_valido_cria_usuario_e_aluno(self):
        resposta = self.client.post(reverse('cadastro'), dados_cadastro())
        self.assertRedirects(resposta, reverse('login'))

        user = User.objects.get(email='maria@exemplo.com')
        # CPF e telefone guardados só com dígitos.
        self.assertEqual(user.username, '52998224725')
        self.assertTrue(user.check_password(SENHA))
        aluno = Aluno.objects.get(user=user)
        self.assertEqual(aluno.telefone, '62999998888')

    def test_cadastro_cpf_invalido(self):
        resposta = self.client.post(
            reverse('cadastro'),
            dados_cadastro(username='529.982.247-24'),
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'Informe um CPF válido.')
        self.assertEqual(User.objects.count(), 0)

    def test_cadastro_email_duplicado(self):
        User.objects.create_user(
            username='11144477735',
            email='maria@exemplo.com',
            password=SENHA,
        )
        resposta = self.client.post(reverse('cadastro'), dados_cadastro())
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'Já existe uma conta com este e-mail.')
        self.assertEqual(Aluno.objects.count(), 0)

    def test_cadastro_senhas_diferentes(self):
        resposta = self.client.post(
            reverse('cadastro'),
            dados_cadastro(password2='Outra!2026xyz'),
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'As senhas não são iguais.')
        self.assertEqual(User.objects.count(), 0)
        # A senha digitada não volta no HTML do formulário.
        self.assertNotContains(resposta, SENHA)

    def test_cadastro_data_futura_e_telefone_invalido(self):
        amanha = (date.today() + timedelta(days=1)).isoformat()
        resposta = self.client.post(
            reverse('cadastro'),
            dados_cadastro(data_nascimento=amanha, telefone='123'),
        )
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(
            resposta, 'A data de nascimento não pode ser futura.'
        )
        self.assertContains(resposta, 'telefone válido')
        self.assertEqual(User.objects.count(), 0)

    def test_cadastro_campos_vazios_nao_quebra(self):
        resposta = self.client.post(reverse('cadastro'), {})
        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(User.objects.count(), 0)


class LoginLogoutDashboardTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='52998224725',
            email='maria@exemplo.com',
            password=SENHA,
            first_name='Maria',
        )
        Aluno.objects.create(
            user=self.user,
            data_nascimento=date(2000, 5, 10),
            sexo='Feminino',
            telefone='62999998888',
        )

    def test_login_por_email(self):
        resposta = self.client.post(
            reverse('login'),
            {'email': 'MARIA@exemplo.com', 'password': SENHA},
        )
        self.assertRedirects(resposta, reverse('dashboard'))

    def test_login_erro_generico(self):
        for dados in (
            {'email': 'maria@exemplo.com', 'password': 'errada!2026'},
            {'email': 'ninguem@exemplo.com', 'password': SENHA},
        ):
            resposta = self.client.post(reverse('login'), dados)
            self.assertEqual(resposta.status_code, 200)
            # Mesma mensagem nos dois casos: não revela se o
            # e-mail existe.
            self.assertContains(resposta, 'E-mail ou senha inválidos.')

    def test_dashboard_exige_login(self):
        resposta = self.client.get(reverse('dashboard'))
        self.assertRedirects(
            resposta,
            f"{reverse('login')}?next={reverse('dashboard')}",
        )

    def test_dashboard_logado(self):
        self.client.force_login(self.user)
        resposta = self.client.get(reverse('dashboard'))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, 'Maria')

    def test_logout_so_post(self):
        self.client.force_login(self.user)
        resposta = self.client.get(reverse('logout'))
        self.assertEqual(resposta.status_code, 405)
        # Continua logado depois do GET recusado.
        self.assertEqual(
            self.client.get(reverse('dashboard')).status_code, 200
        )

        resposta = self.client.post(reverse('logout'))
        self.assertRedirects(resposta, reverse('home'))
        self.assertEqual(
            self.client.get(reverse('dashboard')).status_code, 302
        )

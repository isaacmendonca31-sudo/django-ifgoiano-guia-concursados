"""
Formulários de conta: cadastro (usuário + aluno) e login.

Os dois forms do cadastro são ModelForms: nascem dos models, então
tipo, tamanho e choices vêm de lá, sem repetir regra. A lista de
campos é escrita um a um de propósito: com `fields = '__all__'`,
um campo novo do model entraria no formulário sozinho — inclusive
campo que quem se cadastra não deveria mexer.
"""

from datetime import date

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from .models import Aluno
from .validations import cpf_valido, normalizar_telefone, somente_digitos

User = get_user_model()


class UserForm(forms.ModelForm):
    """Dados de acesso. O username guarda o CPF (só dígitos)."""

    # Confirmação de senha não é coluna do banco: é campo extra do
    # form, declarado fora da Meta.
    password2 = forms.CharField(
        label='Confirme a senha',
        widget=forms.PasswordInput(),
    )

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email', 'password']
        labels = {
            'first_name': 'Nome',
            'last_name': 'Sobrenome',
            'username': 'CPF',
            'email': 'E-mail',
            'password': 'Senha',
        }
        help_texts = {
            'username': 'Somente números ou no formato 000.000.000-00.',
        }
        widgets = {
            # PasswordInput esconde o que é digitado e, por padrão,
            # não devolve o valor no HTML quando o form volta com erro.
            'password': forms.PasswordInput(),
            'username': forms.TextInput(attrs={'inputmode': 'numeric'}),
            'email': forms.EmailInput(attrs={'autocomplete': 'email'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # No model User esses campos aceitam vazio (o admin usa assim),
        # mas no autocadastro nome, sobrenome e e-mail são obrigatórios.
        for nome in ('first_name', 'last_name', 'email'):
            self.fields[nome].required = True

    def clean_username(self):
        # Campo vazio já reprova no required; aqui só tratamos o que veio.
        cpf = somente_digitos(self.cleaned_data.get('username'))
        if not cpf:
            return cpf
        if not cpf_valido(cpf):
            raise ValidationError('Informe um CPF válido.')
        # Guardamos só os dígitos, para a busca ser sempre igual.
        return cpf

    def clean_email(self):
        email = (self.cleaned_data.get('email') or '').strip().lower()
        if not email:
            return email
        # No auth_user o e-mail pode repetir, então é esta checagem
        # que barra e-mail duplicado no cadastro. Como o login é por
        # e-mail, dois cadastros com o mesmo e-mail virariam bagunça:
        # não daria para saber de qual conta é a senha.
        duplicado = User.objects.filter(email__iexact=email)
        if self.instance.pk:
            duplicado = duplicado.exclude(pk=self.instance.pk)
        if duplicado.exists():
            raise ValidationError('Já existe uma conta com este e-mail.')
        return email

    def clean_password(self):
        senha = self.cleaned_data.get('password')
        if senha:
            # Aplica os validadores do settings (tamanho mínimo,
            # senha comum etc.), como faz o UserCreationForm pronto.
            validate_password(senha)
        return senha

    def clean(self):
        cleaned_data = super().clean()
        senha = cleaned_data.get('password')
        confirmacao = cleaned_data.get('password2')
        # Só compara se as duas vieram; campo vazio já tem o erro dele.
        if senha and confirmacao and senha != confirmacao:
            self.add_error('password2', 'As senhas não são iguais.')
        return cleaned_data


class AlunoForm(forms.ModelForm):
    """Dados do perfil de aluno, ligados ao usuário na view."""

    # O model guarda 11 dígitos, mas a pessoa digita com pontuação
    # ("(62) 99999-8888" tem 15 caracteres). Sem declarar o campo
    # aqui, o max_length do model rejeitaria o formato digitado
    # antes de o clean_telefone limpar o número.
    telefone = forms.CharField(
        label='Telefone',
        max_length=20,
        help_text='Com DDD. Ex.: (62) 99999-8888.',
        widget=forms.TextInput(attrs={'inputmode': 'tel'}),
    )

    class Meta:
        model = Aluno
        fields = ['data_nascimento', 'sexo', 'telefone', 'foto_aluno']
        labels = {
            'data_nascimento': 'Data de nascimento',
            'sexo': 'Sexo',
            'telefone': 'Telefone',
            'foto_aluno': 'Foto (opcional)',
        }
        widgets = {
            'data_nascimento': forms.DateInput(
                attrs={'type': 'date'}, format='%Y-%m-%d'
            ),
        }

    def clean_data_nascimento(self):
        data = self.cleaned_data.get('data_nascimento')
        # Sem data, quem reprova é o required; comparar None com
        # date.today() quebraria a validação.
        if data and data > date.today():
            raise ValidationError('A data de nascimento não pode ser futura.')
        return data

    def clean_telefone(self):
        telefone = self.cleaned_data.get('telefone')
        if not telefone:
            return telefone
        normalizado = normalizar_telefone(telefone)
        if normalizado is None:
            raise ValidationError(
                'Informe um telefone válido com DDD (10 ou 11 dígitos).'
            )
        return normalizado


class LoginForm(forms.Form):
    """Login por e-mail: a view traduz e-mail para usuário e autentica."""

    email = forms.EmailField(
        label='E-mail',
        widget=forms.EmailInput(attrs={'autocomplete': 'email'}),
    )
    password = forms.CharField(
        label='Senha',
        widget=forms.PasswordInput(attrs={'autocomplete': 'current-password'}),
    )

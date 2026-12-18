"""ModelForms do cadastro: os campos vêm dos models."""

from django import forms
from django.contrib.auth import get_user_model

from .models import Aluno

User = get_user_model()


class UserForm(forms.ModelForm):
    senha = forms.CharField(label="Senha", widget=forms.PasswordInput)
    senha_confirmacao = forms.CharField(
        label="Confirme a senha", widget=forms.PasswordInput
    )

    class Meta:
        model = User
        fields = ["first_name", "email"]
        labels = {"first_name": "Nome completo", "email": "E-mail"}

    def clean_email(self):
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Já existe uma conta com este e-mail.")
        return email

    def clean(self):
        dados = super().clean()
        if dados.get("senha") != dados.get("senha_confirmacao"):
            self.add_error("senha_confirmacao", "As senhas não conferem.")
        return dados


class AlunoForm(forms.ModelForm):
    class Meta:
        model = Aluno
        fields = ["cpf", "telefone", "data_nascimento", "foto"]
        widgets = {"data_nascimento": forms.DateInput(attrs={"type": "date"})}

    def clean_cpf(self):
        cpf = "".join(c for c in self.cleaned_data["cpf"] if c.isdigit())
        if len(cpf) != 11:
            raise forms.ValidationError("Informe o CPF com 11 dígitos.")
        if Aluno.objects.filter(cpf=cpf).exists():
            raise forms.ValidationError("Este CPF já está cadastrado.")
        return cpf

"""Formulário de cadastro escrito em Python (Django Forms).

A classe diz quais campos existem e como validar; o Django gera o HTML,
lê o POST e devolve os erros por campo.
"""

from django import forms


class CadastroForm(forms.Form):
    nome = forms.CharField(label="Nome completo", max_length=120)
    email = forms.EmailField(label="E-mail")
    cpf = forms.CharField(label="CPF", max_length=11)
    senha = forms.CharField(label="Senha", widget=forms.PasswordInput)
    senha_confirmacao = forms.CharField(
        label="Confirme a senha", widget=forms.PasswordInput
    )

    def clean_cpf(self):
        """Validação de um campo só: CPF com 11 dígitos."""
        cpf = "".join(c for c in self.cleaned_data["cpf"] if c.isdigit())
        if len(cpf) != 11:
            raise forms.ValidationError("Informe o CPF com 11 dígitos.")
        return cpf

    def clean(self):
        """Validação geral: as duas senhas precisam ser iguais."""
        dados = super().clean()
        if dados.get("senha") != dados.get("senha_confirmacao"):
            self.add_error(
                "senha_confirmacao", "As senhas não conferem."
            )
        return dados

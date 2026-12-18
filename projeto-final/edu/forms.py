"""Formulário de confirmação de matrícula."""

from django import forms


class MatriculaForm(forms.Form):
    """Observação opcional + aceite obrigatório dos termos.

    É um Form comum, não ModelForm, porque quem se matricula não
    escolhe aluno, curso nem número de matrícula: isso vem da
    sessão, da URL e da view. A pessoa só preenche a observação
    e marca o aceite.
    """

    observacao = forms.CharField(
        label='Observação (opcional)',
        required=False,
        widget=forms.Textarea(attrs={'rows': 3}),
    )
    aceite = forms.BooleanField(
        label='Li e aceito os termos de matrícula.',
        required=True,
        error_messages={
            'required': 'É preciso aceitar os termos para se matricular.',
        },
    )

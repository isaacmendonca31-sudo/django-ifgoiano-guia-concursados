"""
Regras de validação do cadastro, separadas dos formulários.

Separando a regra do form, dá para testar cada função sozinha e
reusar a mesma checagem em telas diferentes. Todas aceitam None
ou texto vazio sem quebrar: campo vazio quem reprova é o
`required` do formulário, não estas funções.
"""

import re


def somente_digitos(valor):
    """Devolve só os dígitos de um texto ('529.982.247-25' -> '52998224725')."""
    if not valor:
        return ''
    return re.sub(r'\D', '', str(valor))


def cpf_valido(valor):
    """
    Confere um CPF de verdade, incluindo os dois dígitos verificadores.

    Só checar "tem 11 números" aceita qualquer sequência inventada;
    o dígito verificador é justamente a parte que denuncia erro de
    digitação. Aceita com ou sem pontuação.
    """
    cpf = somente_digitos(valor)
    if len(cpf) != 11:
        return False
    # Sequências repetidas (111.111.111-11 etc.) passam na conta,
    # mas não são CPFs reais.
    if cpf == cpf[0] * 11:
        return False

    for tamanho in (9, 10):
        soma = sum(
            int(cpf[i]) * (tamanho + 1 - i) for i in range(tamanho)
        )
        digito = (soma * 10) % 11
        if digito == 10:
            digito = 0
        if digito != int(cpf[tamanho]):
            return False
    return True


def normalizar_telefone(valor):
    """
    Devolve o telefone só com dígitos, ou None se não tiver tamanho válido.

    Aceita o formato que a pessoa digita — (62) 99999-8888 — e guarda
    limpo: 62999998888. Fixo tem 10 dígitos (DDD + 8), celular tem 11.
    """
    digitos = somente_digitos(valor)
    if len(digitos) not in (10, 11):
        return None
    return digitos

# Módulo 4.11 — ModelForms e salvando o cadastro

## Objetivo

Aqui o sistema fica completo. Você gera os formulários a partir dos models
(`UserForm` + `AlunoForm`), valida se o CPF já existe e se as senhas batem,
e salva o cadastro inteiro: o usuário, com a senha guardada com hash, e o
aluno ligado a ele.

## Arquivos envolvidos

- `comum/forms.py` — `UserForm` e `AlunoForm` (ModelForms)
- `comum/views.py` — view `cadastro` salvando os dois forms
- `templates/comum/cadastro.html` — os dois forms numa página só

## Passo a passo resumido

1. Troque a classe manual por ModelForms: `AlunoForm` a partir de `Aluno` e `UserForm` a partir do `User`, escolhendo os campos em `Meta.fields`.
2. No `UserForm`, adicione `senha` e `senha_confirmacao` como campos extras e valide a igualdade no `clean()`.
3. Valide o CPF: 11 dígitos e ainda não cadastrado (consulta ao banco no `clean_cpf`).
4. Na view, crie os dois forms com o mesmo POST e só continue se os dois forem `is_valid()`.
5. Salve o usuário com `set_password()` (nunca guarde a senha em texto puro). Depois salve o aluno ligado a ele, tudo dentro de `transaction.atomic()`.
6. Confirme com mensagem de sucesso e redirecione para o `login`; teste entrar com a conta nova.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

O cadastro completo funciona. A conta é criada, a senha fica guardada com
hash, o aluno fica ligado ao usuário e já dá para entrar com a conta nova.
É o fim do sistema construído ao longo do módulo 4.

## Erro comum: Cadastro "salva" mas o login não funciona

Se o cadastro salva, mas o login não funciona, geralmente a senha foi
gravada em texto puro (`user.password = senha`, ou salvando o campo direto).
O certo é chamar `user.set_password(senha)` antes de salvar. É ele que gera
o hash que o `authenticate()` reconhece.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/comum/forms.py`](codigo/comum/forms.py)
- [`codigo/comum/views.py`](codigo/comum/views.py)
- [`codigo/templates/comum/cadastro.html`](codigo/templates/comum/cadastro.html)

## Relação com o projeto final

Esta é a rota `cadastro` do projeto final, com o mesmo comportamento: dois
ModelForms, as validações e o salvamento de `User` + `Aluno` de uma vez só,
dentro da transação.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

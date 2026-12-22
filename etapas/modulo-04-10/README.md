# Módulo 4.10 — Django Forms e validações

## Objetivo

Aqui você para de ler o `request.POST` na mão. Você declara os campos numa
classe de formulário do Django, mostra os erros junto de cada campo e
valida com regras próprias, usando `clean_<campo>` e `clean`.

## Arquivos envolvidos

- `comum/forms.py` — classe `CadastroForm` com campos e validações
- `comum/views.py` — view `cadastro` exibindo e recebendo o form
- `templates/comum/cadastro.html` — form renderizado com erros

## Passo a passo resumido

1. Crie `comum/forms.py` com `CadastroForm(forms.Form)` e os campos nome, e-mail, CPF, senha e confirmação.
2. Na view, GET cria `CadastroForm()` vazio; POST cria `CadastroForm(request.POST)` e chama `is_valid()`.
3. No template, mostre `{{ form.as_p }}` (ou campo a campo) dentro do form com CSRF. Assim, os erros aparecem junto dos campos.
4. Valide um campo só com `clean_cpf()`: só dígitos, 11 números; mostre um `ValidationError` com uma mensagem clara.
5. Valide a combinação com `clean()`: senha e confirmação precisam ser iguais.
6. Se válido, por enquanto só confirme com mensagem — salvar no banco é a parte 4.11.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

O cadastro é montado pelo Django. Cada campo errado mostra o seu erro logo
embaixo, e o que a pessoa digitou continua na tela. Você não precisa mais
validar campo por campo na mão, dentro da view.

## Erro comum: Formulário abre sem campos

Se a página abre sem campos, geralmente a view não passou o form para o
template, ou passou com outro nome. O template espera `{{ form.as_p }}`.
Então a view precisa entregar `{'form': form}` tanto no GET quanto no POST
inválido.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/comum/forms.py`](codigo/comum/forms.py)
- [`codigo/comum/views.py`](codigo/comum/views.py)
- [`codigo/templates/comum/cadastro.html`](codigo/templates/comum/cadastro.html)

## Relação com o projeto final

Esta é a metade "validar" do cadastro do projeto final. Na parte 4.11, os
campos passam a vir dos models, com ModelForm, e o cadastro finalmente
salva no banco.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

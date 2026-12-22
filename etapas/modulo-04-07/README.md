# Módulo 4.7 — Requisições GET, POST e token CSRF

## Objetivo

Aqui você entende como o navegador e o servidor conversam. O GET pede uma
página. O POST envia os dados de um formulário. E todo POST no Django
precisa do token CSRF, que prova que o envio veio do seu próprio site.

## Arquivos envolvidos

- `templates/comum/login.html` — form com `method="post"` e `{% csrf_token %}`
- `comum/views.py` — view tratando GET e POST separadamente

## Passo a passo resumido

1. No template de login, deixe o form com `method="post"` e coloque `{% csrf_token %}` logo depois da abertura do form.
2. Dê `name=` a cada campo (`email`, `senha`): é por esse nome que a view lê o valor.
3. Na view, separe os métodos: `if request.method == 'POST':` lê `request.POST.get('email')`; senão, só exibe a página.
4. Teste enviar o formulário e confira os valores chegando (um `print` temporário no terminal ajuda).
5. Apague o `{% csrf_token %}` uma vez, envie e veja o erro 403 — depois coloque de volta.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

O formulário envia, a view recebe os valores no POST e a página recarrega
sem erro. Guarde este ritmo: o GET mostra a página, o POST processa o que
foi enviado. É assim em todo formulário do sistema.

## Erro comum: 403 Forbidden ao enviar o formulário

Esse erro é o CSRF funcionando. Geralmente faltou o `{% csrf_token %}`
dentro do form, ou ele ficou fora dele. Coloque a tag logo depois de
`<form method="post">`, recarregue a página e envie de novo.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/templates/comum/login.html`](codigo/templates/comum/login.html)
- [`codigo/comum/views.py`](codigo/comum/views.py)

## Relação com o projeto final

Todo POST do projeto final segue este mesmo molde. `login`, `cadastro`,
`matricular` e `desmatricular` são formulários com CSRF, tratados na view.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

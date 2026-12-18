# Módulo 4.3 — Admin: colunas, busca, filtros e paginação

## Objetivo

Aqui você deixa a lista do Admin mais fácil de usar no dia a dia. Você
escolhe as colunas, liga a busca, os filtros do lado e a ordem da lista.
Tudo isso fica numa classe `ModelAdmin`, uma para cada model.

## Arquivos envolvidos

- `edu/admin.py` — classe `MatriculaAdmin` com a configuração da lista

## Passo a passo resumido

1. Abra `edu/admin.py` e troque o registro simples por uma classe `MatriculaAdmin(admin.ModelAdmin)`.
2. Defina `list_display` com as colunas que você quer ver na lista.
3. Adicione `search_fields` para a caixa de busca e `list_filter` para os filtros laterais.
4. Defina `ordering` para a lista já abrir ordenada (mais recentes primeiro).
5. Registre com o decorador `@admin.register(Matricula)` e recarregue o Admin.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

A lista do Admin mostra as colunas úteis, busca por nome e filtra por
curso e data. E você não precisou escrever nenhuma tela nova para isso.

## Erro comum: FieldError ao abrir a lista do Admin

Se um nome em `list_display`, `search_fields` ou `list_filter` estiver
errado, o Admin mostra `FieldError` ("Cannot resolve keyword..."). Confira
se cada nome existe de verdade no model, letra por letra.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/admin.py`](codigo/edu/admin.py)

## Relação com o projeto final

No projeto final, o Admin de `Curso`, `Aluno` e `Matricula` usa esse mesmo
jeito. É assim que a equipe cadastra e confere os dados, sem precisar mexer
direto no banco.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

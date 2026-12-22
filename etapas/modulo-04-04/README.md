# Módulo 4.4 — App comum, Aluno e relacionamentos

## Objetivo

Aqui cada parte ganha o seu lugar. Nasce o app `comum`, com o model
`Aluno` ligado ao usuário do Django. E a `Matricula` passa a apontar para o
aluno com uma chave estrangeira, em vez de guardar o nome como texto solto.

## Arquivos envolvidos

- `comum/models.py` — model `Aluno` (um-para-um com `User`)
- `comum/admin.py` — Admin do Aluno
- `edu/models.py` — `Matricula.aluno` vira `ForeignKey`
- `academico/settings.py` — registra `comum` em `INSTALLED_APPS`

## Passo a passo resumido

1. Crie o app: `python manage.py startapp comum` e registre `'comum'` em `INSTALLED_APPS`.
2. Em `comum/models.py`, crie `Aluno` com `OneToOneField` para o usuário, CPF, telefone e data de nascimento.
3. Registre `Aluno` no Admin (`comum/admin.py`).
4. Rode `python manage.py makemigrations` e `python manage.py migrate`.
5. Em `edu/models.py`, troque o nome em texto por `aluno = ForeignKey(Aluno, on_delete=CASCADE, related_name='matriculas')`.
6. Migre de novo e confira no Admin: um aluno, várias matrículas.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e as
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

O aluno passa a existir por conta própria, ligado ao login do Django. A
matrícula aponta para esse aluno. É essa base que depois sustenta o
cadastro, o login e a dashboard.

## Erro comum: "No changes detected" no makemigrations

Se o `makemigrations` disser que não há mudanças, geralmente o model novo
não foi salvo, ficou no app errado ou o app não entrou em
`INSTALLED_APPS`. Salve o arquivo, confira o app e rode de novo. Sem a
migration, o `migrate` não cria tabela nenhuma.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/comum/models.py`](codigo/comum/models.py)
- [`codigo/comum/admin.py`](codigo/comum/admin.py)
- [`codigo/edu/models.py`](codigo/edu/models.py)
- [`codigo/academico/settings.py`](codigo/academico/settings.py)

## Relação com o projeto final

No projeto final, é o `comum.Aluno` quem faz login e se matricula. A
`edu.Matricula` liga o aluno ao curso e alimenta a `dashboard`.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

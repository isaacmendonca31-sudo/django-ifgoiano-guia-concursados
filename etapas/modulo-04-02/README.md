# Módulo 4.2 — Admin, exibindo dados e página de detalhe

## Objetivo

Aqui o banco começa a ter dados de verdade. Você registra o model no Admin
do Django, cria o superusuário, cadastra registros pela tela pronta do
Admin e mostra esses dados na home e numa página de detalhe, aberta pelo
id.

## Arquivos envolvidos

- `edu/models.py` — model inicial `Matricula`
- `edu/admin.py` — registro do model no Admin
- `edu/views.py` — home lista registros; detalhe busca por id
- `edu/urls.py` — rota de detalhe com `<int:...>`
- `templates/edu/detalhe.html` — página de um registro

## Passo a passo resumido

1. Confira o model em `edu/models.py` e rode `makemigrations` + `migrate` se ainda não rodou.
2. Registre o model em `edu/admin.py` com `admin.site.register(Matricula)`.
3. Crie seu usuário administrador: `python manage.py createsuperuser` (a senha não aparece enquanto digita — é normal).
4. Entre em <http://127.0.0.1:8000/admin/>, cadastre alguns registros e veja como o Admin já deixa criar, ver, editar e apagar registros (o CRUD).
5. Na view `home`, busque os registros com `Matricula.objects.all()` e passe no contexto; no template, percorra com `{% for %}`.
6. Crie a rota de detalhe `matricula/<int:matricula_id>/`, a view com `get_object_or_404` e o template do detalhe.

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

Os dados que você cadastrou no Admin aparecem na home, e cada item leva à
sua página de detalhe. Pense assim: o Admin é a parte de bastidores; a
home é o que a pessoa vê.

## Erro comum: Admin vazio ou senha do createsuperuser "não digita"

Se o model não aparece no Admin, geralmente faltou registrá-lo em
`admin.py`, ou o app não está em `INSTALLED_APPS`. No `createsuperuser`, a
senha não mostra letras nem asteriscos enquanto você digita. Isso é normal:
digite a senha e aperte Enter mesmo assim.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/models.py`](codigo/edu/models.py)
- [`codigo/edu/admin.py`](codigo/edu/admin.py)
- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/edu/urls.py`](codigo/edu/urls.py)
- [`codigo/templates/edu/detalhe.html`](codigo/templates/edu/detalhe.html)

## Relação com o projeto final

Este é o primeiro caminho completo: model, Admin e página. No projeto
final, ele vira isto: os cursos são cadastrados (pelo Admin ou pelo comando
`criar_cursos_exemplo`), aparecem na `home` e abrem em `curso_detalhe`.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

# Módulo 4.5 — Modelo Curso, filtros e mídia

## Objetivo

Aqui o curso passa a existir por conta própria no banco. Você cria o
model `Curso`, com nome, descrição, carga horária e ativo/inativo, e a
matrícula passa a apontar para ele. A home mostra só os cursos ativos. O
aluno também ganha foto, que é um arquivo de mídia.

## Arquivos envolvidos

- `edu/models.py` — `Curso` + `Matricula.curso` como `ForeignKey`
- `edu/admin.py` — Admin de Curso com edição na lista
- `edu/views.py` — home filtra cursos ativos e ordena
- `comum/models.py` — campo `foto` do Aluno
- `academico/settings.py` / `academico/urls.py` — `MEDIA_URL`/`MEDIA_ROOT` em desenvolvimento

## Passo a passo resumido

1. Crie o model `Curso` em `edu/models.py` (nome, descrição, carga horária, `ativo`).
2. Troque o texto do curso na `Matricula` por `ForeignKey(Curso, ...)` e migre.
3. Configure o Admin de `Curso` com `list_editable` para ligar/desligar `ativo` direto na lista.
4. Na home, liste `Curso.objects.filter(ativo=True).order_by('nome')`.
5. Adicione `foto = ImageField(upload_to='alunos/', blank=True, null=True)` ao `Aluno` (requer Pillow) e migre.
6. Configure `MEDIA_URL`/`MEDIA_ROOT` e faça o Django servir a mídia no `urls.py` principal, só em desenvolvimento (`DEBUG`).

Se quiser ver cada passo com calma, com o que deve aparecer na tela e os
blocos **Se der errado**, abra a parte correspondente do [GUIA.md](../../GUIA.md).

## Resultado esperado

A home mostra só os cursos ativos, em ordem alfabética. Você consegue
enviar a foto do aluno pelo Admin e mostrar essa foto na página. Um curso
inativo some da home, mas não é apagado.

## Erro comum: Foto enviada não aparece (404 na imagem)

Se a foto enviada não aparece, geralmente falta uma destas três peças:
`MEDIA_ROOT`/`MEDIA_URL` no settings, a rota de mídia no `urls.py` em
desenvolvimento, ou o `enctype="multipart/form-data"` no formulário de
envio. Confira as três antes de mexer no template.

## Código desta etapa

Na pasta [`codigo/`](codigo/) você encontra os arquivos desta etapa, em
código próprio, simples e comentado. É para ler e comparar com o seu código,
não para rodar sozinho:

- [`codigo/edu/models.py`](codigo/edu/models.py)
- [`codigo/edu/admin.py`](codigo/edu/admin.py)
- [`codigo/edu/views.py`](codigo/edu/views.py)
- [`codigo/comum/models.py`](codigo/comum/models.py)
- [`codigo/academico/settings.py`](codigo/academico/settings.py)
- [`codigo/academico/urls.py`](codigo/academico/urls.py)

## Relação com o projeto final

Este é o desenho final dos dados. O `Curso` alimenta a `home`, a busca
(`buscar`) e a página de detalhe (`curso_detalhe`). A foto do aluno aparece
na `dashboard` do projeto final.

Para ver o sistema completo, abra [projeto-final/](../../projeto-final/).
Para voltar à lista de etapas, abra o [índice de etapas](../README.md).

# Roteiros dos vídeos — um por capítulo

Roteirista: REDATOR 🗡 · Conteúdo: PROFESSOR ✦ (validar) · Produção: CINEASTA ⏵

## Regras de todos os vídeos

- **Curto e não desgastante:** 2 a 4 minutos. Um capítulo, um vídeo.
- **Tom do Luis:** direto, oral, um passo por vez. Sem enrolação e sem
  frase de efeito.
- **Tela:** VS Code o tempo todo, terminal integrado embaixo. Comando
  aparece grande na tela antes de ser executado — a pessoa pausa e cola.
- **Método fixo:** o curso mostra → por que quebra hoje → a correção →
  confira o resultado.
- **Fechamento fixo:** uma cola falada de uma frase + o que vem no
  próximo vídeo.
- Narração abaixo é o texto literal. `[TELA]` é instrução de produção,
  não se lê.

---

## Vídeo 0 — Comece aqui: o que é este guia (2 min)

[TELA: página inicial do guia, depois o sistema final rodando]

**Narração:**

"Ó, presta atenção, porque isso aqui economiza seu tempo. O curso de
Django do IF Goiano é bom — os assuntos são os certos e você pratica o
tempo todo. O problema é o ambiente: o material usa Python antigo,
Django 3.2, Ubuntu e PyCharm. Se você seguir ao pé da letra, trava logo
na instalação.

Este guia acompanha o curso na mesma ordem, mas no seu computador de
hoje: Windows 11, VS Code e Django 5.2 LTS. Cada passo tem o mesmo
formato: o que o curso mostra, por que aquilo quebra hoje, a correção
pronta pra colar e o resultado que tem que aparecer na sua tela.

No fim, você constrói um sistema de matrículas completo: cursos,
cadastro de aluno, login, dashboard, matrícula, busca, paginação e
formulário validado. É a mesma pilha de sistemas reais, inclusive o
SUAP.

Uma regra só: não instale as versões do material. O conteúdo das aulas
continua valendo — só mudam as versões e o lugar dos cliques.

Cola de hoje: curso de um lado, guia do outro. No próximo vídeo, a
gente monta o ambiente."

---

## Vídeo 1 — Começando: público, objetivo e conceitos (3 min)

[TELA: capítulo 1 do guia; depois a tabela de conceitos, um termo por vez]

**Narração:**

"Antes de abrir o editor, três coisas rápidas: pra quem é, o que você
vai conseguir fazer e o vocabulário mínimo.

Pra quem é: quem acabou de entrar no serviço público, quem vai
trabalhar com Python e Django — em especial com o SUAP — e quem já
programa em outra linguagem. Pré-requisito é só noção de Python e de
HTML. Django, banco e Git você aprende aqui.

Agora os conceitos, sem decorar — só pra reconhecer quando aparecerem.
Ambiente virtual, o `.venv`, é a mochila do projeto: cada projeto
carrega as próprias bibliotecas, na versão dele, sem quebrar o outro.
Projeto é a configuração geral; app é o módulo que cuida de uma área.
Rota é o endereço; view é a função que recebe o pedido e devolve a
página; model é a tabela do banco em forma de classe; migration é a
receita que cria e altera essa tabela; template é o HTML com marcações
do Django — e repare: não é Python dentro do HTML, é uma linguagem
própria.

O caminho de toda página é sempre o mesmo: rota, view, model e banco,
template, navegador. Guarda esse fluxo, porque ele organiza tudo —
inclusive sistema grande.

Cola: rota chama, view decide, model guarda, template mostra. Próximo
vídeo: ambiente montado no VS Code, passo a passo."

---

## Vídeo 2 — Ambiente no Windows 11 com VS Code (4 min)

[TELA: VS Code vazio; terminal integrado; cada comando em destaque antes de rodar]

**Narração:**

"Ambiente é onde o curso antigo mais quebra, então vai com calma, um
passo por vez, conferindo cada um.

Primeiro, as ferramentas: Python atual, VS Code e as extensões Python,
Pylance e Django. Nada de PyCharm, nada de Ubuntu.

Cria a pasta do projeto e abre ela no VS Code. Agora o terminal
integrado — é aqui que tudo acontece, não precisa sair do editor.
Cria a mochila do projeto: `py -m venv .venv`. Ativa:
`.venv\Scripts\Activate.ps1`. Se o PowerShell bloquear, é a política
de execução: roda uma vez o `Set-ExecutionPolicy` que está no guia e
ativa de novo.

Confere: apareceu `(.venv)` no terminal? Sem isso, não roda comando
nenhum. Com o ambiente ativo, instala as dependências e seleciona o
interpretador do `.venv` no VS Code. Esse é o início de cada sessão:
abriu o VS Code, ativou o `.venv`, conferiu o sinal.

Git entra desde já, com `.gitignore` — o `.venv` nunca vai pro
repositório. E dois servidores diferentes, não confunde: o `runserver`
entrega as páginas pra você testar; o banco padrão é SQLite, um arquivo
local, sem instalar servidor nenhum. PostgreSQL é opcional, no fim do
capítulo, como ponte pro SUAP.

Fecha com o checklist do guia: se todos os itens conferem, o ambiente
está pronto. Cola: sem `(.venv)` no terminal, não rodo comando nenhum.
Próximo: os módulos 1 a 3, a primeira página no ar."

---

## Vídeo 3 — Módulos 1 a 3: primeira página, rotas e templates (4 min)

[TELA: VS Code; projeto sendo criado; navegador ao lado]

**Narração:**

"Agora sai do papel. Módulo 1: cria o projeto, sobe o servidor com
`python manage.py runserver` e abre o endereço local no navegador.
Apareceu a página do Django? Ambiente e projeto estão vivos. Para o
servidor com Ctrl+C no terminal — ele só roda enquanto o terminal
estiver aberto.

Módulo 2: apps, rotas e views. Você cria o app, registra ele no
projeto, escreve a view e liga a rota nela — sempre com nome na rota,
porque link se faz pelo nome, não pelo endereço escrito na mão. O
fluxo que você guardou aparece inteiro aqui: o navegador pede, a rota
chama a view, a view devolve a resposta.

Módulo 3: templates e arquivos estáticos. A página sai da view e vai
pro arquivo HTML, com o contexto preenchendo os dados. CSS e JavaScript
ficam em `static/` e você aponta pra eles com a marcação certa no topo
do template. Se o CSS não carregar, confere três coisas: a marcação no
topo, o caminho do arquivo e o log do servidor.

Em cada módulo, o guia mostra o que o curso faz, o que quebra nas
versões atuais e a correção. Terminou o módulo, confere seu código na
pasta da etapa correspondente.

Cola: rota chama, view decide, template mostra. Próximo vídeo: dados
de verdade, com Admin e relacionamentos."

---

## Vídeo 4 — Módulo 4, partes 1 a 3: templates e Admin (3 a 4 min)

[TELA: base.html e partials; depois /admin/ no navegador]

**Narração:**

"Parte 4.1: organizar os templates. Herança é o `base.html` com o que
todas as páginas têm em comum, e cada página filha preenchendo o bloco
dela. Partial é outra coisa: um pedaço reutilizável, como cabeçalho e
rodapé, incluído onde precisa. O material chama os dois de herança —
não são. Contexto é o dicionário que a view entrega pro template, e os
links passam a usar o nome da rota.

Parte 4.2: dados de verdade. O model vira tabela com `makemigrations`
e `migrate` — a receita e a aplicação da receita. Registra o model no
Admin, cria o superusuário e entra no painel. A senha do
`createsuperuser` não aparece enquanto você digita: é assim mesmo,
digita e confirma. E coloca o `__str__` no model, senão a listagem
mostra aquele nome genérico de objeto.

Parte 4.3: o Admin utilizável. Colunas escolhidas, busca, filtro
lateral e paginação — tudo numa classe de configuração. Se der
`FieldError` ao subir, é nome de campo errado na lista: confere letra
por letra contra o model.

Cola: herança monta a página, partial repete o pedaço, Admin mostra o
dado. Próximo: aluno, curso e relacionamentos."

---

## Vídeo 5 — Módulo 4, partes 4 a 7: aluno, curso, login e CSRF (4 min)

[TELA: models.py dos dois apps; telas de cadastro e login]

**Narração:**

"Parte 4.4: nasce o app `comum`, com o model Aluno ligado ao usuário do
Django. Relacionamento tem nome certo: é chave estrangeira e um pra um,
não herança. E o caminho de volta se acessa pela instância, com nome
que diz o que volta.

Parte 4.5: o model Curso, com filtros na listagem — só curso ativo,
ordenado — e mídia: foto e arquivo enviado ficam em `media/`, separados
dos estáticos. No banco vai só o caminho do arquivo.

Parte 4.6: as telas de cadastro, login e dashboard, com as rotas
nomeadas desde o início.

Parte 4.7: GET e POST. GET coloca dado na URL e serve pra ler: buscar,
filtrar, paginar. POST envia no corpo e serve pra mudar algo: login,
cadastro, matrícula. Senha nunca vai por GET. E todo formulário POST
leva o token CSRF dentro do form — sem ele, o servidor responde 403, e
isso é a proteção funcionando, não defeito.

Cola: GET lê, POST muda, CSRF protege. Próximo vídeo: autenticação
completa e o sistema utilizável."

---

## Vídeo 6 — Módulo 4, partes 8 a 11: autenticação, busca e formulários (4 min)

[TELA: login funcionando; dashboard; busca com paginação; cadastro com erro]

**Narração:**

"Parte 4.8: autenticação de verdade. Login confere e-mail e senha,
mensagem genérica quando falha — sem revelar se o e-mail existe — e a
dashboard só abre pra quem está logado. Matrícula e desmatrícula são
POST, com confirmação, e o sistema confere se aquela matrícula é
daquela pessoa. Logout também é POST. Nada de apagar registro por link.

Parte 4.9: busca, mensagens e paginação. A busca testa o termo que a
pessoa digitou, as mensagens de sucesso e erro aparecem na tela — não
no terminal — e a lista é ordenada antes de paginar, senão o item
repete entre as páginas.

Parte 4.10: Django Forms. O formulário valida no servidor, campo a
campo, com tipo certo pra cada dado — data é data, não texto. Campo
vazio não pode quebrar a validação.

Parte 4.11: ModelForm salva o cadastro inteiro, usuário e aluno numa
transação só, senha guardada com hash e nunca mostrada. Salvou,
redireciona com mensagem de sucesso.

Cola: quem entra é conferido, quem age é dono, quem salva valida
antes. Próximo: a avaliação do curso e a ponte pro SUAP."

---

## Vídeo 7 — Avaliação do curso e relação com o SUAP (3 min)

[TELA: tabela de notas; depois o capítulo do SUAP]

**Narração:**

"Este vídeo é a avaliação honesta do curso. Cada módulo recebeu nota
de 1 a 5 em cinco critérios: pertinência, clareza, prática, material e
atualidade. O detalhe de cada nota está no guia — aqui vai o resumo.

Pontos fortes: a progressão constrói um sistema de verdade, os assuntos
são os do trabalho real e você pratica o tempo todo. Limitações: o
ambiente está defasado, o material tem erros que quebram o código,
algumas práticas ensinadas são inseguras e falta a parte de trabalho em
equipe — testes, permissões, produção.

Veredito: recomendo com ressalvas. As ressalvas são duas: não usar as
versões do material e não copiar o código sem conferir. Com o guia do
lado, as duas têm contorno.

E o SUAP: é Python com Django e PostgreSQL, organizado em módulos. A
pilha é a mesma que você acabou de aprender — rota, view, model,
template. O que estudar depois está listado no fim do capítulo, na
ordem.

Cola: o curso entrega a base; o guia corrige o caminho; o SUAP é onde
isso vira trabalho."

---

## Vídeo 8 — O que muda do material e erros rápidos (3 min)

[TELA: tabela de adaptações; depois a tabela de erros, busca pelo sintoma]

**Narração:**

"Último vídeo, e é o de consulta. A primeira tabela mostra, tema por
tema, o que o material faz e o que você deve fazer: versões, comandos,
estrutura, rotas, models, autenticação, formulários. Quando a aula
mostrar um jeito e o guia mostrar outro, é essa tabela que explica o
porquê.

A segunda é a que salva seu dia: erros rápidos. Você procura pelo
sintoma exato — a mensagem que apareceu na sua tela — e encontra a
causa provável e a correção, com a seção pra voltar se precisar do
passo completo. `ModuleNotFoundError` de distutils é versão antiga.
403 ao enviar formulário é token CSRF faltando. CSS que não carrega é
marcação ou caminho. Erro conhecido não é erro misterioso.

Guarda os dois capítulos nos favoritos. Daqui pra frente, travou,
procura pelo nome do erro antes de qualquer outra coisa.

Cola final: o curso mostra, o guia corrige, você confere. Bom estudo —
e bom trabalho."

---

## Pendências de coordenação

- PROFESSOR ✦: validar conteúdo e ordem contra os capítulos; apontar
  qualquer passo que o vídeo resume demais.
- CINEASTA ⏵: confirmar duração real por roteiro na leitura em voz alta;
  comando na tela grande e pausável em todos os vídeos de passo a passo.
- REDATOR 🗡: revisão de web writing dos textos do guia segue em
  paralelo — forma escaneável, importante em destaque, sem cortar
  conteúdo.

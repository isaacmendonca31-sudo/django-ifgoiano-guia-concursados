# Plano de design — mini site do guia Django

Direção aprovada pelo Luis: identidade profissional pesquisável padrão
GSOF, com **clareza acima de efeito**. Quem abre o site é um concursado
seguindo a aula do IF Goiano: ele precisa saber, em segundos, onde está,
o que fazer agora e onde procurar quando algo quebra.

## Identidade

- Base branca e limpa; azul institucional só para orientar (link,
  capítulo atual, busca, título de seção, botão principal).
- Nada de gradiente decorativo, fundo quadriculado, fonte editorial ou
  card enfeitado. O visual antigo (verde Django, creme, serifada grande)
  parecia página de produto, não manual de trabalho.
- O site continua sendo material de estudo independente: a identidade
  GSOF aqui é padrão de organização e legibilidade, não uso de marca
  oficial.

## Cores

| Token | Valor | Onde entra |
|---|---|---|
| Azul principal | `#0F4C9C` | Botão principal, capítulo atual, links, busca ativa |
| Azul escuro | `#0B2E59` | Cabeçalho de tabela, bloco de código, rodapé de capítulo |
| Azul claro | `#E3EEFA` | Fundo do capítulo atual, avisos de orientação, código inline |
| Fundo | `#FFFFFF` | Página |
| Fundo suave | `#F4F7FB` | Barra lateral, faixas de apoio |
| Texto | `#16233A` | Corpo e títulos |
| Texto de apoio | `#52627A` | Resumos, legendas, metadados |
| Linha | `#D7E1EE` | Bordas e divisórias |

Verde, âmbar e vermelho só com significado: resultado esperado, aviso e
erro. Nunca como decoração.

## Tipografia

- Texto e títulos: Calibri, "Segoe UI" e fontes do sistema — a mesma
  família dos manuais GSOF, legível em tela de trabalho.
- Código: Cascadia Code, Consolas e mono do sistema.
- Título da página diz o que a página é, em tamanho de manual
  (não de cartaz). Corpo de leitura entre 16px e 18px, linha de 1,75,
  largura máxima confortável para ler sem perder a linha.

## Layout por página

- **Barra lateral:** capítulos em ordem, numerados porque são sequência
  real de estudo. Capítulo atual marcado em azul claro com barra à
  esquerda. Progresso simples: "X de 8 capítulos concluídos".
- **Topo:** busca grande e óbvia, com exemplo do que procurar
  (erro, comando ou conceito). No celular, menu, busca e tema cabem sem
  apertar.
- **Início:** título direto ("Guia Django para concursados"), uma frase
  do que é, os três passos de uso (abrir a aula, seguir o capítulo,
  conferir o resultado), o método do guia e a lista de capítulos em
  linhas ordenadas — cada linha com número, título que diz o conteúdo,
  resumo curto e seta. Sem grade de cards iguais.
- **Capítulo:** caminho "Início / Capítulo N", título claro, resumo do
  que a pessoa vai conseguir fazer, sumário lateral no desktop e
  anterior/próximo no fim. Seções numeradas como no material, para a
  pessoa achar o mesmo ponto na aula.
- **Caixas:** "Resultado esperado", "Se der errado" e "Aviso" com rótulo
  em linguagem comum e cor com significado.
- **Tabelas e código:** rolagem horizontal própria no celular, nunca
  estourando a página. Botão "Copiar" visível em cada bloco de código.

## Elemento memorável

O método do guia, dito na página inicial e repetido nos capítulos:
**o curso mostra → por que quebra hoje → a correção no VS Code.**
É isso que diferencia o guia do material original; o resto fica quieto.

## Movimento

Um momento só: resposta à ação da pessoa (menu abre, busca mostra
resultado, capítulo marcado). Sem fade em seção, sem hover pulando.
`prefers-reduced-motion` respeitado.

## Conferência

Oito larguras — 320, 360, 390, 430, 768, 1024, 1280 e 1440px — na
página inicial e em capítulo, sem rolagem horizontal da página, sem
botão cortado e sem título estourando. Prints reais antes de entregar.

## Identidade Bancada Azul (Designer ✎, 2026-12-18)

- Símbolo: **D-janela com cursor âmbar** — a janela do editor onde o
  concursado digita, com o cursor aceso.
- Base branca profissional, azul GSOF `#0F4C9C` só onde orienta;
  âmbar é o cursor/progresso, vermelho só erro, rosa claríssimo só na
  nota de margem de conceito ("Guarde isto").
- Capítulos como **tracklist** com linha de rota tracejada e estrela
  como nó; código em **aba de editor**; tema escuro é a mesa de estudo
  noturna, azul-noite com texto quente.
- Repertório do Luis na estrutura, sem anime, neon ou fundo escuro
  dominante para o iniciante.

## Folha de Projeto — identidade vigente (Designer ✎, substitui Bancada Azul)

Papel `#FDFDFB`, grafite `#232A31`, caneta azul `#1D4E9E`, vermelho de
correção `#B3372C` (só erro), marca-texto `#FFE9A8` (só importante),
verde conferido `#1E7A4C` (só resultado), pauta `#E3E8EE`. Símbolo:
D em traço de caneta em folha com dobra + linha de cota. Capítulo é
prancha com carimbo (Capítulo/Objetivo/Antes/Ao final/Código da
etapa), sem eyebrow nem pílula. Escuro: folha à noite sob luminária,
`#141A21`, marca-texto vira sublinhado âmbar. Raio único 8px; caixa
só para código, resultado e erro.

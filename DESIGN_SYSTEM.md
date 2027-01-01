# Sistema visual · Triângulo OCR

Vale desde a v2.24; a v2.26 acrescentou a letra a 200 %, as telas deitadas e a configuração com a ação sempre à vista; a v2.27, a janela de anotar um termo, o que é próprio do iPhone e o lugar na página ao virar o aparelho; a v2.28, a página com o teclado aberto, a régua de porcentagem, os meses do Histórico e a saída de arquivos; a v2.29, a ajuda de cada tela, a opção explicada antes do toque e a sessão apagada que volta; a v2.30, o 0 da régua contado como nota; a v2.31, o guia sensorial, a roda, a janela da nota, o retrogosto cronometrado e o relatório por xícara; a v2.32, a prova em pares, com a mesa de seis xícaras, o atributo que importa e a régua que vai de uma chance a outra; a v2.35, o tema claro e o tamanho da letra à escolha, as provas marcadas, o plano lido em frases e a lista dos detalhes ao lado do relatório; a v2.36, a hipótese escrita antes da torra, o veredito dela e a prova que espera a próxima batelada; a v2.37, a prova guiada pelo relógio, a revelação pelo que está escrito no fundo da xícara e os nomes que mudam com o momento; a v2.38, o tempo da bancada por etapa e a montagem que liga a chaleira e purga o moedor. Consultar antes de criar ou mudar qualquer tela. O porquê de cada mudança, com as notas de antes e depois, está em `DESIGN_EVOLUTION.md`. O sistema mora em dois lugares do `index.html`: os tokens e componentes na folha de estilo (`:root` em diante) e as peças que montam o HTML no script (bloco "peças do sistema visual"). `node testes/desenho.js` recusa o que foge dele.

---

## 1. Conceito: a mesa vista de cima

O app é usado em pé, com uma xícara na mão, por quem não pode ser influenciado pela tela. O desenho parte da mesa de cupping vista de cima, e disso saem três regras:

| Ideia | Como aparece | Por quê |
|---|---|---|
| **O círculo é a xícara** | Posição na mesa, amostra A/B, ponto do relógio, rodada do triângulo e a roda de famílias, que é uma xícara cortada em fatias. Nada mais é redondo. | Quem vê um círculo sabe que é uma xícara, ou o lugar onde a prova está. |
| **O tempo é uma régua** | O que passou é traço cheio, o agora é um ponto, o que falta é traço fino. Vale para o relógio, para os passos e para as quatro etapas na barra. | A mesma leitura em três escalas: segundos, passos e sessão. |
| **O resto é papel** | Letra, espaço e linha fina. Preenchimento só no que se toca ou no que decide. | Uma superfície cheia chama a atenção; se tudo é caixa, nada chama. |

**A ação principal fica sempre no mesmo lugar**: no celular e no tablet, na barra do rodapé, em toda a largura, ao alcance do polegar. Com o celular deitado, embaixo da coluna da esquerda. No computador, logo abaixo do conteúdo.

**Não é daqui:** cartão dentro de cartão, degradê, sombra em conteúdo, botão em forma de pílula, emoji ou símbolo no lugar de ícone, cor sem função, texto em caixa alta (só a assinatura da marca).

---

## 2. Tokens

Nenhum valor é escrito à mão fora do `:root`.

### Cor

Dois temas e o papel. O **escuro** é o padrão: mesa de prova, luz baixa, tela que não ilumina as xícaras. O **claro** (v2.35), para mesa clara ou luz do dia, é o papel da ficha: fundo quente, tinta petróleo. Quem escolhe é a pessoa, em Preferências; "Igual ao aparelho" segue o sistema. Só os valores mudam: `:root[data-tema=claro]` troca os tokens, e nenhuma regra de componente sabe em que tema está.

| Token | Escuro | Claro | Uso |
|---|---|---|---|
| `--bg` | `#0a1c20` | `#faf7f2` | fundo da página e dos campos dentro de janela |
| `--s1` | `#10272c` | `#f1ebe2` | apoio: recado, janela, campo, cartão da decisão |
| `--s2` | `#17343b` | `#e6ddd0` | controle em repouso: botão secundário, opção, chip |
| `--s3` | `#214650` | `#dccfbe` | controle sob o cursor ou o dedo; trilho da régua |
| `--linha` | `#25454c` | `#dbd1c4` | divisória. Só organiza, nunca carrega informação |
| `--contorno` | `#5a7f87` | `#6b7f82` | contorno de campo e de xícara (≥ 3:1) |
| `--ink` · `--ink-2` · `--ink-3` | `#f6efe6` · `#c9d3d0` · `#a2b2b1` | `#12262a` · `#33474b` · `#495b5e` | texto principal · apoio · legenda e rótulo |
| `--acao` | `#66c2c6` | `#0b5a66` | uma cor só para tudo o que se toca e para o agora. `-cursor` e `-toque` são os estados; `-aviso`, a do botão dentro do aviso, que tem o fundo invertido |
| `--selecao` | `#143a40` | `#cfe2e1` | fundo do que está marcado, sempre com anel de 2 px em `--acao` |
| `--a` · `--b` | `#f4dec6` · `#db8752` | `#5d3007` · `#b1592a` | amostra A (referência) e B (variante, cobre). **Sempre com a letra**, em `--sobre-amostra`. No papel o pêssego sumiria: A passa a ser o café |
| `--cafe` · `--sobre-cafe` | `#1a120d` · `#f6efe6` | `#2a1a10` · `#faf7f2` | o líquido na xícara e o que se escreve nele |
| `--atencao` · `--faixa` | `#eac565` | `#6f4e00` · `#f2d58a` | cuidado, demonstração · faixa de tela privativa |
| `--erro` | `#fa8ca4` | `#9c1c3a` | erro e ação que apaga |
| `--assina*` · `--simbolo*` | pêssego, caramelo | petróleo, café, cobre | assinatura e símbolo da barra: as cores da marca que se leem naquele fundo |
| `--brand-*` | petróleo, café, cobre, caramelo, pêssego | os mesmos | marca: escudo. Não usar em controle |

Contraste medido, conforme a superfície: no escuro, `--ink` 9,0 a 15,3, `--ink-2` 6,7 a 11,4, `--ink-3` 4,6 a 8,0, `--acao` 4,9 a 8,4; no claro, 10,3 a 14,7, 6,4 a 9,2, 4,7 a 6,7 e 5,1 a 7,4. `desenho.js` confere os pares nos dois temas, e a auditoria mede cada texto no fundo em que ele de fato aparece. Nenhum estado depende só da cor: vem com ícone, palavra, forma ou peso.

- **A cor e a letra entram antes de a página aparecer** (`<script data-cedo>`, no alto do arquivo): sem isso, quem usa o claro veria a tela escura piscar a cada abertura.
- **iPhone com o app instalado:** as horas do sistema são sempre brancas; no claro, a faixa atrás delas fica petróleo (`data-ios`).

### Letra

Inter, embutida no arquivo com os 292 caracteres que o app usa (o app funciona sem internet). Três pesos: 400 texto, 500 rótulo e controle, 600 título. Tamanhos em `rem`, para acompanhar a letra do aparelho.

| Token | Tamanho / linha | Uso |
|---|---|---|
| `--t-display` | 36/40 · 44/48 (≥ 600) | pergunta da prova, abertura da tela inicial |
| `--t-titulo` | 28/32 · 32/36 (≥ 600) | título da tela |
| `--t-secao` | 22/28 | seção |
| `--t-sub` | 18/24 | eixo da ficha, dobra, manchete do relatório |
| `--t-corpo` · `-f` | 16/24 | texto · texto forte |
| `--t-controle` | 16/20 | botão, opção |
| `--t-apoio` · `-f` | 14/20 | apoio, tabela, rótulo de campo |
| `--t-legenda` | 12/16 | etapas, marcas da régua, selo |
| `--t-num` · `--t-num-g` | 32 · 56 | relógio |

**O tamanho é de quem lê** (v2.35): `--letra` vale 1, 1,125 ou 1,25 (Normal, Grande, Maior, em Preferências) e multiplica a letra que o aparelho já usa, até o dobro da normal, que é o que a auditoria cobre. Nada de tamanho em px que não acompanhe.

Números que se comparam ou que mudam sozinhos usam `font-variant-numeric:tabular-nums` (classe `.num` ou a regra do componente). Texto corrido não passa de `--medida` (64 letras).

### Espaço, raio, medidas

- **Espaço**, passo de 4: `--e1` 4 · `--e2` 8 · `--e3` 12 · `--e4` 16 · `--e5` 20 · `--e6` 24 · `--e8` 32 · `--e10` 40 · `--e12` 48 · `--e16` 64.
  - 4 a 8 dentro de um item · 12 a 16 entre itens · 24 entre blocos · 40 entre seções.
- **Raio**: `--r1` 4 parte interna e selo · `--r3` 12 controle e recado · `--r4` 16 superfície da decisão · `--r6` 24 janela · `--rx` 50 % **só xícara e ponto**.
- **Toque**: `--toque` 52 (mínimo de qualquer alvo) · `--toque-g` 56 (ação principal).
- **Linha**: `--traco` 1 · `--traco-f` 2 · `--anel` o traço do anel de foco, que some depois de um toque (seção 5).
- **Ícone e selo A/B**: `--ico-p` 1rem · `--ico` 1,25rem · `--ico-g` 1,5rem.
- **O que acompanha o texto é medido em letras (`rem`)**: ícone, selo, coluna de número, coluna de rótulo. **O que é do dedo ou da página é medido em px**: toque, margem, raio, traço. Ícone em px ao lado de letra a 200 % fica pequeno e desalinhado; margem em rem rouba a largura de quem mais precisa dela.
- **Largura**: `--foco` 640 leitura · `--lado` 400 instrumento · `--larga` 1152 página.
- **Sombra**: só no que flutua. `--sombra-2` aviso · `--sombra-3` janela.
- **Tempo**: `--d1` 120 ms cor · `--d2` 180 ms estado e abertura · `--d3` 240 ms janela · `--d4` 1600 ms realce de uma etapa que mudou sozinha, com `--curva`. Tudo parado em `prefers-reduced-motion`.
- **Camadas**: `--z-acoes` 10 · `--z-barra` 20 · `--z-janela` 60 · `--z-aviso` 80.
- **Medidas locais**, que mudam com o lugar e por isso não têm valor fixo: `--topo` e `--pe`, o que as barras cobrem em cima e embaixo, e `--h-tb`, a altura da linha do app. Quem mede é `medir()`, a cada mudança de tamanho das barras (`observa()`): nunca escrever a altura de uma barra à mão. `--larg` é a largura do próprio aviso, de onde sai a margem do texto; `--hora`, a largura da hora do relógio no corpo de letra em uso; `--min`, a menor coluna que serve a um par de campos.

---

## 3. Composição

Três larguras e quatro telas baixas. O verificador recusa um limite que esteja no código e não aqui, ou aqui e não no código:

| Faixa | Margem / calha | O que muda |
|---|---|---|
| até 599 (celular) | 16 / 16 | uma coluna; tabela larga vira bloco rotulado; ação no rodapé; janela sobe de baixo |
| 600 a 1247 (tablet) | 32 / 24 | A e B lado a lado; ação ainda no rodapé |
| 1248 ou mais | 48 / 32 | conteúdo à esquerda e instrumento (relógio; na configuração, o plano lido em frases e o checklist) à direita, sempre à vista; mais alto que a janela, ele sobe com a página até o fim dele aparecer, e ali fica (`--h-lado`). Ação abaixo do conteúdo. Vale em qualquer altura: janela larga e baixa é computador, não celular deitado |
| celular deitado (600 a 1247, altura até 540 e de pelo menos 17em) | 32 / 24 | duas colunas, 2 para 3 (a esquerda nunca menor que 16rem): à esquerda onde estou, o relógio e, sempre embaixo, a ação; à direita o que fazer. Título da tela e dos blocos descem um corpo cada um. A barra do app sai de cena ao rolar. Com altura até 340 (barra do navegador à vista), do relógio fica a hora e o que fazer, e no mapa dos pares a letra da amostra vai para o lado do código. Na ficha o texto de apoio sai, porque o relógio já diz; na revelação ele vai para a coluna da ação, e cada xícara fica ao lado do código dela |
| celular deitado com letra ampliada (600 a 1247, altura até 540 e menos de 17em) | 32 / 24 | as duas colunas não cabem: fica uma, com a ação presa no rodapé e a barra do app rolando com a página. Em qualquer janela de até 540 de altura, o título da pergunta desce um corpo e a xícara vai a 36 % da altura |
| tela baixa e estreita (altura até 480 e largura até 599) | 16 / 16 | uma coluna, e a barra do app rola com a página para sobrar mesa. A da ação fica: só `medir()` a solta |
| tablet deitado (600 a 1247, altura de 541 ou mais) | 32 / 24 | o relógio ao lado do título, em duas colunas iguais: ele fica em cima da xícara da direita, sempre no mesmo lugar; o resto em toda a largura |

- **O que se usa em cada passo cabe na primeira tela** com a letra normal, em toda faixa menos a baixa e estreita: as xícaras do mapa, os campos da etapa, o que está escrito nos dois fundos, as réguas do passo, as xícaras da pergunta, os fundos dos três pares. O que só vale depois de um toque (a nota de cada xícara, nos pares) já tem o lugar guardado; em tela baixa não há lugar, e a página o traz para cima da barra, com a xícara escolhida ainda à vista. É o que os roteiros `primeira390`, `deitado844` e `deitado1024` conferem. Com a letra ampliada, o tablet mostra o mesmo, menos as réguas a partir do segundo eixo (`primeira768letra`); o celular em pé, a primeira régua do passo e as duas opções da revelação, sem o desenho das xícaras, e montar, escrever e escolher pedem uma rolagem (`primeira390letra`); deitado, a ação e a palavra de cada xícara (`deitado844letra`).
- **Virar o aparelho não tira ninguém do lugar** (`marca`, desde a v2.27): a página volta a mostrar no alto o mesmo bloco, ou o campo em uso, e desvirar devolve ao ponto de partida, também com uma janela aberta. Com A e B lado a lado, vale o da esquerda; no relatório em duas colunas, a parte que se lê, nunca a lista ao lado. Tela nova não precisa de nada para isso.
- **O teclado encolhe a página e não troca o desenho dela** (desde a v2.28). `interactive-widget=resizes-content` faz a página terminar onde o teclado começa: é o que mantém a ação, o campo e o aviso à vista. Baixa assim, ela cairia nas regras de tela baixa, e o campo mudaria de coluna no meio da palavra. Em aparelho de toque, enquanto se escreve, as regras de altura que iam mudar ficam como estavam (`seguraDesenho`). O que precisa reagir ao teclado se decide em `medir()`, nunca numa `@media` de altura; e tamanho em `vh` usa `var(--vh,1vh)`.
- **Por que 1248:** é a página de 1152 com duas margens de 48. Um tablet deitado (1180, 1024) fica na faixa de tablet: é tocado, não clicado.
- **Até 359**: linhas de rótulo e botões empilham.
- **O aparelho decide por `@media`; o encaixe, pelo contêiner.** `@media` só para o que depende do aparelho (margem, barra no rodapé, tela deitada). O que depende de caber usa `@container pagina (width < …rem)`: a medida em `rem` responde à letra ampliada, à coluna estreita da tela deitada e ao zoom, com uma regra só. São contêiner `pagina` o `#app`, a caixa da janela, as colunas da tela deitada e a coluna do conteúdo no relatório largo; `folha` é só o `#app`, para o que depende da tela inteira; `barra` é a barra do topo.

| Contêiner | O que muda |
|---|---|
| `folha` ≥ 56rem | relatório: os detalhes deixam de ser dobras e viram uma lista à esquerda, com a parte escolhida ao lado. Vale no computador e no tablet deitado; com a letra a 150 % ou mais, volta a ser dobra. Treino: o que fazer agora e as palavras na primeira linha, as duas listas lado a lado embaixo |
| `pagina` ≥ 40rem | rodapé da tela inicial e do relatório numa linha só; menos que isso, o texto se espremeria em quatro |
| `pagina` < 40rem | celular deitado: somem os pontos da trilha ("Rodada 2 de 12" já diz) e a linha acima do título não dobra. Onde "Como fazer?" divide essa linha, eles somem em qualquer largura |
| `pagina` ≥ 35rem | os nomes das sete etapas da prova aparecem embaixo dos traços (`.linha-e`); menos que isso, só os traços, com o nome da etapa de agora ao lado da hora |
| `pagina` < 35rem | tabela larga vira blocos com o nome de cada dado (`.empilha`) |
| `pagina` < 33.5rem | tabela de planos em blocos; das âncoras da régua fica só "1 … · 10 …" |
| `pagina` ≥ 33rem | nome e valor em duas colunas largas (`.kv`, resumo do relatório); na tela inicial, a mesa ao lado do título e "Consultar" em três colunas; no treino, três blocos lado a lado (`.trio`) |
| `pagina` < 30rem | prévia do .alog em blocos. Na montagem, a xícara desce para 128 px (7rem com a letra ampliada), e os passos ficam inteiros acima do botão |
| `pagina` < 26rem | esquerda e direita (ou A e B) uma embaixo da outra |
| `xicara` < 14.75rem | mede a coluna de uma xícara, e não a página, porque no computador há outra coluna ao lado. Os três estados não cabem numa linha: "Percebi algo" em cima, inteiro, e os dois sem sinal embaixo |
| `pagina` < 20rem | plano do triângulo: a régua da chance em cima do número, e não ao lado. Famílias e momentos em botões (`.lex-ir`): duas colunas, em vez de três; uma só abaixo de 13rem. Na ficha, "Sua ficha" sai da linha do passo, para "Como fazer?" ficar nela. Tempo da bancada: o nome da etapa em cima da faixa, e não ao lado; quatro etapas para escolher (`.seg.quatro`), em duas filas |
| `pagina` < 19rem | na montagem, a marca de cada xícara um corpo abaixo. Mapa da prova em pares: o nome do par em cima das duas xícaras, e não ao lado. Tabela da hipótese: sai o cabeçalho, e cada valor leva o seu rótulo, ao lado ou, abaixo de 16rem, em cima |
| `pagina` < 16rem | letra a 200 % no celular: nome e valor empilham, o nome do eixo sobe para a própria linha, cada rodada vira um bloco. A hora do relógio abre a frase da fase, na mesma linha. No Histórico, "mais 5 sessões" desce para baixo do nome do mês. Sai o que o texto já diz: o cadeado da faixa; na ficha, a linha de etapas e o texto de apoio; na revelação, o desenho das xícaras |
| `pagina` < 13rem | a régua ganha a linha inteira, com a nota embaixo; o título da prova desce para o tamanho de título comum; da linha do passo fica "3 de 4". No guia, a volta é só a seta. Três opções vão uma embaixo da outra, e quatro, em duas filas. Nas provas de uma hipótese, a data sobe para cima do nome |
| `pagina` < 10.5rem e < 9.5rem | celular estreito com letra a 200 %: títulos e opção um tamanho abaixo, a frase da fase embaixo da hora, quatro opções em duas filas, "Anotar" embaixo do termo, o nome das dobras um corpo abaixo, no diagnóstico o selo da amostra em cima do nome e, no Histórico, a data em cima do nome |
| `barra` ≥ 20rem | celular: marca, etapas e ajuda numa linha só; menos que isso, as etapas descem |
| `barra` < 13rem | iPhone com a letra ampliada: o nome do app cede o lugar a "Instalar" |
| `barra` < 30rem | na sessão, o nome do app cede o lugar às etapas. O símbolo sozinho continua um alvo inteiro (52 px) |
| `barra` < 36rem | aviso de gravação: os botões vão para baixo da frase |

Regra nova de encaixe: medir em qual largura **em rem** a peça deixa de caber e usar esse número, não o de um aparelho. O roteiro `larguras` passa pelos valores entre um aparelho e outro.

- **A coluna acompanha a letra.** Rótulo e campo lado a lado têm largura em `rem` e passam para baixo quando não cabem (`flex-wrap`, `auto-fit`). Largura em px corta o texto de quem usa letra grande.
- **Nada anda sozinho.** O que muda com o tempo (fase do relógio, hora com dois algarismos, aviso) já ocupa o lugar do maior texto que vai ter. A pessoa pode estar a ponto de tocar o que vem embaixo.
- **Nem linha comprida, nem fim colado.** Texto corrido para em `--medida` (o verificador recusa linha de mais de 90 letras) e a página termina com 24 px livres, ou com a área segura do aparelho.
- **O título da tela é o maior título da tela.** Onde ele desce um corpo (celular deitado), os dos blocos descem junto. O relatório é a exceção: ali o maior é a resposta.
- **O número não se separa do que ele conta** ("18 xícaras", "rodada 3", "≥ 10"), nem uma palavra inteira se parte: código comprido numa palavra só quebra dentro da própria coluna.
- **Tela sem nada para a coluna da direita** (espera, com o celular deitado) fica centrada na página, não na coluna da esquerda.
- **Um eixo à esquerda.** Texto, campo, linha e botão começam na mesma vertical. Exceções: tela de momento (centralizada) e o texto dentro de recado e de lista.
- **Ícone na margem, texto na linha do texto de baixo.** Numa linha que começa por ícone ou selo, o texto cai na mesma vertical do que vem logo abaixo: a 24 px da margem no preparo (faixa e passos), a 32 no relatório (faixa, "Início", códigos e confiança), a 40 nas listas do início (itens e assinatura). A coluna do ícone tem a largura do selo (`--ico-g`), que cresce com a letra, e depois dela vêm 0, 8 ou 16 px: um espaço fixo, medido na letra normal, se desfaz com a letra ampliada. Por 1 a 6 px, a auditoria recusa: quase alinhado parece erro.
- **Títulos de tela são a tarefa** ("Monte as duas xícaras") **ou a pergunta** ("Qual xícara é diferente?").

---

## 4. Peças

### Moldura e navegação

| Peça | Como usar |
|---|---|
| `tela({tipo, faixa, anel, sobre, id, titulo, lead, passos, lado, corpo, acoes, depois})` | **Toda tela da prova.** `sobre` linha acima do título (de quem é, passo) · `passos` a trilha, embaixo da frase que ela explica · `lado` relógio · `acoes` barra principal · `depois` saídas (voltar, descartar), acima da barra na tela e antes dela na ordem do Tab |
| tipo `momento` | passar o aparelho, resposta guardada: `anel` com ícone, tudo centralizado |
| `volta(act, rótulo)` | volta das telas de consulta, na linha acima do título. Do relatório para o Histórico, volta à mesma sessão, com a busca que estava |
| `secao(título, html)` · `.secoes` · `.duas-col` · `.treino` | seções de página; em `.duas-col`, principal e apoio no computador; em `.treino`, duas colunas iguais, na mesma ordem do celular |
| `.faixa` | a tela inteira está num modo: "Tela privativa", "Demonstração". Uma por tela |
| `.rel-partes`, com `.rel-lista` | os detalhes do relatório onde a folha é larga: os nomes à esquerda, presos no alto enquanto se lê, e uma parte aberta à direita, com o nome dela em título. São as mesmas dobras (`det`), com o título escondido: a lista só abre e fecha (`abreParte`), e procurar na página, imprimir e a tela estreita continuam valendo. Uma sessão chega com a parte que mais diz (`data-primeira`): a ficha, os pares ou o triângulo. Trocar de parte no meio de uma comprida volta ao começo dela |
| `trilha(total, agora)` | as rodadas do triângulo: feita · agora · a fazer. Nunca diz se acertou. Série comprida: os pontos descem inteiros para a linha de baixo. Some acima de 18. A ficha não a usa: "passo 2 de 4" basta, e o lugar é de "Como fazer?" |
| `.stages` | as quatro etapas; a linha de baixo da barra é o andamento |

### Ação

| Peça | Quando |
|---|---|
| `.btn.primary.big` | a ação da tela. **Uma por tela** |
| `.btn.ghost` | ação secundária (preenchida em `--s2`) |
| `.btn.quiet` | saída ou ação de apoio, sem fundo |
| `.btn.quiet.apaga` | descartar, apagar, cancelar: discreto em repouso, `--erro` sob o cursor |
| `.btn.danger` | só dentro da janela que confirma a perda |
| `.acts-fixas` · `.com-volta` | barra da ação principal; com seta de voltar à esquerda. Ela se solta e vai para o fim da página (`.solta`, posta por `medir()`) se a letra ampliada a faz passar de 45 % da tela, ou se sobrariam menos de 160 px para o conteúdo (deitado, com o teclado aberto) |
| `.actions` · `.actions-2` · `.row` · `.menores` | empilhados · dois iguais · fila que quebra · saídas. O botão discreto mora em `.menores`, que põe o texto dele na margem: dentro de `.actions` sobraria o recuo do botão, e a auditoria recusa |
| `.falta` no botão principal | formulário comprido: a barra diz o que ainda impede ("Falta: códigos, objetivo e mais 2"). O botão continua ativo; o toque recusa e diz o caminho |
| `<span>` em volta da frase, quando ela leva um nome | o botão é uma linha de peças: texto solto ao lado de um elemento vira coluna |

### Escolha e campo

O marcado é igual em todas: fundo `--selecao`, anel de 2 px, peso 600 e, quando cabe, o sinal.

| Peça | Quando |
|---|---|
| `opcoes(nome, valor, [[v, título, apoio, curta]], rótulo)` | escolha com consequência. Toda opção diz para que serve antes do toque: uma linha (`curta`) nas outras, o apoio inteiro na marcada |
| `seg(nome, valor, [[v, título]], rótulo, classe)` | 2 a 4 opções curtas, lado a lado. Com três, a classe `tres`: onde a letra a 200 % não as deixa numa linha, vão uma embaixo da outra, e nenhuma sobra sozinha |
| `.troca` + `.so-depois` | o que só vale depois da escolha ocupa o lugar desde o começo, invisível e fora do teclado, e quem estava ali sai: nada anda quando ele aparece. Em tela baixa (menos de 640 px de altura) o lugar não é guardado, e o clique traz a peça para a vista |
| `.dias` (`abreDias`) | dia da prova: 14 dias numa grade de semana, cada um com o descanso que as torras terão. A conta aparece antes do toque, que é o que se compara; o app não diz qual dia é bom. O dia que repete o descanso da última prova vem marcado. "Outra data" é o campo do próprio aparelho |
| `abrePreferencias` · `AJUSTES` | cor da tela, tamanho da letra e como o relógio chama: `seg` de três, que valem na hora, sem "Salvar", e mostram o resultado (o aviso toca). Ficam no aparelho (`triangulo_ocr_prefs_v1`), fora das sessões e do backup |
| `.sig` · `.chip` | marcar vários (no atributo da prova em pares, um por vez) · o que já foi anotado, com ✕. O chip de uma nota é também o caminho de volta: tocar no nome (`termo-ver`) abre a janela dela; o ✕ tira, com "Desfazer" |
| `campo(id, rótulo, controle, nota)` | todo campo, com o rótulo sempre à vista. Placeholder é exemplo, não rótulo, e cabe no campo a 200 %: o que não couber vai para o rótulo |
| `data-enter="<id do botão>"` + `enterkeyhint` | campo com botão ao lado (nome, sinal): Enter aciona o botão e o foco fica no campo. No campo que busca, Enter fecha o teclado e vai ao primeiro resultado, sem anotar. Na configuração, o campo de uma linha sem botão passa ao seguinte (`enterkeyhint="next"`), e o último fecha o teclado |
| dobra com resumo (`<small>` na linha) | o que veio repetido da última sessão chega recolhido, com o que vale à vista: "Quem prova", "Ana e Bruno · revezamento". O texto sai de `resumosSetup(d)`, que também o refaz enquanto se digita |
| `.listas` com `optCurta(valor)` | listas lado a lado, cada uma do tamanho da opção mais comprida; a que não couber desce. Na opção vai o nome curto, no `value` o termo inteiro, que é o que se grava |
| `pede(campo, frase)` | botão de adicionar com o campo vazio: a frase fica embaixo do campo, ligada a ele, até a pessoa digitar, e o foco vai para lá. Nunca num aviso que some. Nenhum toque fica sem resposta |
| `anota(s, campo)` · `saiDoPasso(s, vai)` | o sinal que ficou no campo entra na ficha pelo botão "Anotar" **ou ao sair do passo**, na xícara daquele campo, e o app diz o que entrou |
| `termoLargado()` | onde se busca e se escreve no mesmo campo, o que sobrou pode ser só uma busca: não entra sozinho. Um aviso diz "Não anotado em Esquerda: guaraná" e traz "Anotar". Nos dois casos, nada do que se escreveu se perde calado |
| `nomeDe(texto, lista)` | o mesmo nome com outra caixa, sem acento ou com espaço a mais é a mesma pessoa, com a grafia que a sessão já tem. Todo nome que entra passa por aqui: disso depende "quem montou não prova" |
| `umaLinha(id, bind, valor, letras)` | texto comprido que cresce em vez de cortar. Enter confirma |
| `.stepper` | número com − e + |
| `.prev-row` | um assunto por linha, com o nome à esquerda e duas ou três opções à direita: o que se espera de cada atributo e o fundo de cada par. Onde não cabe, o nome sobe |
| `hipSetup(d)` (dobra `setup-prev`) | "Sua hipótese": oito atributos com menos, igual e mais; embaixo, lido de volta, o que conta contra (`#hipLida`); depois, por quê. A linha da dobra diz o que se espera (`#prevResumo`). Continuando a de outra prova, diz de quando ela é e quantas provas tem, e oferece "Começar outra", com volta |
| `.grid2` · `.amostras` · `.livres` | par de campos lado a lado enquanto couber a menor coluna que serve a cada um (`--min`): 13rem para campo com botão, 16 para a amostra, 10 para texto livre. Senão, um embaixo do outro |
| `.posicoes.emparelha` | o mesmo campo de A e de B na mesma linha |
| `.err` com `.ir` + `aria-invalid` | recusa: uma frase, na barra, com o caminho na mesma frase ("Ir para o código"). A caixa inteira é o alvo. O campo para no alto da tela, com o que a recusa recomenda à vista |

### Informação

| Peça | Quando |
|---|---|
| `itemPlano(p)`, com `.espera` | prova marcada, na tela inicial: o dia grande, as duas torras e a régua da espera, da torra até a prova, com o ponto em hoje. É a mesma régua do relógio, em dias: passado cheio, agora um ponto, futuro fino. A de hoje, ou a que passou do dia, sobe para a ação principal |
| "À espera", na tela inicial | configuração guardada sem dia: o que falta ("falta a torra", "falta marcar o dia") e o que vai mudar na torra. Nunca o que se espera: esta tela, qualquer um vê. Não toma o lugar da ação principal |
| `hipConf(h, linhas)` (`.conf.arejada`) | o veredito: ícone, nome em negrito e até três parágrafos com ar entre eles: por quê, o que fazer agora e o cuidado. O ícone e o nome dizem o mesmo que a cor. O texto vem pronto de `AN.hipotese`: a tela não o recorta nem o remonta |
| `hipTabela(h)` (`table.t.hip`, `.hip-ap`) | o que se esperava em B contra o que apareceu, um atributo por linha, com ícone (veio, não apareceu, saiu o contrário, sem dado) e a mesma coisa em palavras para o leitor de tela |
| `hipProvas(h, aqui)` (`.hip-provas`) | as provas que somam, a mais nova primeiro. Cada uma abre o relatório dela; a que está aberta não é botão e leva o selo "esta prova". A que ficou fora da conta diz por quê |
| `hipPasso(h)` | o próximo passo, logo abaixo do veredito, só quando é torrar B de novo com a mesma mudança: um toque guarda a próxima prova. Se já existe uma à espera ou marcada, o botão a mostra e a abre, sem guardar outra |
| `planoLido(d)` (`#planoLido`) | "Confira o plano": o que se vai travar, lido em frases, com as palavras da pessoa entre aspas e o descanso no dia da prova. Acompanha o que se digita, sem mover o formulário. Só diz o que foi escolhido: o que falta fica no botão |
| `am('A')` · `amTxt('A', html)` | a amostra, com a letra, em qualquer lugar |
| `pes(nome)` | nome de pessoa à vista: quebra onde precisar em vez de passar da borda. Em `aria-label`, só `esc(nome)` |
| `escBarra(texto)` | texto que alguém escreveu e código comprido: pode quebrar depois de `/`, `.`, `_` e `@`. Texto livre nunca entra num `.cod` em linha |
| `.note` · `.warn` · `.danger` | recado que muda o que a pessoa faz. Botões numa `.row` própria |
| `det(chave, título, html)` em `.dobras` | detalhe do relatório ou da configuração; lembra se ficou aberto |
| `dica(título, html)` | explicação que poucos procuram, no lugar de um parágrafo sempre aberto |
| `.kv` · `.difs` · `.prox` | nome e valor · diferença alinhada à direita · rótulo em coluna |
| `.fila` | dados curtos separados por "·", sem ponto solto no começo da linha |
| `reguaPct(de, até, marcas, ponto)` | régua de 0 a 100 %: a faixa cheia, as marcas de referência e, quando há, o ponto da estimativa. Hoje são três: a chance de cada plano (`.chance`), o pd do relatório e a parte dos pares em que a torra esperada venceu (`.pd`). Na prova em pares, a chance é uma faixa, da diferença fina à clara, com as mesmas marca e escala do triângulo. O número vem sempre escrito ao lado, e o desenho é `aria-hidden`. Réguas que se comparam começam no mesmo ponto e têm o mesmo comprimento. Com mais de uma faixa cheia na mesma régua, `faixasPct(faixas, marcas, ponto)` |
| `linhasTempo(l, total, n)` (`dl.etapas`) | o tempo da bancada: uma linha por etapa, todas na mesma escala, cada faixa na hora em que aconteceu, com a marca dos 30 min atravessando todas e o número só na última. Uma cor: a etapa se conhece pelo nome e pelo lugar. À direita, minutos inteiros que somam o total (`AN.inteiros`); menos de 1 sai "< 1 min", com uma barra de 4 px. O relatório mostra uma prova; o Histórico, o costume e o total de cada uma |
| `#rGanho` | passada a meta, uma frase diz em que etapa há o que ganhar e o que fazer na próxima. Nunca manda provar mais depressa: se o tempo foi na prova, diz que ela não precisa encurtar. Dentro da meta, não aparece |
| `openPausa(s)` | "Houve uma pausa?": em que etapa e quantos minutos, com o tamanho da etapa escrito. Abre na que mais passou do habitual. Só quem estava na bancada sabe que parou: o app não adivinha, e diz na frase do total o que foi descontado e de onde |
| `#medidaEtapas` · `tempoHtml` | o costume de quem prova, pela mediana: na configuração, ao lado da estimativa; no Histórico, "Onde vai o tempo da bancada". Só com duas comparações ou mais que tenham as quatro etapas |
| `.mes` (`mesesHist`) | mês do Histórico. As 8 sessões mais recentes ficam à vista; as outras, por mês, numa linha com a conta. O que caberia em quatro linhas não se recolhe. Um mês fechado só é escrito ao abrir (`escreveDobra`, que faz o mesmo com "Suas hipóteses"); a busca abre os que têm o que se procura e depois os devolve como estavam |
| `avisoBackup(id, n, frase, botões)` | quantas sessões estão fora do backup, com o botão: o mesmo na tela inicial e no alto do Histórico |
| `table.t` · `.empilha` · `.tscroll` | tabela; no celular `.empilha` vira blocos com `data-label` |
| `.traj` | gás e ar: quando, quanto e em que fase, um ajuste por linha. Vem do `.alog` ou do registro do painel de torra, e a coluna de origem diz qual |
| `.curva` · `.cv` (`curvaRor`) | "RoR em volta do 1º crack": as duas torras alinhadas nele, de um minuto e meio antes até o DROP, com um ponto em cada ajuste de gás e a linha tracejada no ponto comum. Um eixo só, na unidade do arquivo. O desenho é `aria-hidden`: embaixo, uma frase por amostra, com o selo, diz os mesmos números. No papel e no alto contraste, A vai tracejada, para não depender da cor. Nem a queda nem o repique são chamados de defeito |
| `#rRegua` | recado acima das duas torras, só quando o 1º crack de uma foi marcado pelo Artisan e o da outra por quem ouviu: diz de que ponto a comparação conta. Na tabela, o número do arquivo fica embaixo do comparado ("no arquivo, …") |
| `abNaRegua(rótulo, linhas)` | A e B como pontos na mesma régua de 0 a 10, uma linha por eixo ou por dia, com as médias e o Δ escritos: o perfil da ficha e as notas dadas nos pares |
| `.varia` | "Quanto as notas variam", no Histórico: por atributo, quanto mudam as notas dadas a xícaras iguais, quanto mudam de um dia para outro e até que tamanho uma diferença cabe nisso; embaixo, quantas vezes a da esquerda foi a escolhida. Sem duas mesas com notas, diz o que falta, nunca um número |
| legenda de tabela | mora na mesma dobra que a tabela e abre com ela |
| `.tag` | selo de estado ("em andamento", "legado v1"). Não é botão |
| `.vazio` | sem dados: o que vai aparecer ali e o que fazer. A tela vazia só mostra o que já serve: sem sessão, o Histórico não oferece backup nem exportação |

### Próprias da prova

| Peça | O que é |
|---|---|
| `.disc` · `xicaraBtn(...)` · `mapaHtml(...)` | xícara vista de cima; escolhida ganha anel e sinal. Mede 176 px e só cresce com a letra o que a palavra de dentro pede (7rem): maior que isso, empurra "Sem preferência" para fora da tela |
| `clockHtml(t0, infusão, ctx)` | relógio com régua de 0 a 16 min e a janela de 8 a 14. As frases (`clockFases`: o nome da etapa e o que vem depois) ficam na mesma célula, e só a de agora aparece. Antes da água, mostra 0:00. Hora errada se corrige sem pressa, em "Acertar o relógio" |
| `.axis` · `.ap` · `.regua` | eixo da ficha, e a nota de cada xícara nos pares; uma linha por posição; bolinha vazada = ainda não avaliado. O nome do 0 vem em `data-zero` ("não agrada", na preferência); sem ele, é "não percebido" |
| `.receita` · `.passos` | a receita numa linha e o que fazer, em ordem. Na montagem, o primeiro passo é ligar a chaleira, que esquenta sozinha enquanto se mói (só no cupping por imersão e antes da água), e moer vem com a purga e a ordem: "uma torra por vez: um pouco no lixo, depois cada dose". Passo de bancada se lê procurando o jeito errado de cumpri-lo |
| `.verdict` · `.decide` | as três perguntas do relatório; `.decide` é a única superfície cheia |
| `#rXicaras` | a primeira coisa do relatório: uma linha por xícara, com até três descritores (`tresDe`, também no Histórico), quantos ficaram de fora e o retrogosto. Com o mesmo número de fichas, o que está em dúvida vem por último, e a linha diz que está |
| `#rDescr` · `#rRetroDet` | nos detalhes, a tabela de descritores (nome e família · A · B) e o retrogosto de cada pessoa. "não anotado" e "procurado e não achado" nunca se confundem. O que já se achou nesta torra em outra prova diz em quantas ("também em 2 outras sessões desta torra") |
| `#rCabe` | na primeira tela da A/B, só quando há medida: "Cabe na variação de quem prova: corpo +2 (até 2,8 pontos)". Informa; não muda a decisão nem o corte de 1 ponto |
| `#descrA` · `#descrB` | a descrição para o cliente: um campo por torra, com "Copiar", e numa dobra de onde vem cada palavra. É sugestão, e acompanha a ficha até alguém a editar; apagar tudo a traz de volta. Só entra o que a pessoa disse sozinha, sem dúvida e sem achar ruim: palavra vinda da lista ou do guia fica de fora, e a dobra diz por quê |
| `.pl` · `.pl-n` | A e B na mesma régua, com a diferença escrita. O 0, o 5 e o 10 vêm no alto, cada número em cima do seu traço, também no celular. O "não percebido" é um ponto no 0, e a linha diz em qual xícara ("1 não percebido em B"); só o não avaliado fica sem ponto. No celular a régua vem embaixo do texto, com `--e1` de folga, para o ponto de cima não o cobrir. Notas quase iguais: um ponto acima do outro, para o desenho não esconder A nem contradizer o número |

### Prova guiada

Desde a v2.37, é o relógio que conduz: a pessoa olha a tela e sabe o que fazer, por quê, em qual xícara, quanto falta e o que vem depois. Do pó à primeira impressão é uma tela só (`vBancada`). O relógio diz a etapa (`C.etapaDe`), e a etapa decide a instrução, o campo à vista e se o botão abre. Muda no lugar (`pintaBancada`), sem redesenhar.

| Peça | O que é |
|---|---|
| `C.ETAPAS` | Fragrância · Infusão · Quebra · Aroma · Primeira prova · Reavaliação · Conclusão. Crosta e espera só existem na imersão (`C.imersao`); coado e espresso têm quatro etapas e nenhuma hora marcada |
| `.linha-e` | a linha de etapas, dentro do relógio: o que passou é traço cheio, a de agora tem a cor da ação, o que falta é traço vazado. Os nomes aparecem onde cabem (seção 3); onde não cabem, só o da etapa de agora, ao lado da hora. No computador, uma lista em pé |
| `.xprova` | o bloco de cada xícara: o mesmo tamanho, a mesma ordem e a mesma cor nas duas, e o nome é o lado. Mostra só o campo do momento; os de antes ficam atrás de "Completar os cheiros" |
| `.prazo` | "Prova em 2:28", com o cadeado; "Pode provar", na cor da ação. Fechada a prova, a contagem nunca mostra 0:00 |
| `#btnLivreOk` | fechado, diz por quê: "Primeira prova aos 8:00". "Provar antes dos 8:00", logo acima, pergunta uma vez, diz o risco e deixa registro |
| `vEspera` | a mesma espera no triângulo e nos pares: a pergunta só aparece aos 8:00. Se quem montou esqueceu o relógio, quem prova diz antes se a água já foi servida, e há quanto tempo; essa tela nunca leva ao mapa |
| `openAcerto` | "Acertar o relógio", de 30 em 30 s, para quem esqueceu de tocar ou tocou cedo. A água nunca cai depois do primeiro gole, e quem provou sem o relógio não o liga depois: a hora seria inventada |
| `COMO_FAZER` · `openComo` | "Como fazer?", em toda tela da prova: como, por que importa e o que observar. Antes da impressão livre, nenhum nome de sabor |
| `.levanta` · `.xlado` | a revelação: as duas xícaras de lado, a da esquerda erguida, e embaixo de cada uma o que se leu no fundo. As opções trazem o que a pessoa escreveu, uma embaixo da outra: lado a lado, o botão pareceria a xícara daquele lado |
| `.escrito` · `corpoMarca` | o que vai no fundo de cada xícara, na montagem: as duas com o mesmo corpo de letra, o da marca mais comprida |
| `#rIdent` | no relatório, qual torra estava em cada lado, como se soube e a correção |

- **Etapa que muda sozinha não interrompe:** o campo em que se escreve fica onde está, com o que se escreveu. O aviso é o bipe ou a vibração de cada um, um realce no relógio (`.chega`, `--d4`) e a frase para o leitor de tela.
- **Nenhum texto dá por medida uma temperatura estimada.** Quem prova confere: "se já não queima a boca".
- **4 e 8 minutos são marcas de bancada,** não da norma: a SCA 102-2024 fala em 3 a 5 minutos e em provar por volta de 70 °C. O teto de 14 minutos é regra do app.

### Prova em pares

Para confirmar um atributo já escolhido, ou a própria preferência: em cada par, uma xícara de cada torra e uma pergunta só. A unidade é a **mesa**: três pares servidos juntos, para uma pessoa, com um relógio só. É uma por pessoa a cada dia, e entre elas a série espera na tela inicial. Uma tela por fase, em `vDir(s)`: `mesa` · `mapa` · `entrega` (só com mais gente) · `prova` · `fundos` (só sozinho) · `registrada` · `fim`.

| Peça | O que é |
|---|---|
| `alvoCampos(d)` | qual atributo importa e se B deve ter mais ou menos dele. O que o objetivo já diz chega marcado, com "Lido do objetivo. Mude se não for isso.". Na prova em pares mora junto do plano, porque é a pergunta do teste; com a ficha é opcional, numa dobra depois do objetivo. O botão é `data-atributo`: `data-alvo` é dos botões do `.alog` |
| "Um atributo" ou "A preferência" | só nos pares (`data-pergunta`; para que uso, `data-uso`). Uma frase embaixo diz o que a resposta vai querer dizer (`TIPO_DIZ`): intensidade é onde há mais; limpeza e complexidade são julgamento; preferência é a escolha de quem prova, neste preparo, sem o porquê. Para espresso, avisa que com xícaras de cupping é um palpite |
| `planosPares(d)` | um plano por linha: xícaras, café, dias, a faixa de chance de concluir, a regra e o tempo por dia. Nenhum vem marcado nem recomendado |
| `mapaPares(s, m, solo)` | um par por linha, na ordem da mesa. Com mais gente, as colunas são os lados de quem prova; sozinho, cada xícara traz o número a marcar no fundo |
| a pergunta | é o título da tela: "Par 1 de 3: qual é a mais doce?". **Sempre por "mais"**, também quando se quer menos, para não dizer o que se espera de B |
| `#parNotas` | depois de escolhida a xícara, uma régua de 0 a 10 para cada uma. Opcional: não trava "Confirmar", e a anterior nunca reaparece. Nunca antes da escolha, para a nota não virar a resposta. Com o celular deitado a página anda sozinha até elas: xícara escolhida, réguas e "Confirmar" ficam juntas na tela, e o segundo toque no mesmo lugar não vira nota |
| os fundos | sozinho, só depois dos três pares: "Levante as três escolhidas", uma linha por par, com o lado que se escolheu e os dois números. Até ali, a resposta gravada diz o lado e não a torra |
| a pausa | "Respostas guardadas". Se a próxima mesa é de quem já provou hoje, a ação é "Parar por hoje", e "Fazer outra mesa agora" fica discreta. Nada bloqueia |
| `paresBody(s, dr)` | no relatório: a conta, a régua com o ponto e a faixa de 95 %, o que limita a leitura, as notas por dia (`#rNotas`), quanto elas variam em xícaras iguais (`#rVaria`) e, numa dobra, cada mesa, com quanto durou |

- **Nenhuma tela de quem prova traz código, objetivo ou o que se espera de B,** e o placar não aparece em lugar nenhum antes de revelar, nem no início nem no Histórico. O roteiro `pares` lê a página inteira, e não só o que se vê.
- **Com mais de um dia, cada dia aparece** ao lado do total, na primeira tela do relatório e nas exportações.
- **O resultado fala do que se perguntou.** Com um atributo, a tela diz que o resto da xícara não entrou na prova, e que ela não responde qual agrada mais. Com a preferência, que ela não diz por quê.
- **Na preferência ninguém é o esperado:** a conta olha os dois lados, e as frases contam a torra que ganhou, seja qual for.

### Guia sensorial

Para quem percebe algo e não sabe o nome. Uma janela só (`openGuia(p, o)`), que troca de miolo: cada tela faz uma pergunta, escolher já anota, e a última (`nota`) diz o que se quiser daquela nota. Abre por "Não sei o nome", em cada xícara, ou pelo que a pessoa escreveu na impressão livre e ainda não é nome: "algo doce · descobrir" (`SEM_NOME`). Essas palavras vão junto (`de`).

| Tela (`TELAS_GUIA`) | O que pergunta · como se sai |
|---|---|
| `onde` | em que momento aparece, do pó seco ao retrogosto · "Não sei dizer" |
| `familias` | com o que se parece: a roda ou a lista. Quem percebeu cheirando não vê gosto nem toque · "Não tenho certeza", "Com minhas palavras" |
| `duvida` | tampar o nariz separa gosto de aroma; depois, "lembra o quê?" leva às famílias mais prováveis |
| `grupos` · `notas` | do geral ao específico · **"Me ajude a identificar"**, "Anotar só Frutado", "Nenhuma dessas", "Comparar duas" |
| `investiga` | uma característica por vez, da comida e não do café: "Essa fruta parece em que ponto?", fresca, madura, cozida ou seca. A próxima pergunta é a que mais separa o que ainda cabe · "Não sei", que não tira ninguém, e "Ver as 5 possíveis" |
| `podeser` | os nomes que combinam com tudo o que se disse e, numa dobra, os que quase combinam, com o que não bate em cada um · "Comparar as duas", "Nenhuma dessas", "Responder de novo", "Com minhas palavras" |
| `duas` · `comparar` | as duas lado a lado, só com o que uma tem e a outra não, e a referência de cada uma · "Algo entre as duas" |
| `palavras` | o que a pessoa escrever, como escreveu |
| `nota` | quanto aparece, certeza do nome, se agrada nesta xícara, onde aparece, o que é e com o que se confunde. Nada é obrigatório. A que ainda não tem nome traz "Descobrir o nome": volta ao guia no ponto em que parou, e continua a mesma nota |
| `carta` | só na biblioteca: a ficha do termo, no fim de "Descobrir por características" |

- **Parar é resposta, em qualquer nível.** `paraAqui(g)` põe o botão no rodapé. Só não o oferece onde a família não diz nada sem o nome (gosto e toque) ou já tem um termo com o nome dela.
- **O que ele conclui é pista, e a tela diz:** "Pode ser uma destas", "Confira no próximo gole". Para em dois nomes ou quando a próxima pergunta já não separa. O que não bate fica escrito, em vez de sumir.
- **O que se disse no caminho fica gravado** (`tracos`): quem para na família leva "fresca, vermelha" junto, na ficha, no relatório e nas exportações.
- **Nunca sabe da torra.** O que vem primeiro na lista muda de uma ficha para outra (`gira`), para não puxar sempre para os mesmos nomes, e é igual nas duas xícaras da ficha. Na roda, as fatias têm o mesmo tamanho e a mesma cor.
- **O alto fica parado e diz onde se está:** xícara, momento, família e as palavras de antes. "Voltar" devolve a tela com o foco no que se tocou (`hist`, `scroll-padding-block` da lista).
- **De quem é a palavra fica gravado** (`origem`): `livre` e `escrita` são da pessoa; `lista`, `guia` e `conferida`, com ajuda. O relatório diz.

| Peça | O que é |
|---|---|
| `rodaHtml(famílias, g, meio)` | 12 fatias e, no centro, a saída de quem não sabe por onde começar. Cada fatia é um botão com nome e exemplos; setas não: Tab, Enter e Espaço. Gosto e toque ficam fora dela, em dois botões. É desenho próprio: nada da roda da SCA/WCR |
| `vistaFams()` | roda na letra normal; com letra ampliada (a partir de 125 %) ou menos de 560 px de altura, lista. "Ver em lista" e "Ver em roda" trocam, e a escolha fica |
| `linhas(l, classe)` | uma opção por linha: nome, o que o explica e o que o toque faz (abrir, anotar, já anotado) |
| `cartaoTermo(t)` | definição, o que observar, referência ("só cheirar" ou "pode provar"), com o que se confunde, em forma de dúvida ("Ou corpo?"), e de onde vem o nome. O mesmo no guia, na nota e na biblioteca, que acrescenta "Para treinar", um exercício de casa às cegas |
| `confusoesHtml(passo)` | dentro de "Como fazer?", nas notas: o que mais se confunde **naquele passo**, com o teste para fazer na hora. Dentro do guia chama-se "Gosto ou aroma?", para não disputar com "Me ajude a identificar" |
| `#btnDescobrir` | na biblioteca, as mesmas perguntas do guia numa família aberta, sem anotar nada |

### Anotar um termo

Para quem sabe o nome. Uma janela só (`openLexModal(p, nome)`), aberta por "Anotar termo", que já abre na xícara certa: buscar, procurar por família ou entrar com a própria palavra.

| Peça | O que é |
|---|---|
| `.lex-topo` + `.rolo` | o alto fica parado e só `.rolo` rola: o campo não anda enquanto se escreve, com ou sem teclado. A caixa tem altura fixa (`.box:has(> .rolo)`), e o mesmo vale para o guia, o retrogosto e "Rever as notas". Em tela com menos de 35rem de altura, a caixa inteira rola. Se com o teclado sobrariam menos de 160 px (celular deitado), "Fechar" vai para o fim da lista, e o campo e o primeiro achado aparecem juntos (`primeiroAchado`) |
| `.lex-item` (`linhaTermo`) | o que decide a escolha: nome, original e definição. O botão anota e, de novo, tira. Referência, confusões e fonte ficam na nota e na biblioteca |
| `.lex-det` | fase e intensidade, na linha do termo já anotado: são dele, não do próximo |
| `.lex-ir` · `.lex-cab` | as famílias, com o campo vazio · a família aberta, com a volta |
| a linha "Fora da biblioteca: entra como termo seu." | aparece sempre que o que se escreveu não é o nome de um termo: nenhuma busca termina sem saída |

- **A ordem depende só do que se digitou**, nunca da torra nem da origem: nome igual, sinônimo ou original igual, começo de palavra do nome, começo de palavra do sinônimo, família (`searchLex`). Letras no meio de uma palavra não contam.
- **"Parecidos na biblioteca" só mostra** (`parecidos`): quem anota é a pessoa. Nada troca o que ela escreveu.
- **O mesmo termo é um só** (`LX.chave`): caixa, acento e hífen não contam. No relatório, "mel" e "Mel" somam; o que está gravado não muda.

### Retrogosto e ao esfriar

Duas janelas opcionais, com `.lex-topo` parado e "Pronto" no pé.

| Peça | O que é |
|---|---|
| `openRetro()` · `gole(h)` | "Cronometrar o retrogosto", no passo 2: quanto dura, o que fica, como termina e se agrada, no começo e no fim, em duas respostas. O cronômetro é de quem prova: um toque ao engolir, outro quando o sabor some. Enquanto ele corre, tocar numa sensação marca o segundo em que ela apareceu, e de novo a tira. Vale a hora do toque, e com três goles, a mediana. Fica fora da trava do toque repetido, que num aparelho lento engoliria o "sumiu"; o toque dobrado se conhece pela hora (menos de 0,7 s) |
| `openRever()` | "Rever as notas nas duas xícaras", no passo 3: como cada nota está mais fria e, na xícara em que ela não foi anotada, "achei" ou "não achei". Quem não responde deixa "não anotado", que não é o mesmo que ausente |

- **Segundo inteiro na tela, décimo no dado.** Entre as duas xícaras, até `R.RUIDO_SEG` (6 s) o relatório não fala em diferença. O número é suposição do app, não medida, e o relatório diz isso.
- **Duração, limpeza e agrado são respostas separadas.** Durar mais não é ser melhor.
- **O começo e o fim também.** É o que deixa ver o café que começa bem e termina mal: "começa agradando e termina incomodando". Os três goles e os segundos são da mesma xícara: viram uma mediana, nunca três provas.

### Treino

Fora da prova (`ST.treino`): nada do que se faz aqui chega ao relatório de uma sessão, e nada de uma prova chega aqui antes de revelada.

| Peça | O que é |
|---|---|
| `vTreino` | uma coisa para fazer, e o resto para consultar: "Para agora" (`#btnTreinar`, com o motivo dentro do botão), "Só palavras", a lista dos exercícios às cegas com o que se sabe de cada um e, em dobras, as famílias já anotadas e as referências oficiais. Sem nada vencido, diz quando é a próxima volta |
| `vExercicio` | às cegas: `monta` (o que servir, o que iguala os copos e o que fazer, em ordem) · `confere` · `fim`. De palavras: `palavra`, uma pergunta por tela, conferida na hora · `palavras`, a conta. Quem recarrega no meio volta ao mesmo exercício |
| `.lugares` (`lugaresTreino`) | "O que estava onde?": um copo por linha, da esquerda para a direita, já marcado como se tudo tivesse dado certo. Tocar num nome troca dois copos entre si: a mesa continua com um de cada, e quem acertou só confirma. O botão diz quantos estão no lugar |

- **Todo acerto vem com o que a sorte daria:** "4 de 6 certas. Por sorte, seriam 3."
- **O erro diz o que fazer com ele:** o que se trocou pelo quê, como comparar de novo sabendo qual é qual e quando volta.
- **Sem pontos, medalhas nem dias seguidos.** O que cresce é o intervalo depois do qual ainda se acerta.
- **Diz o que não treina:** as palavras treinam o nome, e não o paladar; as famílias anotadas mostram onde se tem olhado, e não o quanto se acerta.

### Ajuda

O botão da barra explica **a tela em que a pessoa está**, no modo em uso, em 2 a 4 frases que cabem sem rolar.

| Peça | O que é |
|---|---|
| `AJUDA` | uma entrada por tela, fase da prova e tipo de passo da ficha. Onde o modo muda o que se faz, a frase vem em par: `[sozinho, com mais gente]` |
| `telaAjuda(s)` | a chave da tela aberta |
| `PALAVRAS` · `PORQUE` | embaixo, em duas dobras fechadas: as palavras do app, uma ou duas linhas cada, e por que o método é assim. São as mesmas em toda tela |

- **Tela, fase ou passo novo pede uma entrada em `AJUDA`:** `desenho.js` recusa a tela sem ajuda e a ajuda que sobrou.
- **Nunca código, nome nem acerto:** ela abre também nas telas de prova.
- **Diz o que a tela pede, não o que o app é.** Frase conferida contra o que a tela faz naquele modo: "marque a diferente" é errado para quem prova sozinho, que também vira a xícara.

### Sobreposição

- `openModal(html, foco)`: pergunta ou leitura curta. A última fileira de botões fica fixa. O foco começa na opção **segura** quando a outra apaga. Abre sempre no topo: o botão do rodapé recebe o foco sem rolar o conteúdo. Abrir uma janela tira o aviso da tela, e nenhum aviso entra por cima dela sozinho. No Android, "voltar" fecha a janela aberta (`vigiaVoltar`, onde o navegador tem `CloseWatcher`); sem janela, continua sendo do aparelho: criar um histórico de telas poria o mapa das xícaras a um gesto de quem prova.
- `toast(texto, ms)` 2,2 s · `toastDesfazer(texto, fn, volta, outra, ms)` 6 s, no lugar de pedir confirmação, e 10 s para a sessão apagada, que antes ainda pergunta; `outra` troca a palavra do botão ("Anotar"). O aviso fica no pé da janela e só sobe se ali estiver a barra de ações, o campo em que se escreve (`piso()`) ou, onde a página não encolhe, o teclado (`--teclado`); com o celular deitado, no pé da coluna da direita, fora do recorte da câmera. Não some debaixo do cursor nem com o foco nele. Ctrl+Z (ou Cmd+Z) fora de um campo de texto faz o mesmo que o botão, e o foco vai para `volta`. **"Desfazer" vale só na tela em que apareceu**: ao trocar de tela, o aviso sai junto. O que precisa de volta por mais tempo ganha um botão que fica ("Zerar o relógio", "Voltar à montagem").
- `#solta`: um arquivo arrastado sobre a página é do app, nunca do navegador, que o abriria no lugar dela. Onde ele serve (configuração, relatório, Histórico), a tela diz o que vai acontecer ao soltar; onde não serve, diz por quê. Nada entra sem a prévia de sempre.
- `entrega(nome, texto, tipo, de quê, feito)`: **todo arquivo sai do app por aqui.** Baixa; com o app instalado no iPhone ou no iPad, abre a folha de compartilhar (`FOLHA`), porque ali baixar abre uma tela que não deixa voltar. `feito` só roda com o arquivo entregue: fechar a folha não é ter feito backup.
- `avisoGravar(id, texto, botões)`: o aparelho parou de gravar. Fica na barra do topo, à vista em qualquer ponto da página, sem empurrar o que a pessoa está lendo (`semPular`).

---

## 5. Estados

| Estado | Regra |
|---|---|
| Repouso | o que se toca tem fundo (`--s2`) ou cor de ação; o que não se toca, não |
| Cursor | um passo de superfície acima; só com `hover:hover` |
| Toque | muda na hora (120 ms) |
| Toque repetido | depois de trocar de tela, abrir ou fechar janela, toques não valem por 500 ms, e no mesmo lugar por 700, renovados enquanto a pessoa insiste (`settle()`). Como a ação fica sempre no mesmo lugar, o segundo toque acertaria o botão da tela seguinte. Quem fica na mesma tela trava apenas o ponto tocado (`settle(false, true)`): vale para todo botão, menos o − e o +, que são para toques seguidos, e o cronômetro do retrogosto, em que o segundo toque é a medida. Rolar solta essa trava. Vale também para as réguas, que respondem ao dedo e não ao clique. O toque no texto de uma caixa de marcar chega duas vezes, a do dedo e a que o navegador repassa à caixa (`eco`): a segunda não é toque repetido |
| Rolar e ampliar | só o toque e o arrasto para o lado dão nota. Passar o dedo por cima de uma régua para rolar a página, ou usar dois dedos para ampliar ou rolar, devolve a régua ao que era (`eraGesto`). Um polegar em cada régua, para o lado, vale |
| Sair sem perguntar | só de ficha em branco (`emBranco`). Com algo escrito ou marcado, voltar, sair do app ou recarregar nunca apaga: a ficha volta pela entrega |
| Prova marcada | guarda a configuração inteira, menos o lembrete de bancada, que se confere no dia. O que se muda nela fica guardado; ao travar, sai da lista. O app não avisa no dia, e diz isso |
| À espera da torra | falta A ou B: no lugar do plano lido, "Ainda vai torrar?" com "Guardar até a torra"; já guardada, "Falta a torra". Escrito o código que faltava, o plano aparece, e a escolha do dia também |
| Tela acesa | com o relógio à vista o aparelho não apaga a tela, até 30 min depois da água; o som volta no primeiro toque depois de recarregar. Sozinho, também desde a montagem e até a água, por 15 min: é com a mão no moedor ou na chaleira que não se acorda a tela. Com alguém preparando, a montagem pode apagar: ali está o mapa |
| Foco | anel de 2 px em `--acao-cursor`, com 2 px de folga; no campo, o próprio contorno. Nunca atrás da barra (`--pe`) nem cortado pelo vizinho: onde os botões quase se tocam, o que tem o foco vem para a frente. O anel é de quem usa teclado: depois de um toque ele some até a próxima tecla (`.dedo`, `--anel`), porque o Safari o poria em volta do que o dedo tocou. Estilo de foco novo usa `var(--anel)`; só o campo de texto mostra o seu sempre |
| Marcado | fundo, anel, peso e sinal |
| Desativado | `--s1` com `--ink-3`; o texto do botão diz o que falta ("Toque no fundo da esquerda") |
| Erro | ícone, frase com a saída e foco no que falta |
| Vazio | `.vazio` com a próxima ação |
| Espera | não existe: nada vem da rede. O que pode falhar neste aparelho (ler .alog, restaurar, gravar) diz o motivo e o que ficou como estava |
| Só leitura | recado no topo e botões que gravam desativados. O que não pode gravar não diz que fez: apagar recusa, com o motivo. Com dados que esta versão não lê, o Histórico não oferece backup, que sairia vazio: aponta para o botão do recado |
| Apagar uma sessão | pergunta, e diz se ela está em algum backup. Depois, 10 s de "Desfazer" (ou Ctrl+Z), que a devolve inteira, ao mesmo lugar da lista e à tela de onde saiu. Se o aparelho não gravar, ela continua na lista e o app diz que não apagou |
| Primeiro uso | sem sessão de verdade, o início oferece o relatório de demonstração e a configuração explica controle e variante. A demonstração não conta como sessão. Com a primeira de verdade, os dois saem |
| Sem backup | só interrompe onde há o que perder. No iPhone e no iPad, pelo navegador, a tela inicial diz quantas sessões terminadas ainda não foram para um backup, por quê e o que fazer (`avisoDados`); nunca no meio de uma prova. O Histórico mostra sempre a data do último e o que mudou desde então, numa linha junto dos botões; se algo mudou e já faz 14 dias, se nunca houve um, ou se é um iPhone, vira aviso no alto da página, com o botão |
| Instalar no iPhone | três passos, com o backup no primeiro quando há sessões: o app instalado guarda os dados à parte e abre vazio |

---

## 6. Texto na tela

- Frase curta, no imperativo, com a palavra que a pessoa usa na mesa.
- "Aparelho", nunca "tablet" ou "celular", quando pode ser qualquer um: quem lê está com ele na mão. O verificador recusa "tablet" num texto de tela.
- A mesma palavra duas vezes seguidas ("Lote lote") é texto montado sem ler: a auditoria recusa. O que a pessoa digita pode já trazer a palavra do rótulo: `loteTxt` confere.
- Uma coisa, um nome. O catálogo de termos é a "biblioteca", nunca "léxico"; o que se percebe é "nota" na ficha e no guia, e "descritor" no relatório; o que ficou sem número é "nota em branco"; a ficha é "Sua ficha" para quem prova sozinho e "Ficha de Ana" para os outros (`fichaDe`).
- O 0 da régua é "não percebido" e conta como nota, na média e no Δ (desde a v2.30): 6 em A e 0 em B é "menos doçura (−6)". Só o não avaliado fica fora. Sem número não se fala em tamanho: o eixo sem nota numa das xícaras não é "parecido", e a previsão dele é "sem as duas notas", nunca "sem dado".
- **O nome depende do momento** (desde a v2.37). Durante a prova, neutro: Esquerda e Direita, ou 1, 2 e 3. Na conferência, exatamente o que a pessoa escreveu no fundo, com letras, zeros e sinais. Depois de revelar, toda frase diz o código da torra (`codTorra`). As letras A e B ficam em tabela, régua e selo, com a legenda ao lado (`legAB`), e em "OCR 370 (B)". Decisão de torra se lê "de X para Y", do controle para a variante (`dePara`). Onde se somam provas de torras diferentes, "na variante" e "no controle". No triângulo de quem prova sozinho o fundo leva 1, 2 e 3, porque duas xícaras têm a mesma torra e o código diria quais.
- O veredito da hipótese tem cinco nomes, e só eles: sustentada, parcialmente sustentada, contradita, inconclusiva, necessita de repetição. Todo veredito vem com o porquê e o próximo passo. Nunca "comprovada", "confirmada" ou "causou": o texto diz o que a sorte faria e para quem vale ("Vale para quem provou, não para um painel").
- Aspas curvas, aos pares. Quem escreve no teclado usa as retas, e assim ficam o dado gravado e as exportações: `junta` as troca só na tela (`aspas`). A auditoria recusa aspa reta ou sem par.
- O título não se repete embaixo. Cada dado aparece uma vez por tela.
- `naTela(txt)` adapta à tela o texto gravado (singular e plural, datas, "p < 0,001"). **As exportações não passam por ela**: o texto delas não muda por motivo visual.
- `cola(txt)` não deixa separar "OCR 349", "doçura (−1,5)", "39 s", "23 dez", "5 de 6" e "p = 0,02" entre linhas. Só cola o que é curto: "complexidade (−1,2)" inteiro não cabe numa linha com a letra a 200 %, e o que não cabe se parte em qualquer ponto. `render` e `openModal` a passam pela tela inteira (`junta`), então não é preciso lembrar dela. Ficam de fora os campos e as opções, porque o texto deles é dado, e o código sozinho num elemento.
- Datas: 22 dez 2026, 14:05 · hoje, 14:05. Dia que ainda vem: "terça, 29 dez", com o dia da semana inteiro, porque "ter" também é verbo; o ano só a mais de seis meses. Nas exportações, 22/12/2026. A busca do Histórico acha a data como a linha a escreve, e as palavras em qualquer ordem.
- Na prova e na ficha nunca aparece OCR, cor de amostra ou acerto.
- Promessa só com prova: "Funciona sem internet" aparece no rodapé da tela inicial quando a cópia já está neste aparelho (`html.tem-copia` mostra `.com-copia`).

---

## 7. Acessibilidade

WCAG 2.2 AA como piso:

- Texto ≥ 4,5:1 e contorno de campo ≥ 3:1. O verificador recusa menos. Parte de gráfico que se precisa ver (faixa, ponto e marca de uma régua) também ≥ 3:1 sobre o que está atrás, inclusive nas cores do sistema: `planos`, `distinguidores` e `forcadas` medem nas cores da página.
- Alvo de 52 px; 44 só dentro de chip e aviso.
- Espaçamento de texto aumentado (1.4.12) sem cortar nem sobrepor nada: altura de botão e de caixa é sempre mínima, nunca fixa.
- Campos repetidos (torra A e B, esquerda e direita, observações) ficam num `role="group"` com nome: dois controles com o mesmo nome no mesmo grupo o verificador recusa.
- Depois de redesenhar, o foco volta ao mesmo controle (`mesmo(el)`, com `tocado` no lugar de quem não recebeu o foco); se ele saiu, vai para o vizinho, nunca para o título. Vale para o ✕ da régua (vai para a régua) e para o botão que some depois de usado.
- O Tab anda na ordem em que se lê a tela: as saídas vêm antes da barra de ações no HTML, e no computador `reading-flow` acompanha a ordem visual. `ordem390` e `ordem1440` percorrem todas as telas.
- Letra do aparelho até 200 % sem perder conteúdo nem função (critério 1.4.4; até a v2.25 a regra daqui dizia 150 %, menos do que a norma pede): nenhuma palavra ou número partido, opção cortada, texto fora da própria caixa ou página mais larga que a tela. Só a tabela de dados rola, dentro da caixa dela.
- No triângulo, as xícaras são grupo de rádio (setas movem e marcam); na escolha e no "qual fundo", são botões `aria-pressed` num grupo com o nome da pergunta.
- O nome acessível contém o texto visível. `campo('', …)` sem id vira `<p class="rot">`, nunca `<label>` solto.
- Alto contraste do sistema (`forced-colors`): os tokens viram as cores do sistema; peça desenhada ou preenchida nova (régua, ponto, selo) entra na lista de `forced-color-adjust:none`. Texto e marcado precisam continuar visíveis: `forcadas` mede.
- Papel: `beforeprint` abre as dobras e esconde `.so-cheio` sem dado; grades viram blocos para partir entre páginas; o que é fundo e precisa sair impresso entra na lista de `print-color-adjust:exact`.
- Sem setas nem sinais como notação ("↑2 ↓1"): tabela ou palavras.
- Janela prende o foco, Esc fecha, e o foco volta a quem abriu, sem mover a página. Quem abriu é quem foi tocado (`tocado`), não quem tinha o foco: o Safari não põe o foco no botão tocado, e `document.activeElement` ali é o título da tela.
- Mudança que se vê é dita por `announce()`. Enfeite tem `aria-hidden`; número que depende do desenho tem texto equivalente (`.sr-only`).
- `prefers-reduced-motion` e `forced-colors` tratados.

---

## 8. Ícones e marca

- **Lucide** (licença ISC), grade de 24, traço de 1,75, em `ICO`; usar `ico('nome')`. São 27. Os que o CSS usa como máscara (`--i-ok`, `--i-info`…) saem do mesmo desenho.
- Ícone acompanha palavra. Sozinho só em ✕, seta de voltar, − e +, com `aria-label`.
- Escudo e assinatura (`escudo()`, `assinatura()`) no rodapé da tela inicial e do relatório e no topo do relatório impresso. Não são botão nem enfeite de tela de prova.

---

## 9. Papel

`@media print` troca os tokens por tinta sobre branco e esconde barra, botões e janelas. As dobras do relatório abrem antes de imprimir, e no Histórico os meses fechados também. O que falta escrever se escreve ali mesmo: o navegador monta a folha assim que o `beforeprint` volta. Componente novo não precisa de regra de impressão se usar tokens. Duas exceções aprendidas: tabela com linha de títulos precisa de `<thead>`, que é o que se repete na folha seguinte; e margem negativa que ajusta a tela vai em `@media screen`, porque no papel os vizinhos são outros. `papel` confere os dois.

---

## 10. Como mudar

**Tela nova da prova:** `render(tela({...}), etapa)`. Título, uma ação principal em `acoes`, saídas em `depois`. Se tiver relógio, em `lado`. E a ajuda dela em `AJUDA`.

**Componente novo:** só se nenhum dos da seção 4 servir. Nome curto em português, tokens para tudo, os estados da seção 5, e uma linha na tabela daqui.

**Valor fora da escala:** entra em `EXCECOES` de `testes/desenho.js`, com o motivo. Hoje são 19, quase todas para centrar um traço ímpar ou da assinatura da marca.

**Cor nova:** token no `:root` e no tema claro, par em `PARES` do verificador e valor em `@media print`. Token que falta no claro o verificador recusa.

**Caractere novo** (outro sinal, outra língua): `python marca/gerar_fonte.py --conferir` diz se falta na fonte; sem o argumento, refaz o bloco `@font-face` a partir de `marca/fontes/`.

**Texto do relatório:** mudar a redação de `decide` ou `confianca` muda as exportações. Se é só para a tela, usar as partes (`forte`, `resto`, `complemento`) ou `naTela`.

## 11. Como conferir

`LOGS` = pasta dos `.alog` reais.

| Comando | O que pega |
|---|---|
| `node testes/desenho.js` | valor solto, token sem uso, contraste, símbolo no lugar de ícone, classe sem uso, anel de foco fora da regra, limite de encaixe que este documento não descreve, "tablet" num texto de tela, tela sem a própria ajuda, botão cujo toque o app entrega a outro (dois `data-*` que o clique lê), expressão regular que deixa o app em branco no Safari antigo, script que nem se lê (nome repetido, por exemplo), que também abre em branco |
| `python testes/tudo.py LOGS versoes/index_vX.html` | a bateria inteira, 88 roteiros em três filas (7 a 26 min, conforme o que mais o computador faz): tudo o que está na tabela de baixo, mais os dados e as exportações iguais aos da versão base. Mostra só as falhas |
| `python testes/rodar.py LOGS [--base versoes/index_vX.html] roteiro …` | só os roteiros pedidos, enquanto se mexe numa tela |
| `node testes/tracos.js index.html` · `variacao.js` · `descricao.js` · `treino.js` | o guia por características (toda pergunta separa, todo termo se alcança, nada some calado); as notas dos pares e quanto variam, contra uma conta refeita à parte; o que pode ir para a descrição do cliente; quando cada exercício volta, o que se pergunta e o que a sorte daria. Menos de 1 s cada um. Os de estatística são `pares.js` e `conclusao.js` |
| `node testes/identidade.js index.html` · `guiada.js` | qual torra estava em cada lado, do que se leu no fundo ao relatório, com marcas parecidas, vazias, trocadas e sessões antigas; a etapa de cada minuto, também com o relógio do aparelho adiantado e corrigido, os momentos da prova e que nada disso decide. Menos de 1 s cada um |
| `node testes/bancada.js index.html LOGS` | cada etapa do tempo contra uma conta refeita à parte, em 4.000 mesas ao acaso: cada instante em uma etapa só, e as etapas somam o total; pausa, duas fichas, duas montagens, sem relógio, sessões antigas; e que nada disso decide. Uns 3 s |
| `node testes/hipotese.js index.html LOGS` | o veredito de cada hipótese, caso a caso; quantas vezes a sorte sozinha chegaria a "sustentada" (simulado com a função do próprio app); decisão e confiança iguais com e sem hipótese. Uns 10 s |
| `node testes/regua.js index.html LOGS versoes/index_v2-33_e103207f.html` | os arquivos de torra contra uma conta refeita à parte: 1º crack na mesma régua, RoR, queda e repique, calor, o registro do painel juntado à torra certa, e a sessão antiga lida como antes. Uns 5 s |
| `python testes/fotos.py LOGS index.html SAIDA 390x844 768x1024 1440x900` | fotografa as 68 telas do roteiro e mede (`medidas.json`). Com `--contra OUTRA_SAIDA`, lista as que mudaram |
| `python testes/estados.py LOGS SAIDA 390x844` | fotografa os 193 estados raros: vazio, erro, só leitura, nome e texto compridos, série de 18 rodadas, cada tipo de conclusão |
| `--fonte 32` · `--tema claro` · `--letra maior` nos dois últimos | letra do aparelho a 200 % · as preferências de quem usa |
| `python testes/tempo.py LOGS versoes/index_vX.html index.html` | quanto trabalho cada versão dá ao processador: abrir, Histórico com 48 sessões, relatório, escolha na configuração, janela de termos, cada letra e cada quadro de rolagem. Conta só o da página: vale mesmo com o computador ocupado |
| `python testes/comparativo.py …` | pranchas de antes e depois, com a mesma sessão nas duas versões |

| Defeito | Roteiro do `rodar.py` |
|---|---|
| fora da borda, texto cortado ou maior que a caixa, texto sobre texto ou encostado na linha, palavra ou número partido, número longe da unidade ou do que ele conta, título de bloco do tamanho do da tela, vírgula ou ponto abrindo a linha, pontos da série espremidos ao lado do texto, seta fora da borda, barra de ação longe do rodapé, linha de tabela desalinhada, cabeçalho de tabela desfeito numa pilha de títulos, as duas xícaras da montagem escritas de jeito diferente, texto espremido ao lado do rótulo, linha comprida, texto encostado no do bloco ao lado, texto sem contraste no fundo em que aparece, alvo pequeno, frase de botão em colunas, a mesma palavra duas vezes, aspas retas ou sem par, botão discreto fora da margem, ícone e texto quase alinhados com a linha de baixo, ponto do perfil fora da nota ou em cima do texto, régua fora do centro, ação fora da tela, fim de página colado, janela que abre rolada | `telas768` `telas320` `estados768` `estados320` |
| o mesmo no tema claro | `claro390` `claro1366` `estadosclaro` |
| o mesmo com a letra a 125, 150 e 200 %, com zoom de 200 % e com o espaçamento de texto da norma | `letra125` `letra150` `letra390` `letra768` `raros390letra` `zoom640` `espaco390` `espaco768` |
| o mesmo nas larguras que ficam entre um aparelho e outro | `larguras` `larguras600` `larguras390letra` `larguras768letra` · `larga520` (janela de computador larga e baixa) · `deitadoletra150` `deitadoletra200` |
| o que se usa em cada passo fora da primeira tela, em pé e deitado; a preferência em duas linhas no relatório | `primeira390` `primeira393` (o celular de quem usa) `deitado844` `deitado800` `deitado740` `deitado667` `deitado1024` · com letra ampliada, `primeira390letra` `primeira768letra` `deitado844letra` |
| barra que esconde a recusa, o campo com foco ou meia tela; virar o aparelho e perder o lugar, com ou sem janela aberta, com um campo em uso ou depois de uma escolha; barra sobre o campo com o teclado aberto; aviso em cima da ação, do relógio ou do título | `recusa` `girar` `avisos` |
| toque repetido que passa para a tela seguinte, em vários ritmos; ação que muda de lugar; trava que engole o toque de quem tem pressa | `toques390` `rajadas` |
| rolar, ampliar com dois dedos ou toque que sobra dando nota; termo na xícara errada, ou digitado e perdido; ficha que muda ao ir e voltar; aviso de gravação fora da vista | `anotar` `semgravar` |
| ficha com conteúdo apagada ao sair, reabrir a montagem ou recarregar, em cada modo | `retomar` |
| relógio que empurra o que está embaixo; toque errado sem volta; toque duplo que tira dois itens, desfaz o primeiro ou baixa dois arquivos; tela que apaga no meio da infusão ou nunca mais; quem montou recebendo o próprio par | `relogio` `saidas` |
| configuração: ação à vista, o que falta, recusa, o que se repete recolhido, Enter, o mesmo nome escrito de outro jeito; botão do `.alog` que não abre a janela de arquivos, na configuração e no relatório | `configurar390` `configurar768` |
| preferência que não vale na hora, some ao reabrir, vai para o backup ou pisca ao abrir; relógio que toca quando pediram silêncio; as três letras somadas à do aparelho | `preferencias` |
| revelação que troca os lados, mostra o código antes da hora, pergunta por um número que ninguém escreveu, aceita marcas que se confundem ou inventa a torra de quem não sabe; correção que não chega ao relatório, às exportações ou ao backup; sessão antiga lida de outro jeito sem aviso | `identidade` (`IDENTIDADE=cenarios,antigas` roda só essas partes) |
| prova guiada: primeira prova que abre antes dos 8:00, também com o botão forçado ou depois de recarregar; instrução, contagem ou linha de etapas de outro minuto; anotação que some ou sai do lugar quando a etapa muda ou o aparelho vira; desvio sem registro; hora do gole inventada; crosta em café coado | `guiada` (`GUIADA=minutos,recarga` roda só essas partes) |
| tempo da bancada: minuto na etapa errada, etapas que não somam o total, pausa que mexe em outra coisa, número diferente na tela, nas exportações e no Histórico; montagem sem a chaleira, a purga ou "Como fazer?"; tela que apaga enquanto se monta, ou que nunca mais apaga | `bancada` (`BANCADA=mesa,pausa` roda só essas partes) |
| prova marcada: dia ou descanso errado, lembrete que vem marcado de casa, mudança que se perde, a que já foi travada voltando num backup antigo, plano estragado que entra; "Confira o plano" que diz o que ninguém escolheu ou empurra o formulário | `agenda` |
| hipótese: tela de prova, início ou plano lido que mostra o que se espera; veredito que a tela, o Histórico e as exportações dizem de jeitos diferentes; hipótese mudada que continua somando; próxima prova que perde a mudança ou a hipótese, ou que se guarda duas vezes; configuração à espera que a versão anterior leria como atrasada | `hipotese` (`HIPOTESE=ciclo,entre` roda só essas partes) |
| relatório largo: nome da lista que abre outra parte, parte que falta, duas à vista, foco perdido, lista que sai da tela ou que sai no papel; alargar e estreitar a janela | `lista` |
| arquivo arrastado que tira o app da tela, entra sem prévia ou vai para a torra errada | `soltar` |
| histórico: aviso de backup longe do topo; sessões antigas que alongam a página, somem ou faltam no papel; mês que diz um número e mostra outro; busca por data, código, sabor e retrogosto, em qualquer ordem e em mês fechado; voltar do relatório ao mesmo lugar | `historico` |
| escrever com o teclado aberto: ação, campo ou aviso escondido; desenho da página que muda no meio da palavra; entrar num campo que refaz a página inteira | `digita` `digitatablet` `digitadeitado` |
| régua ou número de porcentagem que não bate com a conta, refeita à parte; regra do plano errada por um acerto; régua sem contraste | `planos` `distinguidores` |
| texto ou botão sob o recorte da câmera, os cantos ou a barra do sistema | `recorte` |
| no iPhone instalado, arquivo que abre uma tela sem volta; backup dado como feito sem ter saído | `instalado` |
| ajuda que não é da tela, que rola, que mostra código ou nome, ou de onde o teclado não sai; palavra do app sem explicação | `ajuda390` `ajuda768` |
| primeiro uso: opção sem explicação, demonstração incompleta ou fora do alcance, régua do perfil sem escala ou com o número fora do traço, Enter que não anda, ajuda que manda fazer o que o modo não pede, Histórico vazio que oferece o que não serve | `primeirouso` |
| sessão apagada que não volta inteira, volta fora do lugar ou some sem ter saído do aparelho | `apagar` |
| anotar um termo: o certo que não vem primeiro; busca sem saída; resultado atrás do teclado; campo que anda enquanto se escreve; fase que passa para o termo seguinte; palavra escrita que some; o mesmo termo contado duas vezes | `termos` |
| guia sensorial: fatia ou linha que leva a outro lugar; tela sem saída, ou que diz de qual torra é a xícara; ordem que muda entre as duas xícaras; nome cortado ou de cabeça para baixo na roda; voltar que perde o lugar; família que não se pode anotar sozinha; cronômetro que conta toque dobrado; "não achei" que some; biblioteca com termo sem definição, referência ou origem; janela de nota sem o que a separa das vizinhas, ou com palavra repetida, nos 98 termos; pergunta que não se responde, pista dada como certeza, nota que perde o lugar ao ganhar nome; sensação do retrogosto no segundo errado | `guia` |
| prova em pares: tela que conta o placar, a torra ou a direção esperada antes da hora; mapa que não é o sorteado; resposta que muda ou se perde ao recarregar; mesa refeita com a mesma ordem ou para outra pessoa; dois dias lidos como um só; nota pedida antes da escolha, que trava a resposta, reaparece no par seguinte ou muda com a rolagem; preferência contada como se houvesse um lado esperado | `pares` |
| registro do painel juntado à torra errada; ajuste de gás que some, se repete ou perde a hora; 1º crack do Artisan comparado com o ouvido; Δ que não é o das duas células ao lado; curva que some do relatório, do resumo ou do JSON; importação estragada dentro de um backup; arquivos demais, de menos ou de outro tipo sem explicação | `painel` |
| treino: rodada que se perde ao recarregar ou no backup; volta no dia errado; segunda rodada do dia valendo como memória; toque dobrado que responde; resposta que muda depois de conferida; dúvida que não diz de qual prova veio | `treino` |
| série em pares contada de um jeito no aparelho e de outro no relatório, no resumo, no CSV, na nota .md, no JSON ou no Histórico; backup com série malformada, ou com código dentro do que alguém escreveu | `paresdados` |
| relatório que troca de xícara o que se percebeu, dá por certo o que está em dúvida, chama de ausente o que só não foi anotado, ou deixa descritor e retrogosto fora do resumo, do CSV, da nota .md, do JSON ou do Histórico; backup com ficha malformada | `relato` |
| iPhone sem aviso de que os dados podem sumir, ou aviso onde não há risco; instalar que parece perder tudo; Histórico que insiste sem motivo; "Instalar" sobre o nome do app com a letra ampliada; "voltar" que não fecha a janela; onde o toque não põe o foco no botão, página que vai ao topo ao fechar uma janela e foco que volta ao botão errado; anel de foco depois do dedo | `aparelho` |
| nome, papel, ligação, título; a A/B inteira só pelo teclado; foco perdido ou fora de ordem, desfazer fora de alcance, texto que some no alto contraste | `acesso` `teclado390` `teclado768` `foco` `ordem390` `ordem1440` `forcadas` |
| texto sobre texto e tabela sem cabeçalho no papel | `papel` |
| dados, textos e exportações diferentes dos da versão base; sessão antiga que abre diferente; conclusão trocada sem aviso; duas abas gravando uma por cima da outra; "Criar próximo A/B" fora da primeira tela do relatório; relatório que deixa o 0 da régua fora da conta, ou põe nela o não avaliado; app que não abre sem internet | `comparar` `atualizar` `conclusao` `series` `gravacao` `relatorio` `semrede` |
| combinação que ninguém previu: 9.100 toques ao acaso, com sorteio fixo, conferindo a cada passo a prova cega, os dados e se a ficha ou a resposta de um par perdeu algo, em andamento ou ao travar | `macaco` |

**Olhar as fotos faz parte.** O verificador não vê desalinhamento, repetição nem hierarquia. Defeito que só o olho pegou vira regra em `testes/aud.js`, quando dá para medir. Tamanhos de referência: 320×568, 360×800, 393×791 (o celular de quem usa, com o app instalado), 390×844, 412×915, 430×932, 768×1024, 1366×768, 1440×900 e 1920×1080.

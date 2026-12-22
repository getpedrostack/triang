# Sistema visual · Triângulo OCR

Vale desde a v2.24. Consultar antes de criar ou mudar qualquer tela. O sistema mora em dois lugares do `index.html`: os tokens e componentes na folha de estilo (`:root` em diante) e as peças que montam o HTML no script (bloco "peças do sistema visual"). `node testes/desenho.js` recusa o que foge dele.

---

## 1. Conceito: a mesa vista de cima

O app é usado em pé, com uma xícara na mão, por quem não pode ser influenciado pela tela. O desenho parte da mesa de cupping vista de cima, e disso saem três regras:

| Ideia | Como aparece | Por quê |
|---|---|---|
| **O círculo é a xícara** | Posição na mesa, amostra A/B, ponto do relógio, passo da ficha. Nada mais é redondo. | Quem vê um círculo sabe que é uma xícara, ou o lugar onde a prova está. |
| **O tempo é uma régua** | O que passou é traço cheio, o agora é um ponto, o que falta é traço fino. Vale para o relógio, para os passos e para as quatro etapas na barra. | A mesma leitura em três escalas: segundos, passos e sessão. |
| **O resto é papel** | Letra, espaço e linha fina. Preenchimento só no que se toca ou no que decide. | Uma superfície cheia chama a atenção; se tudo é caixa, nada chama. |

**A ação principal fica sempre no mesmo lugar**: no celular e no tablet, na barra do rodapé, em toda a largura, ao alcance do polegar. No computador, logo abaixo do conteúdo.

**Não é daqui:** cartão dentro de cartão, degradê, sombra em conteúdo, botão em forma de pílula, emoji ou símbolo no lugar de ícone, cor sem função, texto em caixa alta (só a assinatura da marca).

---

## 2. Tokens

Nenhum valor é escrito à mão fora do `:root`.

### Cor

Só existe o tema escuro (mesa de prova, luz baixa, tela que não ilumina as xícaras) e a versão para papel.

| Token | Valor | Uso |
|---|---|---|
| `--bg` | `#0a1c20` | fundo da página e dos campos dentro de janela |
| `--s1` | `#10272c` | apoio: recado, janela, campo, cartão da decisão |
| `--s2` | `#17343b` | controle em repouso: botão secundário, opção, chip |
| `--s3` | `#214650` | controle sob o cursor ou o dedo; trilho da régua |
| `--linha` | `#25454c` | divisória. Só organiza, nunca carrega informação |
| `--contorno` | `#5a7f87` | contorno de campo e de xícara (≥ 3:1) |
| `--ink` · `--ink-2` · `--ink-3` | `#f6efe6` · `#c9d3d0` · `#a2b2b1` | texto principal · apoio · legenda e rótulo |
| `--acao` | `#66c2c6` | uma cor só para tudo o que se toca e para o agora. `-cursor` e `-toque` são os estados |
| `--selecao` | `#143a40` | fundo do que está marcado, sempre com anel de 2 px em `--acao` |
| `--a` · `--b` | `#f4dec6` · `#db8752` | amostra A (referência, clara) e B (variante, cobre). **Sempre com a letra** |
| `--atencao` | `#eac565` | cuidado, tela privativa, demonstração |
| `--erro` | `#fa8ca4` | erro e ação que apaga |
| `--brand-*` | petróleo, café, cobre, caramelo, pêssego | marca: escudo, assinatura. Não usar em controle |

Contraste medido: `--ink` 9,0 a 15,3; `--ink-2` 6,7 a 11,4; `--ink-3` 4,6 a 8,0; `--acao` 4,9 a 8,4, conforme a superfície. Nenhum estado depende só da cor: vem com ícone, palavra, forma ou peso.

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

Números que se comparam ou que mudam sozinhos usam `font-variant-numeric:tabular-nums` (classe `.num` ou a regra do componente). Texto corrido não passa de `--medida` (64 letras).

### Espaço, raio, medidas

- **Espaço**, passo de 4: `--e1` 4 · `--e2` 8 · `--e3` 12 · `--e4` 16 · `--e5` 20 · `--e6` 24 · `--e8` 32 · `--e10` 40 · `--e12` 48 · `--e16` 64.
  - 4 a 8 dentro de um item · 12 a 16 entre itens · 24 entre blocos · 40 entre seções.
- **Raio**: `--r1` 4 parte interna e selo · `--r3` 12 controle e recado · `--r4` 16 superfície da decisão · `--r6` 24 janela · `--rx` 50 % **só xícara e ponto**.
- **Toque**: `--toque` 52 (mínimo de qualquer alvo) · `--toque-g` 56 (ação principal).
- **Linha**: `--traco` 1 · `--traco-f` 2. **Ícone**: `--ico` 20 · `--ico-g` 24.
- **Largura**: `--foco` 640 leitura · `--lado` 400 instrumento · `--larga` 1152 página.
- **Sombra**: só no que flutua. `--sombra-2` aviso · `--sombra-3` janela.
- **Tempo**: `--d1` 120 ms cor · `--d2` 180 ms estado e abertura · `--d3` 240 ms janela, com `--curva`. Tudo parado em `prefers-reduced-motion`.
- **Camadas**: `--z-acoes` 10 · `--z-barra` 20 · `--z-janela` 60 · `--z-aviso` 80.
- **Medidas locais**, que mudam com o lugar e por isso não ficam no `:root`: `--pe`, o que a barra de ações cobre embaixo; `--larg`, a largura do próprio aviso, de onde sai a margem do texto.

---

## 3. Composição

Três larguras, dois pontos de quebra:

| Faixa | Margem / calha | O que muda |
|---|---|---|
| até 599 (celular) | 16 / 16 | uma coluna; tabela larga vira bloco rotulado; ação no rodapé; janela sobe de baixo |
| 600 a 1247 (tablet) | 32 / 24 | A e B lado a lado; etapas na mesma linha da marca; ação ainda no rodapé |
| 1248 ou mais | 48 / 32 | conteúdo à esquerda e instrumento (relógio, checklist) à direita, sempre à vista; ação abaixo do conteúdo |

- **Por que 1248:** é a página de 1152 com duas margens de 48. Um tablet deitado (1180, 1024) fica na faixa de tablet: é tocado, não clicado.
- **Até 359**: linhas de rótulo e botões empilham. **Altura até 480** (celular deitado): barra e ações rolam com a página.
- **A coluna acompanha a letra.** Rótulo e campo lado a lado têm largura em `rem` e passam para baixo quando não cabem (`flex-wrap`, `auto-fit`). Largura em px corta o texto de quem usa letra grande.
- **Um eixo à esquerda.** Texto, campo, linha e botão começam na mesma vertical. Exceções: tela de momento (centralizada) e o texto dentro de recado e de lista.
- **Títulos de tela são a tarefa** ("Monte as duas xícaras") **ou a pergunta** ("Qual xícara é diferente?").

---

## 4. Peças

### Moldura e navegação

| Peça | Como usar |
|---|---|
| `tela({tipo, faixa, anel, sobre, id, titulo, lead, lado, corpo, acoes, depois})` | **Toda tela da prova.** `sobre` linha acima do título (de quem é, passo, trilha) · `lado` relógio · `acoes` barra principal · `depois` saídas (voltar, descartar), acima da barra |
| tipo `momento` | passar o tablet, resposta guardada: `anel` com ícone, tudo centralizado |
| `volta(act, rótulo)` | volta das telas de consulta, na linha acima do título |
| `secao(título, html)` · `.secoes` · `.duas-col` | seções de página; em `.duas-col`, principal e apoio no computador |
| `.faixa` | a tela inteira está num modo: "Tela privativa", "Demonstração". Uma por tela |
| `trilha(total, agora)` | feito · agora · a fazer. Nunca diz se acertou. Some acima de 18 |
| `.stages` | as quatro etapas; a linha de baixo da barra é o andamento |

### Ação

| Peça | Quando |
|---|---|
| `.btn.primary.big` | a ação da tela. **Uma por tela** |
| `.btn.ghost` | ação secundária (preenchida em `--s2`) |
| `.btn.quiet` | saída ou ação de apoio, sem fundo |
| `.btn.quiet.apaga` | descartar, apagar, cancelar: discreto em repouso, `--erro` sob o cursor |
| `.btn.danger` | só dentro da janela que confirma a perda |
| `.acts-fixas` · `.com-volta` | barra da ação principal; com seta de voltar à esquerda |
| `.actions` · `.actions-2` · `.row` · `.menores` | empilhados · dois iguais · fila que quebra · saídas |

### Escolha e campo

O marcado é igual em todas: fundo `--selecao`, anel de 2 px, peso 600 e, quando cabe, o sinal.

| Peça | Quando |
|---|---|
| `opcoes(nome, valor, [[v, título, apoio]], rótulo)` | escolha com consequência. O apoio aparece só na marcada |
| `seg(nome, valor, [[v, título]], rótulo)` | 2 a 4 opções curtas, lado a lado |
| `.sig` · `.chip` | marcar vários · o que já foi anotado, com ✕ |
| `campo(id, rótulo, controle, nota)` | todo campo, com o rótulo sempre à vista. Placeholder é exemplo, não rótulo |
| `umaLinha(id, bind, valor, letras)` | texto comprido que cresce em vez de cortar. Enter confirma |
| `.stepper` | número com − e + |
| `.posicoes.emparelha` | o mesmo campo de A e de B na mesma linha |
| `.err` + `aria-invalid` | recusa: diz o que falta e leva até o campo ("Ir para o código") |

### Informação

| Peça | Quando |
|---|---|
| `am('A')` · `amTxt('A', html)` | a amostra, com a letra, em qualquer lugar |
| `.note` · `.warn` · `.danger` | recado que muda o que a pessoa faz. Botões numa `.row` própria |
| `det(chave, título, html)` em `.dobras` | detalhe do relatório ou da configuração; lembra se ficou aberto |
| `dica(título, html)` | explicação que poucos procuram, no lugar de um parágrafo sempre aberto |
| `.kv` · `.difs` · `.prox` | nome e valor · diferença alinhada à direita · rótulo em coluna |
| `.fila` | dados curtos separados por "·", sem ponto solto no começo da linha |
| `table.t` · `.empilha` · `.tscroll` | tabela; no celular `.empilha` vira blocos com `data-label` |
| `.traj` | gás e ar: quando, quanto e em que fase, um ajuste por linha |
| `.tag` | selo de estado ("em andamento", "legado v1"). Não é botão |
| `.vazio` | sem dados: o que vai aparecer ali e o que fazer |

### Próprias da prova

| Peça | O que é |
|---|---|
| `.disc` · `xicaraBtn(...)` · `mapaHtml(...)` | xícara vista de cima; escolhida ganha anel e sinal |
| `clockHtml(t0, infusão, ctx)` | relógio com régua de 0 a 16 min e a janela de 8 a 14 |
| `.axis` · `.ap` · `.regua` | eixo da ficha; uma linha por posição; bolinha vazada = ainda não avaliado |
| `.receita` · `.passos` | a receita numa linha e o que fazer, em ordem |
| `.verdict` · `.decide` | as três perguntas do relatório; `.decide` é a única superfície cheia |
| `.pl` | A e B na mesma régua, com a diferença escrita |

### Sobreposição

- `openModal(html, foco)`: pergunta ou leitura curta. A última fileira de botões fica fixa. O foco começa na opção **segura** quando a outra apaga. Abre sempre no topo: o botão do rodapé recebe o foco sem rolar o conteúdo. Abrir uma janela tira o aviso da tela, e nenhum aviso entra por cima dela sozinho.
- `toast(texto)` 2,2 s · `toastDesfazer(texto, fn)` 6 s, no lugar de pedir confirmação. O aviso fica acima da barra de ações.

---

## 5. Estados

| Estado | Regra |
|---|---|
| Repouso | o que se toca tem fundo (`--s2`) ou cor de ação; o que não se toca, não |
| Cursor | um passo de superfície acima; só com `hover:hover` |
| Toque | muda na hora (120 ms) |
| Foco | anel de 2 px em `--acao-cursor`, com 2 px de folga; no campo, o próprio contorno. Nunca atrás da barra (`--pe`) |
| Marcado | fundo, anel, peso e sinal |
| Desativado | `--s1` com `--ink-3`; o texto do botão diz o que falta ("Toque no fundo da esquerda") |
| Erro | ícone, frase com a saída e foco no que falta |
| Vazio | `.vazio` com a próxima ação |
| Espera | não existe: nada vem da rede. O que pode falhar neste aparelho (ler .alog, restaurar, gravar) diz o motivo e o que ficou como estava |
| Só leitura | recado no topo e botões que gravam desativados |

---

## 6. Texto na tela

- Frase curta, no imperativo, com a palavra que a pessoa usa na mesa.
- O título não se repete embaixo. Cada dado aparece uma vez por tela.
- `naTela(txt)` adapta à tela o texto gravado (singular e plural, datas, "p < 0,001"). **As exportações não passam por ela**: o texto delas não muda por motivo visual.
- `cola(txt)` não deixa separar "OCR 349", "−1,5", "39 s" e "p = 0,02" entre linhas.
- Datas: 22 dez 2026, 14:05 · hoje, 14:05. Nas exportações, 22/12/2026.
- Na prova e na ficha nunca aparece OCR, cor de amostra ou acerto.
- Promessa só com prova: "Funciona sem internet" aparece no rodapé da tela inicial quando a cópia já está neste aparelho (`html.tem-copia` mostra `.com-copia`).

---

## 7. Acessibilidade

WCAG 2.2 AA como piso:

- Texto ≥ 4,5:1 e contorno de campo ≥ 3:1. O verificador recusa menos.
- Alvo de 52 px; 44 só dentro de chip e aviso.
- Letra do aparelho até 150 % sem perder conteúdo nem função: nenhuma palavra partida, opção cortada ou página mais larga que a tela. Só a tabela de dados rola, dentro da caixa dela.
- No triângulo, as xícaras são grupo de rádio (setas movem e marcam); na escolha e no "qual fundo", são botões `aria-pressed` num grupo com o nome da pergunta.
- O nome acessível contém o texto visível. `campo('', …)` sem id vira `<p class="rot">`, nunca `<label>` solto.
- Alto contraste do sistema (`forced-colors`): os tokens viram as cores do sistema; peça desenhada ou preenchida nova (régua, ponto, selo) entra na lista de `forced-color-adjust:none`.
- Papel: `beforeprint` abre as dobras e esconde `.so-cheio` sem dado; grades viram blocos para partir entre páginas; o que é fundo e precisa sair impresso entra na lista de `print-color-adjust:exact`.
- Sem setas nem sinais como notação ("↑2 ↓1"): tabela ou palavras.
- Janela prende o foco, Esc fecha, e o foco volta a quem abriu.
- Mudança que se vê é dita por `announce()`. Enfeite tem `aria-hidden`; número que depende do desenho tem texto equivalente (`.sr-only`).
- `prefers-reduced-motion` e `forced-colors` tratados.

---

## 8. Ícones e marca

- **Lucide** (licença ISC), grade de 24, traço de 1,75, em `ICO`; usar `ico('nome')`. São 27. Os que o CSS usa como máscara (`--i-ok`, `--i-info`…) saem do mesmo desenho.
- Ícone acompanha palavra. Sozinho só em ✕, seta de voltar, − e +, com `aria-label`.
- Escudo e assinatura (`escudo()`, `assinatura()`) no rodapé da tela inicial e do relatório e no topo do relatório impresso. Não são botão nem enfeite de tela de prova.

---

## 9. Papel

`@media print` troca os tokens por tinta sobre branco e esconde barra, botões e janelas. As dobras do relatório abrem antes de imprimir. Componente novo não precisa de regra de impressão se usar tokens.

---

## 10. Como mudar

**Tela nova da prova:** `render(tela({...}), etapa)`. Título, uma ação principal em `acoes`, saídas em `depois`. Se tiver relógio, em `lado`.

**Componente novo:** só se nenhum dos da seção 4 servir. Nome curto em português, tokens para tudo, os estados da seção 5, e uma linha na tabela daqui.

**Valor fora da escala:** entra em `EXCECOES` de `testes/desenho.js`, com o motivo. Hoje são 18, quase todas para centrar um traço ímpar.

**Cor nova:** token no `:root`, par em `PARES` do verificador e valor em `@media print`.

**Caractere novo** (outro sinal, outra língua): `python marca/gerar_fonte.py --conferir` diz se falta na fonte; sem o argumento, refaz o bloco `@font-face` a partir de `marca/fontes/`.

**Texto do relatório:** mudar a redação de `decide` ou `confianca` muda as exportações. Se é só para a tela, usar as partes (`forte`, `resto`, `complemento`) ou `naTela`.

## 11. Como conferir

`LOGS` = pasta dos `.alog` reais.

| Comando | O que pega |
|---|---|
| `node testes/desenho.js` | valor solto, token sem uso, contraste, símbolo no lugar de ícone, classe sem uso |
| `python testes/rodar.py LOGS --base versoes/index_vX.html` | todas as telas e 54 estados raros a 768×1024 e 320×640: nada fora da borda, texto cortado, palavra partida, alvo pequeno, linha longa, janela que abre rolada; semântica; a A/B inteira pelo teclado; mais dados e exportações |
| `python testes/fotos.py LOGS index.html SAIDA 390x844 768x1024 1440x900` | fotografa as 33 telas do roteiro e mede (`medidas.json`). Com `--contra OUTRA_SAIDA`, lista as que mudaram |
| `python testes/estados.py LOGS SAIDA 390x844` | fotografa os estados raros: vazio, erro, só leitura, cada tipo de conclusão |
| `--fonte 24` nos dois últimos | letra do aparelho a 150 % |
| `python testes/comparativo.py …` | pranchas de antes e depois, com a mesma sessão nas duas versões |

**Olhar as fotos faz parte.** O verificador não vê desalinhamento, repetição nem hierarquia. Defeito que só o olho pegou vira regra em `testes/aud.js`, quando dá para medir. Tamanhos de referência: 320×568, 360×800, 390×844, 412×915, 430×932, 768×1024, 1366×768, 1440×900 e 1920×1080.

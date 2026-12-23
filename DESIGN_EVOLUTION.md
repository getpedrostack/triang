# Evolução do design · Triângulo OCR

Uma seção por rodada de design, a mais recente no topo. O `DESIGN_SYSTEM.md` diz como o app é; este arquivo diz por que ficou assim, o que foi medido e o que ficou de fora. O `versoes/REGISTRO.md` cobre todas as rodadas, também as que não são de design.

Antes de uma rodada nova: ler a última seção, ver se as pendências ainda existem na versão atual e não reabrir o que está em "Decisões" sem um dado novo.

## Como dar nota

| Nota | Critério |
|---|---|
| 10 | nenhum defeito que se reproduza, confirmado em aparelho de verdade e com outra pessoa usando |
| 9 | nenhum defeito que se reproduza, sem essa confirmação |
| 8 | só refinamento, ou uma verificação importante que ainda falta |
| 7 | defeitos pequenos |
| 6 | defeito relevante, de alcance limitado |
| até 5 | defeito num caminho usado toda vez |

Não há média. A nota mais baixa diz por onde começar.

---

## v2.26 · 23/12/2026

**Em uma frase:** o desenho da v2.24 ficou. Mudou o que atrapalhava a mão, a letra grande, a tela deitada e quem erra um toque.

### Quem usa, onde e para quê

Quem torra é quem prova: 1 a poucas pessoas, em pé, com a colher numa mão e o celular ou o tablet na outra, luz baixa, e uma janela de 6 minutos (dos 8 aos 14) em que a xícara vale. O app não pode influenciar o que se percebe nem depender de internet.

| Uso | Frequência | O que mais custa |
|---|---|---|
| comparação A/B sozinho | toda bancada | preencher a configuração outra vez; tocar com a mão ocupada |
| comparação A/B em dupla | algumas | passar o aparelho sem revelar nada |
| relatório e próxima batelada | uma vez por sessão | achar a decisão |
| histórico | entre bancadas | achar a sessão |
| triângulo, treino, biblioteca | raro | lembrar a regra |

### O que já estava bom e não se mexeu

Identidade "a mesa vista de cima", uma ação por tela, A e B sempre com a letra, xícara como círculo, as três perguntas do relatório com a decisão na primeira tela, a régua do relógio, desfazer em vez de confirmar, recusa com "Ir para…", tela privativa em faixa âmbar.

### Problemas encontrados na v2.25

Em cada grupo, do que mais pesa para o que menos pesa. **G** gravidade · **F** com que frequência aparece · **E** esforço para corrigir. Tudo aqui foi reproduzido antes de mexer.

**Dados e prova cega**

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Rolar a página com o dedo sobre uma régua dava nota | a nota 3 virou 8, a 360×640 e 412×780 | alta | comum | baixo |
| Depois de anotar um termo a lista voltava para "Esquerda": o seguinte ia para a xícara errada | roteiro `anotar` | alta | comum | baixo |
| Sair do app com a montagem reaberta apagava a ficha já escrita, sem aviso | 4 dos 5 modos | alta | raro | médio |
| Toques em rajada atravessavam telas: mostravam o mapa da rodada seguinte a quem acabou de provar e revelavam com gente faltando | 3 toques a cada 260 a 300 ms, ou 5 a cada 200 ms | alta | raro | baixo |
| Falha ao gravar avisada no topo da página, fora da vista e sem anúncio | aviso a −536 px a 390×844 | alta | raro | médio |
| Nome, termo e sinal digitados, mas sem tocar em "Adicionar" ou "Anotar", sumiam calados | roteiros `configurar390` e `anotar` | média | comum | baixo |
| Ampliar a tela com dois dedos sobre as réguas dava nota e trocava as que já estavam | 4 virou 8 e 6 virou 1, sem aviso | alta | raro | baixo |
| Toque duplo no × tirava dois itens da ficha, e "Desfazer" só devolvia o segundo | três descritores, um toque duplo: sobra um | média | comum | baixo |
| Quem montou o par podia provar se o nome fosse digitado com outra caixa de letra ("bruno") | roteiro `saidas` | média | raro | baixo |
| Médias quase iguais desenhadas afastadas: o gráfico contradizia o número | 6,3 e 6, com B à direita de A | média | comum | baixo |
| Relógio iniciado sem querer, sem volta; tela que apaga na infusão; bipe mudo depois de recarregar | 6 toques, passando por "Descartar", para rever a montagem | média | comum | médio |
| "Revelar os resultados?" não dizia quem ainda não preencheu | leitura da tela | média | comum | baixo |

**Uso com uma mão**

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Ação da configuração no fim da página, e o erro longe do campo | página de 2.925 px na primeira vez, 3.636 com triângulo | alta | sempre | médio |
| Repetir uma sessão era tão comprido quanto a primeira | 3.089 px e 295 palavras | média | sempre | médio |
| Relógio empurrava o que estava embaixo a cada fase | 13 a 20 px; 160 com a letra a 200 % | média | sempre | baixo |
| Barra do topo em duas linhas | 81 px, contra 53 agora | média | sempre | baixo |
| Voltar de um relatório ao Histórico perdia o lugar e a busca, e a busca não achava a data como a lista a escreve | 24 e 200 sessões | baixa | comum | baixo |
| Enter não adicionava; "Adicionar" e "Anotar" vazios não respondiam | roteiro `foco` | baixa | comum | baixo |

**Telas e letra**

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Celular deitado: xícaras, réguas, relógio e botão fora da vista | 5 de 33 telas sem defeito a 844×390; ação a 851 px numa tela de 390 | alta | comum | alto |
| Letra do aparelho a 200 % quebrava quase tudo | 7 de 33 telas sem defeito no celular, 8 de 33 no tablet | alta | sempre, para quem usa | alto |
| Relatório mais largo que o celular com um termo livre comprido (no ar desde a v2.24) | rolagem lateral a 390 | alta | raro | baixo |
| Código de torra comprido e sem espaço caía sobre o código vizinho na montagem | três textos de 189 px em colunas de 109 | média | raro | baixo |
| Virar o aparelho voltava ao topo | posição 447 → 0 | média | comum | baixo |
| Lista cortava a opção escolhida; nome comprido e ✕ do chip saíam da borda | larguras de 584 a 648 e letra a 200 % | média | comum | baixo |
| Zoom de 200 % no notebook | 5 de 33 telas sem defeito a 640×400 | média | raro | médio |

**Acessibilidade**

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| App em branco no Safari anterior ao 16.4 | expressão regular que ele não lê | alta | raro | baixo |
| Cada toque que redesenhava jogava o foco no título; "Desfazer" ficava a 27 Tabs | roteiro `foco`; anel de 1,45:1 no aviso | alta | sempre, no teclado | médio |
| Campos da torra A e da B com o mesmo nome para o leitor de tela | 36 campos, 18 nomes | média | sempre, no leitor | baixo |
| Com as cores forçadas do sistema, o texto de todo aviso sumia, e a família filtrada na biblioteca não se via | contraste 1:1 | média | raro | baixo |
| Com o espaçamento de texto da norma, a página passava da tela | 401 px em 390 | média | raro | baixo |

**Leitura, papel e desempenho**

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Número longe do que ele conta; linhas de até 129 letras; página colada na borda | 22 quebras ruins a 390 | média | comum | baixo |
| Tabela da torra sem títulos na folha seguinte; data sobre a marca na demonstração | PDF de 7 folhas | baixa | raro | baixo |
| Histórico lento com 200 sessões | 187 ms de cálculo | baixa | raro | médio |

### O que mudou, e por quê

Nada foi refeito por gosto: cada mudança responde a uma linha das tabelas acima.

| Mudança | Por quê |
|---|---|
| Configuração com "Travar plano e começar" sempre na barra e "Falta: …" embaixo do nome | a pessoa sabe o que falta sem rolar nem errar primeiro |
| O que se repete da última sessão chega recolhido, com o valor na linha | confere em um olhar; abre só o que mudou |
| Sozinho, travar abre direto a montagem | a tela do meio perguntava o que já se sabia |
| Celular deitado em duas colunas; tablet deitado com o relógio ao lado do título | a ação e o relógio no mesmo lugar em todas as telas, e o que se usa sem rolar |
| A disposição responde à largura do espaço em letras (`@container` em `rem`), não à do aparelho | uma regra só atende letra grande, tela deitada e zoom |
| As quatro frases do relógio ocupam o mesmo lugar | nada anda na hora do toque |
| Com a letra ampliada, a xícara cresce só o que a palavra pede e o enfeite sai (pontos do passo, régua do tempo, cadeado) | letra grande não pode empurrar a escolha para fora da tela |
| A barra de ação só rola com a página quando tomaria quase metade da tela, ou com o teclado aberto e o aparelho deitado | é a exceção medida, não uma regra por tamanho de aparelho |
| Toque repetido ignorado por 0,5 s (0,7 no mesmo lugar) depois de trocar de tela, também nas réguas | como a ação não muda de lugar, o segundo toque acertaria a tela seguinte |
| Todo botão ignora o segundo toque no mesmo lugar, menos o − e o + | ele desfaria o primeiro, ou acertaria o que subiu para o lugar |
| Rolar ou ampliar com os dedos sobre a régua devolve a nota que estava | só o toque e o arrasto para o lado dão nota. Com dois dedos o navegador não avisa que é gesto: conta quanto o dedo andou para cima ou para baixo |
| "Zerar o relógio", "Voltar à montagem" para quem prova sozinho, Ctrl+Z | errar custa um toque, não um descarte |
| O que ficou digitado entra ao sair do passo, com um aviso que diz em qual xícara | ninguém perde o que escreveu por não ter tocado em "Anotar" |
| O mesmo nome com outra caixa ou acento é a mesma pessoa | quem monta não prova, escreva como escrever |
| Tela acesa com o relógio andando, até 30 min | a mão está na colher |
| Aviso de gravação na barra do topo | aparece onde a pessoa está |
| Médias próximas uma acima da outra, na posição exata | o desenho não contradiz o número |
| Número colado ao que ele conta em toda a tela; linha de leitura com limite | ninguém lê "−1," e "5" em linhas separadas |
| Ordem do Tab igual à da tela; frase embaixo do campo vazio, ligada a ele; cores forçadas | teclado, leitor de tela e alto contraste chegam aonde o dedo chega |
| De volta do relatório, o Histórico está na mesma sessão e com a mesma busca | comparar sessões é abrir e voltar várias vezes |

### Antes e depois

**33 telas sem nenhum defeito, pela mesma auditoria** (a final, mais rígida que a de cada versão na época):

| Tamanho | v2.25 | v2.26 |
|---|---|---|
| 320×568 | 18 | 33 |
| 360×800, 390×844, 412×915, 430×932, 768×1024, 1024×768 | 19 | 33 |
| 1280×800, 1366×768, 1440×900, 1920×1080 | 20 | 33 |
| deitado ou com zoom: 844×390, 667×375, 640×400 | 5 | 33 |
| 390×844, letra a 125 % | 9 | 33 |
| 390×844, letra a 200 % | 7 | 33 |
| 768×1024, letra a 200 % | 8 | 33 |
| 320×568, letra a 150 e 200 % | 7 e 5 | 33 |
| deitado com letra a 125, 150 ou 200 %: 844×390, 740×360, 667×375, 932×430, 800×304 | 4 a 5 | 33 |
| 1024×768 e 1440×900, letra a 200 % | 9 | 33 |

São 34 combinações de tamanho e letra no código final; as outras (568×320, 600×960, 360×640) também dão 33. O número quer dizer que nenhuma regra da auditoria acusou nada, e não que a tela é perfeita: o que ela não mede está em "Limites".

**Caminho completo, a 390×844, com toque de verdade:**

| Caminho | Telas | Toques | Rolagens | Palavras na tela | Quanto a página anda com os toques |
|---|---|---|---|---|---|
| A/B sozinho | 14 → 13 | 39 → 38 | 3 → 1 | 910 → 761 | 0,032 → 0,003 |
| A/B, uma monta e duas provam | 22 → 22 | 63 → 63 | 4 → 1 | 1.458 → 1.315 | 0,032 → 0,003 |
| Triângulo de 6 rodadas | 34 → 34 | 53 → 53 | 3 → 2 | 1.695 → 1.656 | 0,031 → 0,002 |

O número de toques quase não mudou: quase todos são marcação ou proteção da prova cega. O que caiu foi rolar, ler e corrigir.

**Resposta, a 390×844, com o processador 4 vezes mais lento:**

| Medida (mediana) | v2.25 | v2.26 |
|---|---|---|
| Maior conteúdo na tela (LCP), 21 aberturas | 428 ms | 460 ms |
| Deslocamento sozinho (CLS) | 0 | 0 |
| Toque numa escolha da configuração | 120 a 168 ms | 144 a 184 ms |
| Toque numa régua da ficha | 24 ms | 16 ms |
| Abrir o relatório | 152 ms | 144 ms |
| Abrir o Histórico com 48 sessões | 432 ms | 272 ms |
| Abrir o Histórico com 200 sessões, só o cálculo, sem freio | 278 ms | 122 ms |

A abertura ficou 32 ms mais lenta num aparelho desses, e os toques da configuração até 24 ms: é o preço das regras de encaixe. Os toques seguem abaixo dos 200 ms em que uma resposta parece imediata. O Histórico cheio melhorou, mas ainda passa disso.

### Revisão independente

Duas passadas. A primeira foi interrompida no meio; o que ela já tinha provado foi reproduzido e corrigido. A segunda foi inteira, sobre uma cópia congelada do código corrigido: sete especialistas (direção de arte, tipografia, uso, acessibilidade, responsividade, engenharia, regressões) e um oitavo encarregado de contestar os outros.

- **35 achados, 30 diferentes.** Todos se reproduziram. O contestador rebaixou quatro e chamou um de preferência. Os 30 foram corrigidos, cada um com um teste que falhou antes.
- **13 deles eram defeitos que a própria rodada tinha criado.** O mais caro: "Voltar à montagem" e depois sair do app apagava a ficha escrita. O mais repetido, visto por cinco revisores: "Desfazer" seguia para a tela seguinte, onde não desfazia nada.
- **O contestador achou mais quatro que ninguém viu** (termo digitado que sumia, nome com outra caixa, busca por data, toque que sobrava numa régua) e plantou quatro defeitos que a bateria não pegava. Os oito estão resolvidos, e os plantados agora são pegos.
- O veredito dele: "melhor que a v2.25 no uso, mas não deve ser publicada como está", com quatro correções. As quatro foram feitas.

Depois da revisão, olhando fotos, medindo os caminhos e com toques ao acaso, apareceram e foram corrigidos:

| Defeito | Prova |
|---|---|
| Série de 18 rodadas: os pontos empurravam a página para fora | 421 px em 390; a v2.25 já passava a 320 |
| Barra de ação 234 a 270 px acima do rodapé em cinco telas do tablet em pé, regressão da mudança na ordem do Tab | nenhum teste via; regra nova na auditoria |
| Relatório de triângulo rolava para o lado com a letra a 125 % em 320 px | roteiro `letra125` |
| Celular estreito com letra a 200 %: título do bloco igual ao da tela, códigos do Histórico partidos, "variante" sobre "variante" | 46 falhas em `larguras390letra` e `larguras768letra` |
| Marcar o lembrete de bancada até 0,7 s depois de uma escolha não marcava nada: a trava do toque repetido, desta rodada, tomava o repasse do navegador (do texto para a caixa) por um segundo toque | quatro caixas tocadas, nenhuma marcada, no dedo e no mouse. Nenhum roteiro via; quem viu foi a medida do caminho do triângulo |
| Toque duplo em "Zerar o relógio" religava o relógio | roteiro `saidas` |
| Vírgula ou "?" sozinhos no começo da linha; os quatro passos da ficha em 3 + 1; a seta do Histórico longe da borda | três regras novas na auditoria |
| Com a letra ampliada, regressões desta rodada: xícaras tão grandes que "Sem preferência" saía da tela no tablet, impressão livre em coluna, primeira régua abaixo da dobra no celular | comparação passo a passo com a v2.25: das 2 xícaras à vista, sobrava nenhuma |
| Celular deitado com a letra a 150 %: ação fora da tela em 21 das 33 telas, como na v2.25 | roteiro `deitado844letra` |
| Deitado, com o teclado aberto, a barra tomava metade do que sobrava | roteiro `girar`, com a janela encolhida para 190 px |
| O documento do sistema visual descrevia 11 medidas que o código não usava | `desenho.js` agora compara os dois |

**Recusados, com o motivo:** 568×320 em duas colunas (não cabe, empilha e rola); página estreita de 800 a 874 px (não se reproduziu); campo coberto pelo teclado do celular (o cursor continua à vista).

### Maturidade

Notas minhas, conferidas com as dos revisores. As deles, na segunda passada, são de antes das correções que eles pediram.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Identidade visual | 8 | 8 | não mudou |
| Composição visual | 6 | 8 | celular e tablet deitados refeitos |
| Alinhamento | 7 | 8 | relógio na coluna, linhas de tabela na mesma altura |
| Geometria | 8 | 8 | xícaras e réguas medidas em 0 px de desvio |
| Proporção | 7 | 8 | barra do topo e configuração menores |
| Tipografia | 6 | 8 | número preso ao que conta, linha até 86 letras |
| Harmonia cromática | 8 | 8 | cores forçadas corrigidas; simulação de daltonismo sem defeito |
| Hierarquia visual | 7 | 8 | título da tela sempre o maior |
| Iconografia | 7 | 8 | um símbolo por sentido, contagem conferida |
| Espaçamento | 7 | 8 | fim de página, tabelas e dobras |
| Consistência | 7 | 8 | ação sempre no rodapé, conferida por regra |
| Arquitetura da informação | 7 | 8 | configuração em dobras, volta ao mesmo lugar |
| Usabilidade | 6 | 8 | menos rolagem e menos leitura no caminho de sempre |
| Intuitividade | 6 | 7 | ninguém de fora usou ainda; os planos do triângulo pedem leitura |
| Ergonomia | 5 | 8 | ação ao alcance do polegar, nada anda na hora do toque |
| Acessibilidade | 5 | 8 | teclado, letra, zoom e cores conferidos; falta leitor de tela de verdade |
| Responsividade | 6 | 8 | 320 a 1.920 px, em pé e deitado; 568×320 rola |
| Visualização de dados | 7 | 8 | posição exata das médias |
| Desempenho | 8 | 8 | Histórico mais rápido; cálculo de estilo um pouco mais caro |
| Estabilidade visual | 6 | 8 | relógio e toques não empurram mais nada |
| Prevenção de erros | 5 | 8 | rolagem, rajada, nome, termo e ficha protegidos |
| Acabamento estético | 6 | 8 | sobreposições e quebras; falta ver em aparelho de verdade |
| Maturidade do design system | 7 | 8 | documento e código comparados por teste |

As notas de identidade, harmonia, intuitividade e acabamento são opinião. As outras têm uma medida ou um roteiro por trás.

### Decisões

- **As telas da rodada do triângulo continuam separadas.** Juntar mapa e prova pouparia toques e quebraria a prova cega.
- **Confirmar ao revelar fica.** É a única ação que não tem volta.
- **O lembrete de bancada continua item por item.** Um toque só viraria reflexo.
- **Sem transição entre telas.** Na bancada ela só atrasa.
- **Tema claro e gráfico da incerteza de pd** são decisão de produto, não de acabamento.
- **As palavras nas pontas das réguas não mudam:** mudariam o que as fichas antigas querem dizer.
- **Lista que ocupa a linha inteira pode cortar um nome comprido** fechada. A lista do navegador não quebra linha; aberta, mostra tudo.

### Referências consultadas

| Onde | O que se aproveitou ou confirmou |
|---|---|
| Cropster Cup ([produto](https://www.cropster.com/products/cup/), [preparo da sessão](https://www.cropster.com/news-detail/improved-workflow-set-up-your-cupping-sessions-in-just-a-few-clicks/)) | preparar com poucos toques; prova cega com uma pessoa montando e outra provando |
| [Catador](https://apps.apple.com/us/app/catador-cupping/id527031134), [SCA CVA](https://sca.coffee/sca-news/the-coffee-value-assessment-and-tools-expands-to-two-digital-platforms) | descrição separada de preferência |
| [Conduct Science](https://conductscience.com/experience/sensory-testing-software), [Compusense](https://compusense.com/platform/study-design-data-collection), [RedJade](https://redjade.net/wp-content/uploads/2019/08/RedJade-Feature-List.pdf) | nada que identifique a amostra na tela de prova; aqui, ao contrário de um deles, recarregar não recomeça a sessão |
| Android: [disposições](https://developer.android.com/develop/ui/compose/layouts/adaptive/canonical-layouts) e [classes de tamanho](https://developer.android.com/develop/adaptive-apps/guides/use-window-size-classes) | relógio como painel de apoio com a tela deitada |
| WCAG: [1.4.4](https://www.w3.org/WAI/WCAG21/Understanding/resize-text), [1.4.10](https://www.w3.org/WAI/WCAG22/Understanding/reflow), [2.4.11](https://www.w3.org/WAI/WCAG22/Understanding/focus-not-obscured) | letra a 200 %, zoom sem rolagem lateral, foco nunca coberto |

### Testes

O que o pedido exigia e quem confere. `testes/tudo.py` roda os 57 roteiros de uma vez, em 4 a 8 minutos. A lista completa, com o defeito que cada roteiro pega, está no `DESIGN_SYSTEM.md`, seção 11.

| Exigência | Roteiro |
|---|---|
| tamanhos, orientação e larguras entre um aparelho e outro | `telas*`, `estados*`, `deitado*`, `larguras*`, `larga520`, `girar` |
| zoom, letra maior e espaçamento | `zoom640`, `letra*`, `larguras*letra`, `deitadoletra*`, `primeira*letra`, `espaco*` |
| ação à vista, alvo de 52 px, nada sobreposto nem fora da borda | auditoria em toda tela, `primeira*`, `recusa`, `avisos` |
| toque repetido e aparelho lento | `toques390`, `rajadas`, `anotar` |
| teclado, foco, nomes e cores forçadas | `acesso`, `teclado*`, `foco`, `ordem*`, `forcadas` |
| conteúdo comprido, muitos dados, sem dados, erro | 84 estados raros, `historico`, `semgravar`, `recusa` |
| sem internet | `semrede` |
| dados, contas e exportações iguais aos da v2.25 | `comparar`, `atualizar`, `decide_cmp.js`, `conclusao.js` |
| o que ninguém pensou | `macaco`: toques ao acaso, conferindo prova cega e dados a cada passo |

**Expectativas que mudaram**, por mudança de comportamento ou para apertar o teste, nenhuma para deixar passar um defeito:

| Teste | Antes | Agora | Por quê |
|---|---|---|---|
| `saidas` | "Desfazer" do relógio por 6 s | "Zerar o relógio", sem prazo | 6 s não bastam para perceber o engano |
| `configurar390` | mudar outra escolha não apaga o nome digitado | o nome digitado entra na lista | contar só na hora de travar deixava rodadas desiguais |
| `acesso` | sempre passa por "Ver como montar" | só quando o passo existe | sozinho, a montagem abre direto |
| `acesso` | barra cobre o que está na altura dela | cobre só as colunas que ocupa | deitado são duas colunas |
| auditoria, alvo de toque | tamanho do botão | inclui a área estendida | é ela que recebe o dedo |
| auditoria, opção cortada | só a escolhida, em toda lista | todas, menos em lista que já ocupa a linha | a lista do navegador não quebra linha |
| `comparar` | texto da tela letra por letra | espaço que não quebra vale espaço; "Ana: 8" vale "Ana 8" | mudança de propósito, só na tela; exportações continuam letra por letra |
| `toques390`, `rajadas`, `anotar`, `saidas` | toques no ritmo que o computador deixasse, repetindo a medida quando atrasavam | hora marcada em cada toque | o app conta a hora do toque, e com o computador ocupado o teste media outro caso. Depois da troca, 15 defeitos plantados na trava e nas réguas: todos pegos |
| `rajadas` | fora do mesmo lugar, conferia só a troca de tela | também abrir e fechar janela, e o toque que o aparelho atende com atraso | plantar de novo os defeitos conhecidos mostrou que dois escapavam |
| `girar`, `saidas` | mediam depois de 200 a 500 ms | esperam a tela ser desenhada e o arquivo chegar | com o computador ocupado mediam antes da hora e acusavam um defeito que não existe: a barra se ajusta no mesmo quadro em que a tela muda de tamanho |
| letra ampliada | 150 % | 125, 150 e 200 % | a norma pede 200 % |
| `desenho.js` | medidas locais aceitas: `--pe` e `--larg` | `--larg`, `--min` e `--hora`; `--pe` quem escreve é o código | cada uma é parâmetro de uma peça só; a que deixar de ser usada passa a ser recusada |
| `desenho.js` | não olhava o script | recusa a expressão regular que deixa o app em branco no Safari antigo | corrigida nesta rodada, nada impedia que voltasse |

### Limites

- Tudo foi medido no Edge, com toque e tamanho de tela simulados. **Não foi testado:** celular ou tablet de verdade, Safari, leitor de tela, alto contraste do Windows, som e tela acesa num aparelho.
- O teclado do celular foi simulado encolhendo a janela. Aparelhos que o põem por cima da página, sem encolher, não foram testados.
- Com a letra a 200 % no celular em pé, montar, escrever e escolher pedem uma rolagem, como na v2.25. No tablet cabe tudo, menos as réguas a partir do segundo eixo do passo.
- 280 px de largura ficou de fora.
- A janela do léxico, com o teclado do celular aberto, mostra poucos resultados, como antes.

### Oportunidades

1. Usar uma bancada inteira no tablet e anotar onde a mão hesita. É o que falta para qualquer nota passar de 8.
2. Resultados do léxico logo abaixo da busca, para o teclado não tapar.
3. Histórico cheio em partes (as sessões recentes primeiro), para abrir abaixo de 200 ms num celular lento.
4. Gráfico simples da faixa de pd no relatório de triângulo.
5. O gesto de voltar do Android: o app não o trata, então ele deve sair do app mesmo com uma janela aberta. Nada se perde, mas a ficha volta pela entrega. Fechar só a janela seria melhor; precisa de um aparelho para conferir.

---

## v2.24 · 12/2026

Sistema visual "a mesa vista de cima": círculo é xícara, tempo é régua, o resto é papel; tudo em token; relatório com a decisão na primeira tela. Motivos, medidas e verificação na rodada 24 do `versoes/REGISTRO.md`.

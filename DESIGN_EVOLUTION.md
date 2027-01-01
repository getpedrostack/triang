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

## v2.38 · 31/12/2026

**Em uma frase:** o relatório mostra onde foram os minutos da bancada, etapa por etapa, e a montagem passa a dizer as duas coisas que faltavam na hora de moer: ligar a chaleira antes e purgar o moedor entre as torras.

A hora de cada etapa já se gravava, e ninguém a via. Para medir, percorri a 371 × 372 como quem nunca montou uma mesa: arquivos de torra reais, relógio e notas simulados. No caminho apareceu algo que pesa mais que o tempo. A montagem não falava em purga.

### Problemas encontrados na v2.37

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| **Na hora de moer, nada dizia para purgar o moedor.** O resto da primeira torra cai na xícara da segunda, e as duas ficam mais parecidas do que são, numa prova que procura diferença | a montagem, nos três desenhos. A palavra só aparecia numa dobra da configuração, na conta de café do plano e na ajuda | alta | toda prova | baixo |
| **O relatório dizia quanto durou, e não onde.** Esperar, provar e revelar vinham num número só | "até a água 7 min · da água à revelação 19 min" | média | todo relatório | médio |
| Interrupção contava como bancada; passando de 2 h, a sessão inteira saía da conta | a conta do tempo | média | de vez em quando | médio |
| A água é pedida logo depois da moagem, e nenhuma tela mandava ligar a chaleira | a palavra não existia no app | média | toda prova | baixo |
| A montagem era a única tela da prova sem "Como fazer?" | o percurso | média | a primeira prova de qualquer pessoa | baixo |
| Moendo, pesando ou com a chaleira na mão, a tela apagava: só o relógio ligado a segurava | o código da tela acesa | média | quem prova sozinho | baixo |
| A configuração estimava por tabela o que o app já tinha medido, e da medida só dizia o total | a configuração | baixa | toda configuração | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **"Moa uma torra por vez: um pouco no lixo, depois cada dose na sua xícara"**, na A/B, no triângulo e nos pares, com ou sem quem prepare | diz a purga e a ordem. Purgar as duas e só então moer as doses não limpa nada |
| "Ligue a chaleira agora" é o primeiro passo, no cupping por imersão e enquanto a água não foi servida | é o que mais demora, e esquenta sozinha enquanto se mói |
| "Como fazer?" também na montagem: purga, dose, moagem, alças, e por que importa | qualquer pessoa conclui a prova seguindo só o app |
| A tela fica acesa por 15 min enquanto se monta sozinho e, depois, enquanto se espera a água. Com alguém preparando, na montagem não: ali está o mapa | é com a chaleira na mão que se toca em "Comecei a servir a água" |
| **O tempo em faixas, todas na mesma escala:** montagem, espera, prova e notas, revelação, cada uma começando onde a de cima acaba, com a marca dos 30 min | vê-se onde foi o tempo antes de ler um número |
| Se passou da meta, uma frase diz onde há o que ganhar. Se foi na prova, diz que ela não precisa encurtar | o app não apressa quem prova |
| "Descontar uma pausa": em que etapa e quantos minutos | a tela apaga sozinha, e sair do app não é sair da bancada. Só quem estava lá sabe |
| No relatório, junto do relógio de cada ficha, quanto se ficou em cada tela dela | mostra o que demora dentro da prova |
| No Histórico, "Onde vai o tempo da bancada": o costume de cada etapa e prova a prova. Na configuração, o costume ao lado da estimativa | uma é de tabela, a outra é de quem prova, e cada uma leva o seu nome |
| Etapas, pausa e telas da ficha saem nas exportações e vão no backup | a conta se refaz fora do app |

### De onde vem cada número

- **Medido pelo app:** a hora de travar o plano, da água, da primeira palavra sobre o gole, de cada tela da ficha, de travar e de revelar.
- **Dito por quem prova:** a pausa.
- **Calculado:** as etapas, o costume (a mediana das últimas comparações, a partir de duas) e o que passa da meta.
- **Suposição do app:** quanto cabe a cada etapa numa prova de 30 min (montar 8, esperar 8, provar 12, revelar 2). Só serve para escolher a frase, e muda quando houver provas medidas.
- **Da norma:** o [protocolo de cupping da SCA](https://sca.coffee/research/protocols-best-practices) pede que um pouco da própria amostra passe pelo moedor antes das xícaras dela, sem dizer quanto. Quanto fica retido no EK43 daqui, ninguém mediu.

### Antes e depois

| Medida | v2.37 | v2.38 |
|---|---|---|
| Partes em que o relatório divide o tempo de uma A/B | 2 | 4, e mais as telas da ficha |
| Passos que faltavam na montagem | 2, a chaleira e a purga | nenhum |
| Caminho da 371 × 372, sozinho, do início ao relatório | 34 toques, 9 campos, 3.409 palavras | 34 toques, 9 campos, 3.425 palavras |
| Palavras na montagem A/B | 101 | 112 |
| Tela acesa, para quem prova sozinho | da água em diante | desde a montagem |
| Processador: abrir o app · Histórico com 48 sessões · um relatório | 119 · 34 · 62 ms | 123 · 36 · 61 ms |
| Abrir com 200 sessões guardadas | 107 ms | 111 ms, dentro da variação da medida |
| Tamanho da página · comprimida | 990 · 328 KB | 1.009 · 335 KB |

### Revisão

| Defeito | De onde veio |
|---|---|
| a exportação em CSV parava quando a pausa cobria uma etapa inteira | desta rodada; achado relendo o código |
| com a pausa na prova, as telas da ficha somavam mais que a etapa, sem dizer por quê | desta rodada; achado relendo. Agora a linha avisa |
| o texto novo da montagem tirou da primeira tela os passos dos pares, o relógio do triângulo deitado e "Vou usar outra marca" | desta rodada; três roteiros acusaram. O texto encolheu e, deitado, os pontos da série saem da linha de "Como fazer?" |
| a primeira frase da purga dava para ler como "purgue as duas, depois moa as duas" | desta rodada; visto ao encurtar a frase |
| quem saía da prova e voltava logo ficava até 30 s sem a tela garantida, e quem ia da montagem para a água também | o primeiro caso é de antes; o segundo, desta rodada, e foi ele que mostrou o outro |
| o relatório da prova em pares não abria | desta rodada; o roteiro dos pares acusou |
| com letra a 200 %, a janela da pausa abria rolada, com o teclado por cima da primeira pergunta | desta rodada; a auditoria acusou |
| a 320 px, "30 min" quebrava letra a letra embaixo da marca, e quatro opções viravam três e uma | desta rodada; visto em foto |
| com o espaçamento de texto da norma, "< 1 min" passava da coluna | desta rodada; o roteiro do espaçamento acusou |
| "caramelo/rapadura/melado", escrito em "O que mudou", quebrava no meio de uma palavra a 320 px e, com letra a 200 %, em "Como cheguei à decisão" | de antes; o macaco achou ao acaso o primeiro, e o estado de teste que nasceu dele mostrou o segundo |

### Decisões

- **A pausa é dita, nunca adivinhada.** Aparelho parado não é prova de que se parou.
- **Durante a prova, nenhuma tela fala em meta nem em tempo gasto.** O relógio continua dizendo só o que fazer agora.
- **Uma prova não faz costume.** Ele só aparece com duas comparações ou mais que tenham as quatro etapas.
- **O tempo não decide nada:** fora da decisão, da confiança e da conclusão gravada.
- **As estimativas da configuração ficam como estão** até haver três provas medidas por etapa.

**Pensado e recusado:** descobrir a ausência pelo aparelho parado; meta por etapa na tela da prova; estimativa pessoal para triângulo e pares, sem sessões que a sustentem; xícaras iguais escondidas no meio da prova, que mexem na estrutura da ficha na véspera da primeira prova guiada.

### Maturidade

"Antes" é a nota corrigida: a v2.37 estava com notas altas demais, porque os defeitos já existiam.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Prevenção de erros | 5 | 8 | toda prova passa pela montagem, e sem a purga a diferença podia sair menor do que é; falta a primeira prova de verdade com os passos novos |
| Visualização de dados | 7 | 8 | o tempo era um número partido em dois; falta uma prova real nas faixas |
| Ergonomia | 7 | 8 | a tela apagava com as mãos no moedor; falta a mesa, com a mão molhada |
| Intuitividade | 7 | 7 | a montagem ganhou "Como fazer?"; ninguém que nunca fez um cupping seguiu o app sozinho ainda |
| As outras 19 | 8 | 8 | sem mudança que as altere |

### Testes

- **A bateria inteira** rodou duas vezes, 8 min cada, com a v2.37, que está no ar, como base de `comparar` e `atualizar`. Na primeira, 10 acusações de seis causas: cinco do app, que estão na tabela de cima, e uma do teste. Na segunda, com 88 roteiros, uma: "melado" partido também em "Como cheguei à decisão", só com letra a 200 %. Corrigida, os nove roteiros que desenham ou comparam o relatório passam no arquivo final.
- **Sem navegador, no arquivo final:** 723 conferências, 0 falhas. `decide_cmp`, 4.000 sessões: mesma decisão e mesma confiança da v2.37, com e sem pausa.
- **Dois testes novos, com o mesmo nome.** `bancada.js`: cada etapa contra uma conta refeita à parte, em 4.000 mesas ao acaso, com pausa, duas fichas, duas montagens, sem relógio e sessões antigas. `bancada`: a prova inteira com horas impostas, no celular e no tablet, a pausa, o Histórico, as exportações, os passos da montagem em cada modo, a tela acesa e a restauração.
- **`primeira393`:** a conferência da primeira tela, em pé, ganhou o tamanho do celular de quem usa, 53 px mais baixo que o que havia. Só os pares com quem prepara, e já com a água servida, pedem uma rolagem ali.
- **7 estados raros novos** (193 ao todo), fotografados e olhados no celular, no tablet, no computador, no tema claro e com letra a 200 %, nem todos em todos os tamanhos.
- **54 defeitos plantados,** 18 nas contas e 36 nas telas. Cinco passaram da primeira vez, e o furo era do teste: a montagem mais longa era sempre a primeira; as sessões geradas com triângulo não tinham hora, nem havia mesa sem a hora da água; no CSV ninguém conferia de quando a quando ia cada faixa; a frase comprida dos pares ainda cabia no tamanho em que se conferia. Hoje os 54 são acusados.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `saidas` | antes da água, a tela espera acesa por 15 min, em vez de já poder apagar | é com a chaleira na mão que se toca no botão |
| `relato` `paresdados` | contam também as etapas, a pausa e as telas da ficha | dado novo |
| `comparar` | contra versões até a v2.37, a linha do tempo de bancada é conferida à parte | ela passou a dizer as etapas |
| `forcadas` | só conta o texto que está na tela antes e depois da foto | um aviso que sumia no meio da leitura saía como texto ilegível |

### Limites e pendências

- **Ninguém fez um cupping com esta versão.** Os minutos passaram no relógio do teste, e as notas são simuladas.
- As quatro etapas existem nas provas feitas da v2.37 em diante, que é quando se começou a guardar a hora do primeiro gole. Nas de antes, espera e prova vêm juntas.
- Continuam: tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. A 371 × 372, a partir de 01/01/2027: a primeira prova guiada de verdade e a primeira com as etapas medidas.
2. Xícaras iguais escondidas no meio da prova, para medir quanto as notas de cada um variam sem que se saiba.
3. Duas perguntas sobre o mesmo par de xícaras, sem servir tudo de novo.
4. Com três provas medidas, trocar a suposição de cada etapa e a estimativa da configuração pelo que se mediu.

---

## v2.37 · 27/12/2026

**Em uma frase:** o app passa a conduzir a prova. O relógio diz o que fazer em cada minuto e só abre a primeira prova aos 8:00, os cheiros ganham lugar próprio e, no fim, a pergunta traz o que a pessoa escreveu no fundo da xícara.

O pedido tinha duas partes. A primeira: um instrutor de bancada, que leve até o fim quem nunca fez um cupping. A segunda, uma correção, veio na frente porque mexe no resultado: "Qual fundo estava à esquerda? Fundo 1 ou Fundo 2".

### Problemas encontrados na v2.36

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| **A pergunta do fundo podia trocar as duas torras.** Sozinho, o app sorteava qual torra seria o "Fundo 1" e só dizia na montagem. Quem escreveu o código na xícara e respondeu pensando que 1 era a primeira torra inverteu tudo | reproduzido na v2.36: quando o sorteio dá a segunda torra ao 1, metade das vezes, B melhor em tudo vira "a favor de A: manter o controle" | alta | toda prova de quem prova sozinho | médio |
| **A primeira prova não tinha hora.** Depois de "Embaralhei sem olhar", a tela pedia a impressão em qualquer minuto, também sem relógio, e o botão seguia | nenhuma condição de tempo no código nem na tela | alta | toda ficha | alto |
| **Relógio, instrução e botão diziam três coisas.** "Quebre a crosta, provar a partir de 8:00", "o que você percebe?" e "Seguir para a ficha", na mesma tela | a tela aos 4:00 | alta | toda ficha | médio |
| A hora da prova era a de abrir a tela, não a do primeiro gole, e o relatório a usava como se fosse | `minInicio`, gravado ao entrar | média | toda ficha com relógio | baixo |
| O cheiro do pó, o da crosta e o da quebra não tinham onde ficar: ou se perdiam, ou iam parar na primeira impressão | a ficha | média | toda prova | médio |
| Mandava embaralhar as xícaras já com água, a 93 °C: derrama e quebra a crosta antes da hora | a ordem da montagem | média | toda prova de quem prova sozinho | baixo |
| O app supunha que se soubesse quebrar a crosta, limpar, usar a colher e soltar o ar pelo nariz | lendo as telas como quem nunca fez | alta | a primeira prova de qualquer pessoa | médio |
| Depois de revelar, as frases ainda falavam em A e B, e era preciso lembrar qual era qual | o relatório | média | todo relatório | médio |
| Relógio ligado tarde só se zerava | a montagem | baixa | quem esquece de tocar | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **A revelação pergunta pelo que está escrito.** Na montagem, o app diz o que escrever em cada fundo: o código da torra ou a marca que se quiser. No fim, "Levante a xícara da esquerda. O que está escrito no fundo dela?", com as duas marcas | lê-se na xícara e toca-se no igual. Nada para lembrar, nada para traduzir, e acabou o sorteio de números |
| Embaixo de cada xícara desenhada aparece o que se leu, e a outra se completa. Dá para corrigir antes de confirmar e também depois, no relatório, que refaz a decisão e diz por quê | a confirmação é ver as duas xícaras como estão na mesa |
| "Não consigo identificar a xícara": as notas ficam guardadas pela posição, fora da análise, até alguém saber | torra que ninguém leu não se inventa |
| Marcas iguais, parecidas ("7" e "OCR 7") ou com o código da outra torra são recusadas; "966" e "996" pedem um traço embaixo | é ali que a troca começa |
| **Uma tela só, do pó à primeira prova**, conduzida pelo relógio: fragrância, infusão, quebra, aroma, primeira prova. Muda a instrução, o campo e o que o botão diz, sem trocar de tela | quem está com a colher na mão olha e sabe o que fazer, em qual xícara, quanto falta e o que vem depois |
| **Antes dos 8:00 a primeira prova não abre,** e o botão diz por quê. Cada xícara conta o que falta. "Provar antes dos 8:00" pergunta uma vez, abre e deixa registro | é a hora em que o café já não queima. A impressão que se escreve antes de provar não é impressão |
| Cheiro do pó, por cima da crosta, ao quebrar e o que sobe pelo nariz depois do gole: um campo de cada, por xícara, todos opcionais | são percepções diferentes, e a norma as pede separadas. No relatório, "Do pó ao frio" |
| O guia, a biblioteca e as notas só abrem depois da impressão das duas. "Nada me veio" é resposta, e fica escrita | a primeira impressão só existe uma vez |
| A etapa que muda não tira o campo de quem escreve: o que passou se recolhe quando se larga | o aviso não pode custar a anotação |
| "Quase fria", ao lado de "o que mudou ao esfriar", cada uma com o seu minuto | é o mesmo café em três momentos, nunca três provas |
| **"Como fazer?" em toda tela da prova:** como, por quê e o que observar, em frases de bancada, sem nome de sabor antes da hora | aprende-se fazendo. Quem já sabe não abre |
| "Acertar o relógio", de 30 em 30 s | a água não espera o dedo |
| **O nome depende do momento:** Esquerda e Direita na prova, o que está escrito na conferência, o código da torra depois | reconhecer, em vez de lembrar |
| A espera até os 8:00 vale também no triângulo e nos pares. Café coado e espresso não têm crosta nem hora marcada: cheira-se e prova-se | a regra é do cupping, não do app inteiro |

### O que é norma e o que é da casa

- **Da norma (SCA 102-2024):** cheirar o pó antes da água, cheirar a crosta sem mexer, quebrá-la entre 3 e 5 min, limpar, provar quando o café chega perto de 70 °C e voltar a ele pelo menos três vezes enquanto esfria.
- **Do app:** os 4:00 e os 8:00, que são marcas de bancada para essa receita e vêm do protocolo antigo; o teto de 14 minutos; "morna" e "quase fria", ditas por quem prova. Nenhuma temperatura é estimada na tela. Quem tem termômetro segue o termômetro.

### Antes e depois

| Medida | v2.36 | v2.37 |
|---|---|---|
| Resultado trocado de quem escreve o código na xícara e responde pela ordem | 1 em 2 sessões | nenhuma: não há mais número para traduzir |
| Primeira impressão antes dos 8:00 | a qualquer minuto, sem aviso | só por escolha, "Provar antes dos 8:00" ou "Seguir sem relógio", e fica no relatório |
| Lugar para os cheiros | nenhum | 4 por xícara, opcionais |
| Caminho mais curto até a decisão, sozinho, A/B, com relógio | 20 toques, 5 campos | 18 toques, 5 campos |
| Hora da prova | quando a tela abriu | quando se escreveu a primeira impressão |
| Processador, em quatro medidas: abrir o app · Histórico com 48 sessões · relatório | 115 a 121 · 34 a 36 · 60 a 64 ms | 122 a 130 · 36 a 41 · 61 a 63 ms |
| Tamanho da página · comprimida | 917 · 303 KB | 990 · 328 KB |

### Revisão

| Defeito | De onde veio |
|---|---|
| ligar o relógio depois de já ter provado sem ele gravava o primeiro gole numa hora inventada; servir a água de novo, também | desta rodada; achado relendo o código. A hora passou a ficar em branco |
| no triângulo e nos pares, com outra pessoa montando que esquecesse o relógio, a pergunta aparecia no primeiro minuto | desta rodada; achado ao corrigir um roteiro. Agora quem prova diz antes se a água já foi servida, e há quanto tempo |
| no computador, o aviso que some sozinho cobria o relógio | de antes; só passou a importar quando o relógio virou guia |
| deitado, com letra grande, a barra do botão se soltava por um instante | desta rodada; falhou uma vez em três. A barra era medida com todos os botões à vista |
| com letra a 200 %, "Falta a impressão da direita" ficava embaixo da dobra | desta rodada; visto em foto |
| o cheiro escrito no último segundo de uma etapa esperava 0,4 s para ser gravado | desta rodada; agora grava na troca |
| a 320 px, "OCR 369" em duas linhas e "OCR 370" em uma: duas xícaras diferentes | desta rodada; visto em foto. A auditoria passou a comparar as duas |
| o que se escreveu de cada lado, espremido numa coluna de 11 letras | desta rodada; visto em foto. A auditoria passou a acusar |
| deitado, um aviso com dois botões tinha o texto cortado atrás deles | de antes, numa regra que só contava um botão; visto na foto da tela nova |
| no computador, com letra a 200 %, o critério da próxima batelada numa coluna de 14 letras | de antes; foi a regra nova que acusou. O rótulo sobe quando o texto não cabe ao lado |

### Decisões

- **O app não troca de tela sozinho.** Aos 8:00 ele avisa e abre os campos no lugar.
- **A espera tem saída.** "Provar antes dos 8:00" pergunta uma vez. Quem segue sem relógio não espera nada, e o relatório diz que não há hora.
- **Sozinho, no triângulo e nos pares, o fundo leva número,** e a tela diz por quê: no triângulo duas xícaras têm a mesma torra, e nos pares o código contaria a resposta antes do fim da série.
- **As duas opções da revelação ficam uma embaixo da outra.** Lado a lado, o botão da esquerda pareceria a xícara da esquerda.
- **Nenhuma sessão antiga é corrigida pelo app.** As que podem ter saído trocadas pedem conferência no Histórico: está certo, estava trocado, não sei dizer.
- **Nada disso decide.** Cheiro, minuto e etapa são descrição.

**Pensado e recusado:** uma tela para cada cheiro, que somaria sete toques; campos obrigatórios; calcular a temperatura pelo tempo; pedir as duas xícaras na revelação, porque a segunda se deduz e a tela já convida a conferir.

### Maturidade

Pelo critério do topo, a v2.36 estava com notas altas demais: os defeitos já existiam. "Antes" é a nota corrigida.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Prevenção de erros | 5 | 8 | o resultado podia sair trocado; falta a primeira sessão de verdade com a pergunta nova |
| Intuitividade | 5 | 7 | tela, relógio e botão se contradiziam em toda ficha; ninguém que nunca fez um cupping seguiu o app sozinho ainda |
| Usabilidade | 6 | 8 | o app esperava que se soubesse a hora e a técnica |
| Consistência | 7 | 8 | um nome para cada momento |
| Ergonomia | 7 | 8 | embaralha-se antes da água; falta a mesa, com a mão molhada |
| As outras 18 | 8 | 8 | sem mudança que as altere |

### Testes

- **Bateria inteira, três vezes** (86 roteiros). Na primeira, 55 acusações de umas 20 causas, todas corrigidas. Na segunda, 6 de 3 causas: um defeito antigo do app e dois roteiros. Na terceira, no arquivo final, 5 roteiros pararam pela mesma causa: tocavam a xícara sem responder à pergunta nova da água. Corrigidos, passam; o app não mudou entre uma coisa e outra, e os outros 81 já tinham passado nele.
- **Sem navegador, no arquivo final:** 671 conferências, 0 falhas (conclusão 56, descrição 48, hipótese 100, pares 182, régua 63, características 29, treino 57, variação 51, identificação 41, prova guiada 44). `decide_cmp`, 4.000 sessões: mesma decisão e mesma confiança da v2.36, com e sem o que a prova guiada grava.
- **Dois roteiros novos.** `identidade`: a segunda torra à esquerda e à direita, com notas de propósito diferentes, até o relatório, as exportações, o backup e a próxima batelada; marcas próprias, com zeros, letras e sinais; correção, recarga, quem não sabe, sessões antigas. `guiada`: 3:59, 4:00, 5:30, 7:59, 8:00, 8:01 e 12:00; a etapa que muda com alguém escrevendo ou com o aparelho virando; recarga, tela apagada, desvios, coado, som e vibração, dupla, triângulo e pares. Cada um tem o seu teste sem navegador.
- **Os dois rodam também contra a v2.36,** e acusam os defeitos do pedido: 9 verificações na troca das torras, 11 na prova sem hora.
- **13 telas e 21 estados novos** nas fotos e na auditoria (68 e 186 ao todo), olhados em 393×791, 768×1024, 320×640 e com letra a 200 %. Duas regras novas na auditoria: as duas xícaras da montagem escritas do mesmo jeito e texto espremido ao lado do rótulo.
- **64 defeitos plantados,** 21 nas regras e 43 nas telas. Da primeira vez, 57 foram acusados. Os 7 que passaram mostraram teste fraco: um cenário que nunca mostrava a frase conferida, um "não tem como voltar" que só olhava o botão, uma regra lida pelo nome e não pelo que faz. Hoje os 64 são acusados.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `relogio` `retomar` `toques390` `saidas` `acesso` `agenda` `digita` `guia` | entre a montagem e as notas há a bancada, e a água se serve nela | embaralha-se antes da água |
| os que provam no triângulo e nos pares | esperam os 8:00, tocam em "Provar antes dos 8:00" ou dizem que seguem sem relógio | a pergunta só abre na hora |
| `comparar` `decide_cmp` `regua` | as frases da versão velha passam por uma lista de 58 trocas de letra por código (`frases_v37.json`) antes de comparar; o resto continua igual, letra por letra | as frases dizem o código da torra |
| `relato` | conta também os cheiros, a hora do gole e os três momentos | dado novo na ficha |
| `ajuda390` `ajuda768` · `primeirouso` | duas ajudas a mais, uma para cada espera · 15 porquês, e não 14 | telas novas; entrou "Por que esperar os 8 minutos" |
| `primeira*` `deitado*` | o que tem de estar à vista na bancada e na revelação | telas novas |

### Limites e pendências

- **Ninguém fez um cupping com esta versão.** Os minutos foram percorridos com o relógio do teste, e as notas são simuladas.
- **O critério do pedido, alguém que nunca provou café seguir só o app até o fim, continua por fazer.** Li as telas nessa posição; não é a mesma coisa.
- Sessões antigas de quem provou sozinho podem ter saído trocadas. O app diz quais e pergunta; só quem estava na mesa sabe.
- Continuam: tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. A 371 × 372, a partir de 01/01/2027: a primeira prova guiada de verdade. Melhor ainda com alguém que nunca provou, sem ajuda.
2. O tempo por etapa da bancada: os minutos já são gravados, falta mostrar onde vão os 30.
3. Duas perguntas sobre o mesmo par de xícaras, sem servir tudo de novo.
4. Xícaras iguais escondidas no meio da prova, para medir quanto as notas variam.

---

## v2.36 · 27/12/2026

**Em uma frase:** a ideia de torra passa a ter um lugar antes da torra, uma resposta depois da prova e um caminho até a próxima batelada: escreve-se o que a mudança deve fazer, prova-se às cegas, e o relatório diz se veio, se foi sorte possível e o que falta.

O pedido era o ciclo inteiro: torra, prova, hipótese, mudança, nova torra, nova prova cega, confirmação ou revisão. O app já tinha as pontas. Faltava o que liga uma prova à outra.

### Problemas encontrados na v2.35

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| **Cada prova começava do zero.** A previsão era conferida só na própria sessão: três provas da mesma ideia eram três respostas soltas, e nada dizia se já bastavam | relatório: "Previsto: 2 de 2", por sessão. Histórico: a mesma conta, uma linha por sessão | alta | toda ideia testada mais de uma vez | alto |
| **A ideia não tinha onde ficar antes da torra.** Travar pede os dois códigos, e marcar para outro dia pede o dia. Sem B, sair jogava fora o que se escreveu | a tela: "Descartar a configuração?". Quem escrevia, escrevia depois de torrar | alta | toda batelada planejada | médio |
| Amargor e secura não se podiam esperar: a previsão só tinha os seis eixos | a configuração. São os dois de que mais se fala quando a torra passa do ponto | alta | quase toda ideia sobre o fim da torra | médio |
| Não havia lugar para o porquê, nem para "se der certo, faço isto; se não der, aquilo" | a configuração | média | toda ideia de torra | baixo |
| **Do relatório à próxima torra, a ideia se perdia.** Sem preferência clara, "Criar próximo A/B" abria sem a mudança e sem a previsão | tocando no botão | alta | toda prova que pede repetição | médio |
| A prova em pares não conversava com a ficha: a mesma pergunta, duas respostas em dois lugares | os dois relatórios | média | quem confirma em pares | médio |
| Objetivo que termina em ponto saía com dois no critério da próxima prova | "sem amargor no fim.. Preferência" | baixa | objetivo escrito como frase | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **"Sua hipótese"**, no lugar da previsão: oito coisas que se podem esperar (os seis eixos, amargor e secura), menos, igual ou mais, e por quê. Embaixo, o que conta contra, dito antes da prova | só é teste se puder dar errado. Ler antes o que a derruba evita mudar de ideia depois |
| **"Guardar até a torra"**: a configuração espera na tela inicial, sem dia e sem o código que falta. Os arquivos soltos depois entram no lado vazio | é antes de torrar que a ideia existe. O app sabe se ela foi escrita antes da torra de B ou só antes da prova, e diz |
| **O veredito**, no alto do relatório e em "Sua hipótese": sustentada, em parte, contradita, inconclusiva ou necessita de repetição, com o porquê e o que fazer. Embaixo, o que se esperava contra o que apareceu | são os cinco nomes do pedido, tirados de regras escritas, nunca de uma nota |
| **As provas da mesma hipótese se somam**, em qualquer ordem, também as em pares, que valem no lugar das fichas da mesma batelada de B | uma prova só acerta a direção por sorte em cerca de 1 em 3 vezes. É a soma que diz alguma coisa |
| Mudou o que se espera? É outra hipótese, e a conta recomeça. A tela avisa e tem volta | a prova que sugeriu a mudança não pode contar a favor dela |
| **"Torrar B de novo"**, ao lado do veredito que pede outra batelada: um toque guarda a próxima prova, com o controle, a mudança e a hipótese, à espera da torra. "Criar próximo A/B" leva ao mesmo lugar | era onde o ciclo se partia |
| **"Suas hipóteses"**, no Histórico: uma por bloco, com a mudança de torra, o veredito, o que falta e as provas. A busca as encontra | é o caderno do que já se aprendeu sobre o torrador |
| Resumo, nota .md, CSV, JSON e CSV do Histórico levam a hipótese e o veredito | o que se aprende tem de sair do aparelho |

### A conta

- **Uma prova** diz a direção de cada atributo: B − A, pela média das fichas, com o corte de 1 ponto de sempre. Amargor e secura saem dos sinais, das palavras anotadas e do retrogosto. "Chocolate amargo" é sabor, não amargor.
- **Firme** é o atributo sem nenhuma prova contrária e com provas a favor em número que a sorte não explica: a tabela do triângulo (acaso de 1 em 3, α 0,05): 3 de 3, 4 de 5, 5 de 7. Uma série em pares confirmada já firma.
- **Sustentada** pede tudo o que se esperava firme, mais de uma batelada de B e uma mudança só na torra. Com duas mudanças, ou com uma diferença que o `.alog` mostra e ninguém escreveu, é no máximo "em parte".
- **A sorte, simulada com a própria função do app:** sem efeito nenhum e olhando depois de cada prova, até oito, a hipótese chega a "sustentada" em 5 a 9 % das vezes, conforme quem prova varie de 0,7 a 1,5 ponto. Com um efeito de 3 pontos, chega em 95 % das vezes em até cinco provas.
- **"Igual" não cai com uma prova.** A sorte sozinha muda uma nota em 1 ponto ou mais em 62 a 82 % das provas (simulado). Só cai se mudar sempre para o mesmo lado.
- **Uma prova ao contrário já se chama contradita; uma a favor não se chama sustentada.** Simulado: se a mudança valesse 3 pontos, uma prova sairia ao contrário em 0 a 5 % das vezes; a favor, sem efeito nenhum, sai em 31 a 41 %. Mas com um efeito de 1 ponto o contrário ainda sai em 8 a 25 %, e por isso o texto manda provar de novo antes de abandonar a ideia.
- **Nada disso entra na decisão nem na confiança.** `decide_cmp` com 4.000 sessões: igual à v2.35.

### Antes e depois

| Medida | v2.35 | v2.36 |
|---|---|---|
| Do veredito à próxima prova guardada, com a mudança e o que se espera | não havia onde guardar sem o código de B e sem o dia; a mudança se escrevia de novo | 1 toque |
| O que se pode esperar de B | 6 atributos | 8, com o porquê |
| Provas que o app soma para responder | 1 | todas as da mesma ideia |
| Ideia escrita antes da torra | perdia-se ao sair | espera na tela inicial, e o relatório diz que foi antes |
| Caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | igual |
| Processador: abrir o app · Histórico com 48 e com 200 sessões | 107 · 35 · 49 ms | 115 · 41 · 60 ms |
| Processador: escolha na configuração · relatório | 18 · 61 ms | 20 · 65 ms, dentro da faixa entre voltas |
| Tamanho da página · comprimida | 873 · 289 KB | 917 · 303 KB |

### Revisão

| Defeito | De onde veio |
|---|---|
| **o veredito pedia outra torra, e nenhum botão levava a ela** | desta rodada; achado percorrendo o ciclo inteiro como quem usa. Cada tela estava certa sozinha |
| a tabela "o que se esperava × o que apareceu" virava uma pilha sem rótulos com a letra a 200 % | desta rodada; visto em foto. A auditoria não acusava, e agora acusa |
| "Parcialmente sustentada" com uma prova só, que soa mais forte que "Necessita de repetição" | da primeira versão das regras. Sustentar, inteira ou em parte, passou a pedir repetição |
| um "igual" derrubado por uma prova | da primeira versão das regras; a simulação mostrou que a sorte faz isso quase sempre |
| o app inteiro em branco, por um nome de função repetido, e o verificador dizendo que estava tudo certo | desta rodada. `desenho.js` agora lê cada script como o navegador leria |
| o selo "esta prova" esticado numa barra da largura da tela; a segunda linha de uma célula embaixo do ícone; os parágrafos do veredito colados; 96 letras numa linha no computador | desta rodada; vistos em foto |
| a linha da sessão no Histórico contava só os seis eixos, e o relatório, também o amargor | desta rodada; achado comparando as duas telas |
| sessão sem ficha com hipótese: o relatório não dizia nada | desta rodada; achado contando de novo 48 sessões geradas |
| "(−0,5)" partido no meio da tabela, de 300 a 320 px e com a letra a 125 e a 150 % | desta rodada; bateria. Abaixo de 19rem, cada atributo virou um bloco |
| do relatório de uma prova para o de outra, a volta levava ao início; e, saindo da hipótese, ao topo do Histórico | desta rodada; achado ao corrigir o seguinte |
| todas as provas escritas com a dobra fechada: Histórico de 31 para 43 ms | desta rodada; bateria. Agora só quando abre, como os meses |
| ajuda da configuração com cinco frases, 36 px além da janela | desta rodada; bateria |
| a lista de hipóteses custava o quadrado das sessões: 600 ms com 300 no computador, e bem mais no celular | desta rodada; achado relendo o código. Agora é uma passada só, com um índice da biblioteca, e o teste conta leituras, não tempo |
| uma data que não existe, num arquivo estragado, derrubava a exportação JSON da sessão | desta rodada; mesma releitura |
| botão do termo de duas letras com 37 px de largura; aspas retas na linha da dobra enquanto se digita | de antes; achados pelos toques ao acaso |
| o nome do diagnóstico passava 16 px da borda, a 320 px com a letra a 200 % | de antes: a v2.35 falhava nas mesmas 12 telas. Uma linha de estilo |

### Decisões

- **O veredito fica fora da decisão, da confiança e da conclusão gravada.** Ele acompanha cada prova nova; a conclusão é daquela sessão.
- **O que se espera não aparece na prova, no início nem no plano lido.** Quem vai provar pode estar olhando.
- **Batelada nova, código em branco.** Repetir o código antigo contaria como a mesma batelada. Para provar de novo a mesma, há "Repetir A/B".
- **A configuração sem dia mora à parte das marcadas** (`semDia`), porque a v2.35 leria a falta do dia como a prova mais atrasada de todas.
- **A previsão das sessões antigas vale como hipótese,** com o nome da própria sessão: nada se perde, e nada se soma sem que alguém tenha dito que é a mesma ideia.
- **Os textos dizem para quem vale:** quem provou, este torrador, estes cafés.

**Pensado e recusado:** uma chance em porcentagem ("73 % sustentada"), que ninguém saberia conferir; o app sugerir hipóteses a partir dos `.alog`, porque a ideia tem de ser de quem torra, e "Torra × xícara" já mostra as associações; mudar a decisão pelo veredito; pôr a hipótese na tela inicial.

### Maturidade

As 23 notas são as da v2.35. A hipótese liga caminhos que existiam e não muda os que se usam todo dia. A Intuitividade continua 7, a mais baixa: ninguém de fora escreveu uma hipótese aqui ainda.

### Testes

- **Bateria inteira, duas vezes** (84 roteiros). Na primeira, 20 acusações de seis causas, todas corrigidas. Na segunda, uma, que era do teste.
- **Depois da segunda** vieram quatro correções pequenas: a lista de hipóteses numa passada só, o índice da biblioteca, a data que não existe e a conta que a configuração mostra. As respostas saíram iguais em 248 sessões e 387 palavras, e os dez roteiros que elas tocam rodaram no arquivo final. A bateria inteira não foi repetida nele.
- **Sem navegador, no arquivo final:** conclusão 56, descrição 48, hipótese 100, pares 182, régua 63, características 29, treino 57, variação 51. `decide_cmp`, 4.000 sessões: mesma decisão e mesma confiança da v2.35, com e sem hipótese.

- **Roteiro novo,** `hipotese`: escrever, guardar até a torra, prova cega (as telas com e sem hipótese, iguais letra por letra), veredito, ciclo, Histórico, contas refeitas à parte em sessões geradas, exportações, backup e ida e volta à v2.35. **Teste novo sem navegador,** `hipotese.js`, com 100 conferências.
- **20 estados novos** nas fotos e na auditoria (165 ao todo), e uma verificação nova: cabeçalho de tabela desfeito.
- **62 defeitos plantados,** 24 nas regras e 38 nas telas. Da primeira vez, 55 foram acusados. Os 7 que passaram mostraram onde o teste era fraco: um só olhava quem prova sozinho, outro não lia a linha inteira do CSV. Hoje os 62 são acusados. Ao reforçar um deles apareceu mais um defeito do app: duas hipóteses com o mesmo nome e expectativas diferentes viravam uma só na lista. Só um arquivo mexido à mão chega a isso.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `pares` | depois de confirmar B, a próxima abre com o código de B em branco | batelada nova, código novo |
| `pares` | os toques dobrados têm a hora marcada | com o computador ocupado, o segundo chegava depois da trava e valia como toque de verdade |
| `configurar390` `configurar768` | o teste preenche B antes de "Travar" | a próxima da demonstração agora pede a batelada nova |
| `pares` | o limiar de cada plano, lido com o espaço que não quebra | o que se reescreve enquanto se digita passou a ter a tipografia do resto |
| `agenda` | o aviso de 4 s é lido na hora do toque | com o computador ocupado, o teste chegava depois de ele sumir |
| `ajuda390` `ajuda768` | 14 porquês, e não 13 | entrou "Por que escrever a hipótese antes" |
| `historico` | no papel, as provas das hipóteses se contam à parte das sessões | a mesma prova aparece nas duas listas |
| `preferencias` | mais pontos de leitura sorteados | dos três de antes, dois podiam cair numa parte fechada |
| `comparar` | a linha "previsão: X de Y" do Histórico, só contra versões até a v2.35 | passou a contar amargor e secura |

### Limites e pendências

- **O ciclo só foi percorrido com sessões simuladas.** Falta a primeira hipótese de verdade, escrita antes de uma torra.
- As regras do veredito são do app, não de uma norma. O corte de 1 ponto é o de sempre; quanto quem prova varia, só as notas dos pares medem.
- Com muita coisa esperada, é mais fácil uma delas vir por sorte. O app avisa a partir de quatro, e não corrige a conta.
- Continuam: ninguém provou a 371 nem a 372; tudo medido no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. A primeira hipótese de verdade: a 371 × 372, a partir de 01/01/2027.
2. Duas perguntas sobre o mesmo par de xícaras, sem servir tudo de novo.
3. O tempo por etapa da bancada, para saber onde vão os 30 minutos.
4. Xícaras iguais escondidas no meio da prova, para medir quanto as notas variam sem depender dos pares.

---

## v2.35 · 26/12/2026

**Em uma frase:** o app passa a caber no dia e no olho de quem usa: a prova espera pronta até o dia certo, o plano é lido em frases antes de travar, o relatório e o Treino usam a largura do computador, e a cor, a letra e o aviso do relógio são de cada um.

O pedido falava de computador, personalização e tempo. Eram as três coisas menos trabalhadas até aqui: 34 rodadas mediram o celular e o tablet, a tela só existia escura, e o app não sabia o que era amanhã.

### Problemas encontrados na v2.34

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| **Prova para outro dia não tinha onde esperar.** Só existia um rascunho, e sair da configuração jogava fora o que se preencheu | a tela: "Descartar a configuração?". A próxima prova de verdade é a 371 × 372, com sete dias de descanso, em 01/01/2027 | alta | toda prova que respeita o descanso | médio |
| O descanso diferente das duas torras só aparecia depois de provar, em "Outras explicações" | o relatório | alta | toda A/B de lotes de dias diferentes | baixo |
| Nada lia de volta o que ia ser travado: o que se escreveu ficava espalhado por uma página de 2.700 a 6.600 px, e o plano não muda depois | a configuração a 1366×768, com os dois `.alog` | média | toda prova | médio |
| **No computador, o relatório era uma pilha de dobras da largura da tela.** Para comparar duas partes, abrir uma, rolar, fechar, voltar | 1366×768: 2.051 px com tudo fechado e 13.315 px com tudo aberto, sem índice | alta | todo relatório no computador | médio |
| No Treino, linhas e um botão de 1.152 px de largura | a 1366×768 | média | todo treino no computador | baixo |
| Só havia a tela escura, uma letra e um jeito de o relógio chamar | a tela. Numa mesa clara, à luz do dia, a tela escura reflete; numa casa com gente dormindo, o bipe incomoda | média | todo uso | médio |
| Arquivo arrastado para cima da página abria como texto em outra aba, e o app não fazia nada | tentando; é o gesto natural de quem está no computador com a pasta dos `.alog` aberta | média | trazer arquivos no computador | baixo |
| Em "Quanto os dados sustentam", a frase podia começar por dois-pontos | o relatório: o começo já dito no alto era cortado antes da pontuação | baixa | alguns relatórios | baixo |
| O anel de foco era cortado pelo botão seguinte, onde os botões quase se tocam | fotografando com o teclado; a verificação nova acusou seis paradas ou mais | média | quem usa teclado | baixo |
| "18 xícaras" e "165 g" a 5 px um do outro na tabela de planos; "5 de / 24 acertos" partido em duas linhas | a 320 px: 5 estados e, na conta partida, 5 telas de 55 e 31 estados de 145 | baixa | celular pequeno, letra grande | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **Provas marcadas.** "Marcar para outro dia", em "Confira o plano": duas semanas à vista, cada dia com o descanso que as torras terão. A configuração espera inteira na tela inicial e, no dia, é ela a ação principal: "Provar hoje: OCR 371 × OCR 372" | o descanso é a variável que se controla só escolhendo o dia. Escolher vendo o número evita a conta de cabeça |
| O dia que dá **o mesmo descanso da última prova** já vem marcado, quando há um | é a referência que a pessoa já tem. O app não diz quantos dias são bons: isso ninguém aqui mediu |
| Se as duas torras terão descansos diferentes, a tela diz isso antes, na escolha do dia e no plano | depois da prova já não há o que fazer |
| **"Confira o plano":** o que vai ser travado, lido de volta em frases, com as palavras de quem preencheu: quem prova, como, quanto leva, o objetivo, o que mudou e o descanso. No computador fica ao lado, à vista; no celular, antes do botão | conferir uma frase é mais fácil que conferir trinta campos. É a parte de conversa da interface: o app repete o que entendeu antes de começar |
| O início em pares diz "a de hoje já foi" | uma mesa por dia é a regra, e era preciso lembrar |
| **Relatório em duas colunas** onde cabe: a lista dos detalhes à esquerda, sempre à vista, e a parte escolhida ao lado, já aberta na que mais diz | a lista mostra tudo o que existe, e trocar de parte é um clique, sem rolar |
| Treino em duas colunas, na mesma ordem do celular | uma linha de 1.152 px não se lê |
| **Tema claro:** o papel da ficha. A passa a ser o café e B, o cobre escuro, porque as cores claras da marca sumiriam no papel | mesa clara, luz do dia |
| **Preferências:** cor (escura, clara, igual ao aparelho), letra (até 25 % maior que a do aparelho) e como o relógio chama (som, vibração, só na tela) | o padrão é o de sempre: ninguém precisa escolher nada |
| Ficam à parte das sessões e do backup | são do aparelho e do lugar, não da prova: o backup do celular não muda a tela do computador |
| Soltar os `.alog`, o registro do painel ou o backup em cima da página, onde eles cabem. No meio da prova, nunca | é o caminho do computador. Cada arquivo acha o seu lado, como já fazia pelo botão |
| Conta ("5 de 24"), dia e mês ("23 dez") não se partem entre linhas; anel de foco inteiro; colunas de custo com folga | a leitura corre |

### A conta

- **Descanso:** dias de calendário entre a data do `.alog` e a da prova, não de 24 em 24 horas. A idade que alguém digitou vale mais que a conta, e aparece como foi escrita.
- **O dia que já vem marcado:** só quando as duas torras da última prova tinham o mesmo descanso, e as duas de agora também têm.
- **Nada disso entra na decisão nem na confiança.** `decide_cmp` com 4.000 sessões: igual à v2.34.

### Antes e depois

| Medida | v2.34 | v2.35 |
|---|---|---|
| Relatório no computador (1366×768), para ler uma parte | achar a dobra numa página de 2.051 px, que vai a 13.315 px com tudo aberto | um clique na lista, sempre à vista; com uma parte por vez, a página fica entre 2.010 e 5.166 px |
| Treino no computador | 2.222 px de altura, linhas de 1.152 px | 1.274 px, linhas de 544 px |
| Deixar pronta a prova de outro dia | perdia-se ao sair da configuração | espera na tela inicial; no dia, do início à mesa, 6 toques e nenhum campo |
| Saber o descanso de cada torra no dia da prova | conta de cabeça | escrito em cada um dos 14 dias |
| Caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| Celular (390×844), altura do início · da configuração com A e B | 998 · 1.989 px | 1.110 · 2.281 px: é o custo do botão "Preferências" e do plano lido antes de travar |
| Menor contraste de texto | 4,5:1 | 4,5:1, nos dois temas |
| Processador: abrir o app · escolha na configuração · Histórico com 48 sessões · relatório | 170 · 28 · 58 · 103 ms | 176 · 30 · 58 · 106 ms |
| Tamanho da página · comprimida | 836 · 276 KB | 873 · 289 KB |

### Revisão

| Defeito | De onde veio |
|---|---|
| no computador, o fim do lembrete de bancada ficava abaixo da janela: o plano novo, em cima dele, fez a coluna mais alta que a tela | desta rodada; visto na foto de 1366×768. A coluna agora sobe com a página até o fim dela aparecer |
| o rodapé da tela inicial passava da borda com a letra ampliada, de 600 a 932 px | desta rodada, ao receber "Preferências"; achado pela bateria. Decidia pela largura do aparelho, e a regra do projeto é o espaço medido em letras |
| virar o tablet no relatório perdia o lugar: 3 de 17 pontos saindo de em pé, 9 de 18 saindo de deitado | desta rodada; achado pela bateria. O título da dobra não existe na tela larga, e era ele a marca do lugar; deitado, a marca escolhida era a lista ao lado, e não a parte que se lia |
| "5 de 24 acertos", tudo colado, não cabia na linha do Histórico com a letra a 200 % | desta rodada; achado pela bateria. A conta fica junta, e o nome dela pode descer |
| a ajuda da configuração passou de quatro frases e ficou 24 px mais alta que a janela do celular | desta rodada, que pôs nela uma frase sobre marcar outro dia; achado pela bateria. A frase saiu: a ajuda do início já diz |
| no mapa do triângulo, "controle" e "variante" a 2 px um do outro, a 344 e 360 px com a letra a 200 % | já existia; achado pela verificação nova de texto encostado no do bloco ao lado |
| "por dia, em 1 dia" no plano em pares de um dia só | desta rodada; visto na releitura do código |
| no mesmo rodapé, depois de corrigido, o texto em quatro linhas estreitas de 560 a 616 px | da correção; visto medindo largura por largura. Passou a uma linha só a partir de 40rem |

### Decisões

- **O padrão não muda.** Quem não abrir as preferências vê o app de sempre.
- **O app não recomenda descanso.** Mostra os dias que as torras terão e os da última prova. Quantos dias são bons é pergunta para as suas provas responderem.
- **O app não avisa no dia,** e a janela diz isso: não há servidor, e uma promessa de aviso que falha é pior que nenhuma.
- **Prova marcada é configuração, não sessão.** Nada é sorteado antes do dia. Ao travar, ela sai da lista, e um backup antigo não a traz de volta.
- **A previsão fica fora de "Confira o plano":** quem vai provar pode estar olhando.
- **A lista do relatório é só de tela larga.** No celular, no papel e com a letra a 150 % no tablet, são dobras como antes.

**Pensado e recusado:** atalhos de teclado (o Tab já faz tudo, e atalho escondido ninguém descobre); centralizar as telas de uma tarefa só no computador; linha do tempo das torras; engrenagem na barra do topo (a barra é da prova); arquivo de calendário (`.ics`), que fica como ideia. E uma correção: no alto do relatório largo, onde a primeira coluna já acabou, trocar a letra desloca o que se lê em até 62 px, com a volta exata. Dava para zerar, mexendo na função que segura o lugar em todas as telas; duas linhas não pagam esse risco.

### Maturidade

Pelo critério do topo, cinco notas 8 da v2.34 estavam altas: os defeitos desta rodada já existiam lá. "Antes" é a nota corrigida.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Prevenção de erros | 6 | 8 | a configuração de outro dia não se perde, e o descanso desigual aparece antes da prova; falta viver um dia marcado |
| Arquitetura da informação | 7 | 8 | no computador, o relatório tem índice e uma parte por vez |
| Responsividade | 7 | 8 | relatório e Treino usam a largura do computador, em vez de esticar |
| Acessibilidade | 7 | 8 | anel de foco inteiro, tema claro medido, letra maior sem mexer no aparelho; falta leitor de tela de verdade |
| Espaçamento | 7 | 8 | colunas de custo com folga, conta que não se parte |
| Intuitividade | 7 | 7 | ninguém de fora usou o app ainda, e é isso que esta nota mede |
| As outras 17 | 8 | 8 | sem mudança que as altere |

### Testes

**A bateria inteira** (83 roteiros, com a v2.34, que está no ar, como base de `comparar` e `atualizar`) rodou duas vezes, numa cópia. Na primeira, em 18 min, 79 acusações, de sete causas: cinco desta rodada (rodapé com a letra ampliada, lugar perdido ao virar o tablet no relatório, "5 de 24 acertos" colado demais, ajuda da configuração mais comprida que a janela, a ordem do Tab na ajuda, que ganhou "Preferências") e duas do próprio teste. Corrigidas, a segunda, em 26 min com o computador dividido com outra sessão, deixou duas: a janela de arquivos não abriu em 20 s em `configurar390` e `configurar768`. Repetidos sozinhos, passaram quatro de quatro, em 21 s contra 176 s; com o processador 15 vezes mais lento, a janela abre em 0,6 a 4,7 s nas duas versões. Era o computador sem fôlego, não o app.

**Sem navegador, no arquivo final:** `desenho.js` sem desvio, agora nos dois temas; `regua.js` 63 de 63; `treino.js` 57 de 57; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.34.

- **Roteiros novos:** `agenda`, `preferencias`, `lista` e `soltar`, mais o tema claro no celular, no computador e nos estados raros (`claro390`, `claro1366`, `estadosclaro`).
- **Verificações novas na auditoria,** que valem para as 55 telas e os 145 estados: contraste medido no fundo em que o texto de fato aparece, anel de foco cortado pelo vizinho, texto encostado no do bloco ao lado, conta partida entre duas linhas.
- **30 defeitos plantados, um de cada vez, e cada um tem de ser acusado pelo roteiro que diz vigiá-lo.** Dois passaram na primeira vez, e um terceiro só parecia acusado; nos três, o furo era do teste. O plano mostrando o descanso de hoje em vez do dia marcado: ninguém reabria a prova antes do dia para ler a frase. O relógio tocando depois de se pedir silêncio: o teste ia do silêncio para o som, nunca de volta. Trocar a letra levando a página ao topo: a tela do teste só rolava 9 px, e a falha que aparecia vinha de "Funciona sem internet", que às vezes entra no rodapé depois da medida. Os três são acusados agora, pela verificação certa. Mais seis tons fracos plantados no tema claro, todos acusados.
- **"Target crashed" não era queda.** O limite de tempo do shell derruba o navegador antes do Python, e a falha sai com esse nome. Confirmado com uma página em branco que só esperava.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `ajuda390` `ajuda768` | uma parada a mais no Tab | o botão "Preferências" |
| `girar` | o relatório também a partir do tablet deitado, e a marca é a parte, não o título da dobra | na tela larga o título não aparece |
| `historico` | a data se lê com qualquer espaço | dia e mês agora vão presos |
| `macaco` e os dos pares | `monta` tira quem veio repetido da última sessão | sobrando gente, "Travar" recusa, e com razão |
| os estados | 145, no lugar de 128 | os da prova marcada, das preferências e do descanso diferente |

### Limites e pendências

- **Ninguém usou a prova marcada numa bancada ainda.** O primeiro dia de verdade é 01/01/2027.
- **O tema claro foi medido, não vivido.** O contraste passa na conta em todas as telas; ler à luz do dia, na mesa de cupping, falta conferir.
- As preferências valem por aparelho: escolher de novo no computador e no celular é o esperado.
- Soltar arquivos foi testado com arquivos do disco, no navegador do computador; no tablet, com dois aplicativos lado a lado, não.
- Continuam da v2.34: ninguém provou a 371 nem a 372; tudo medido no Edge; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. **A hipótese da próxima torra,** escrita antes e conferida depois da prova: sustentada, em parte, contrariada, inconclusiva ou a repetir. A prova marcada já guarda a configuração até o dia; a hipótese iria junto, escondida durante a prova.
2. A 371 × 372 em pares, marcada para 01/01/2027: é o primeiro uso da agenda.
3. Duas perguntas sobre o mesmo par de xícaras, sem servir tudo de novo.
4. O tempo por etapa da bancada, para saber onde vão os 30 minutos.

---

## v2.34 · 25/12/2026

**Em uma frase:** as duas torras passam a ser medidas do mesmo ponto, o gás que o `.alog` já não traz vem do registro do painel, a queda e a volta do RoR aparecem desenhadas, e o Treino deixa de ser uma página para ler: pergunta, confere na hora e volta no que a pessoa troca.

A rodada começou pela 371 × 372, as duas torras mais novas, abertas na v2.33 como quem vai prová-las. O relatório dizia que a 372 tinha desenvolvido 56 s a mais. Não tinha.

### Problemas encontrados na v2.33

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| **O 1º crack de uma torra era comparado com o da outra sem olhar quem o marcou.** O Artisan marca sozinho, quando a BT passa de 205 °C; quem ouve e toca marca depois. Desenvolvimento, DTR, Maillard, RoR e o calor antes do 1º crack saem dessa hora | 370 × 371: "desenvolvimento −6 s"; contado do mesmo ponto, +22 s. 371 × 372: +56 s, e são +28 s; RoR no 1º crack +5,7 °C/min, e é +0,5 | alta | 2 dos 32 pares de torras seguidas, e a próxima prova planejada é um deles | médio |
| "Gás não registrado", com o gás registrado em outro arquivo | os 10 `.alog` mais novos (OCR 363 a 372) trazem, no máximo, o valor inicial; o registro do painel de torra da 371 e o da 372 trazem dez ajustes cada um | alta | toda torra desde outubro de 2026 | médio |
| Nada falava da queda e da volta do RoR depois do 1º crack | o relatório; nos 33 arquivos, 9 voltam a subir 1 °C/min ou mais | média | toda A/B com os `.alog` | médio |
| O Treino era só leitura: três trios para montar, sem perguntar, sem conferir e sem lembrar | a tela | alta | todo treino | alto |
| A dúvida anotada numa prova ("entre mel e caramelo") não levava a nada depois | o relatório e o Treino | média | toda prova com dúvida | baixo |
| Trazer os arquivos das duas torras pedia escolher e aplicar duas vezes | a configuração | baixa | toda A/B com `.alog` | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **O 1º crack na mesma régua.** As duas marcadas pelo Artisan: vale o de sempre. As duas de ouvido: a hora ouvida. Uma de cada jeito: as duas contam de quando a BT passou pela mesma temperatura, e a tela diz isso. Sem ponto em comum, o que depende do 1º crack sai da comparação | uma marca comparada com a outra inventava diferença de torra. O número do arquivo continua à vista, embaixo do comparado |
| "automático" ou "marcado", na origem do 1º crack | são dois instantes diferentes, e quem lê precisa saber de qual se fala |
| **O registro do painel de torra** (`.md`) entra junto do `.alog`: gás, ar, rotação, peso verde e o 1º crack ouvido, cada ajuste na hora do relógio do Artisan | é onde esses dados estão desde outubro. Ele completa o `.alog` e nunca o substitui |
| Só entra se for **da mesma torra**: a hora da carga e a curva têm de bater. Se não bater, a tela diz qual arquivo e por quê | um registro trocado poria o gás de uma torra na outra, e nada acusaria |
| Até quatro arquivos numa escolha só | cada um acha o seu lado, pelo código ou pela data |
| **"RoR em volta do 1º crack":** as duas torras alinhadas nele, com um ponto em cada ajuste de gás, e uma frase por torra: "5,9 no 1º crack, cai a 3 em +0:44 e volta a 5,2 em +1:32" | o desenho mostra a forma, e a frase diz os números. Serve também a quem não vê o desenho |
| Repique do RoR e ET − BT no DROP entram nas diferenças de torra, em "Torra × xícara" e no Histórico entre sessões | são as duas perguntas do fim da torra: o calor voltou? quanto ainda havia? |
| **O Treino pergunta.** Dez exercícios às cegas, com o que há na cozinha: três copos, dizer o que estava em cada lugar, conferir | saber na hora se acertou melhora o acerto (Cain et al., 1998, *Chemical Senses*), e isso uma página para ler não dá |
| **"Para agora"** traz um exercício e o motivo: o que se errou, o que venceu, o que ficou em dúvida numa prova, o que ainda não se fez | a pessoa não precisa escolher por onde começar |
| **A volta espera** 1, 3, 7, 21 e 60 dias; quem erra volta amanhã. Só a primeira rodada do dia conta para isso | acertar de novo cinco minutos depois não mostra memória |
| **"Só palavras":** seis perguntas da biblioteca, sem preparar nada | treina o nome, e a tela diz que não treina o paladar: usar sempre o mesmo nome ajuda a aprender a que grupo um cheiro pertence (Vanek et al., 2020, *Cognition*), mas não a distinguir melhor um cheiro do outro (Cormiea et al., 2023, *Scientific Reports*) |
| O acerto vem com **o que a sorte daria** | 4 de 6 parece bom até se saber que a metade viria de graça |
| "Famílias que você já anotou", com as próprias palavras ou só com ajuda | mostra onde se tem olhado, e a tela diz que isso não é acerto |

### A conta

- **RoR:** a inclinação da BT em 30 s, com a mediana de três leituras. A mesma conta serve ao `.alog` e ao registro do painel.
- **Repique:** depois do 1º crack, o quanto o RoR torna a subir desde o ponto mais baixo. Abaixo de 1 °C/min é tremor da curva: nos 33 arquivos, os que não voltam ficam até 0,7, e os que voltam começam em 1,0.
- **Juntar o registro:** a hora da carga até 10 min da do `.alog` (entre duas torras seguidas do mesmo dia passam 21 min ou mais), a BT com o mesmo ponto mais baixo, e a mesma diferença de relógio em dois pontos da curva.
- **Treino:** três copos, seis ordens possíveis; embaralhar sem provar acerta em média um. O próximo intervalo só cresce quando se acerta depois do intervalo combinado.
- **Nada disso entra na decisão nem na confiança.** Sessão antiga abre com a mesma conclusão.

### Antes e depois

| Medida | v2.33 | v2.34 |
|---|---|---|
| 371 × 372, desenvolvimento · DTR · RoR no 1º crack | +56 s · +6,8 p.p. · +5,7 °C/min | só com os `.alog`: +28 s · +3,1 p.p. · +0,5. Com os registros, pelo 1º crack ouvido: +38,9 s · +4,7 p.p. · +1,2 |
| 370 × 371, desenvolvimento | −6 s | +22 s |
| ajustes de gás da 371 e da 372 no relatório | nenhum | dez em cada uma, com a hora e a fase |
| queda e volta do RoR | nada | desenhadas e ditas numa frase |
| trazer os arquivos das duas torras | duas escolhas de arquivo e quatro toques | uma escolha, de até quatro arquivos, e três toques |
| treino | leitura | exercício a 2 toques do início; acertou tudo, mais 2; trocou dois, mais 3; seis palavras, 12 |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| abrir o app · Histórico · relatório · cada letra de um termo, no processador | 151 · 54 · 89 · 9,2 ms | 163 · 47 · 95 · 9,2 ms |
| tamanho da página · comprimida | 776.618 · 256.612 bytes | 836.145 · 276.443 bytes |

### Revisão

| Defeito | De onde veio |
|---|---|
| "sem repique" de um lado, "+2,2" do outro, e a diferença escrita "+2,1": a conta usava um número que a tabela não mostrava | desta rodada; visto ao listar o que mudou contra a v2.33. Agora os 496 pares dos 32 arquivos marcados pelo Artisan têm de fechar a conta |
| com o gás lido só no registro do painel, a recomendação mandava repetir "os mesmos passos do .alog dele", onde não há nenhum | desta rodada; visto na releitura do código. Agora cada frase diz de que arquivo se leu, e sem registro o texto é o de sempre |
| curva ou registro estragado dentro de um backup entrava como veio | desta rodada; agora só aquela importação fica de fora, com o aviso de sempre |
| a tabela da torra rolava para o lado entre 576 e 591 px de largura: "automático" é mais comprido que "marcado" | desta rodada; achado pela bateria |
| no celular deitado com a barra do navegador à vista, a terceira resposta do Treino e o fim do botão "Para agora" ficavam fora da tela | desta rodada; achado pela bateria |

### Decisões

- **Nenhum número do arquivo é trocado.** Muda o ponto de onde a comparação conta, e a tela diz qual.
- **A curva não julga.** Nem a queda nem o repique são chamados de defeito: "o que isso fez na xícara, só a prova diz".
- **O registro do painel é dado, não comando.** Nada dele é executado, e só entra o que o relatório usa.
- **Treino sem pontos, medalhas nem dias seguidos.** O que se mostra é quanto tempo depois ainda se acerta, e o que se troca pelo quê.
- **Frequência não é competência.** Anotar muito uma família não quer dizer acertá-la.
- **A dúvida só vira treino depois de revelar.** Antes disso, seria mostrar a ficha de um provador a outro.

**Pensado e recusado:** corrigir a marca do Artisan no próprio arquivo; tirar a média dos dois jeitos de marcar; nota de 0 a 100 para o treino; sugerir ajuste de gás a partir do repique (uma comparação não faz regra).

### Maturidade

As 23 notas são as da v2.33. O Treino saiu da leitura, mas ninguém o fez ainda com copos de verdade, e a Intuitividade continua 7, a mais baixa.

### Testes

**A bateria inteira** (76 roteiros, com a v2.33, que está no ar, como base de `comparar` e `atualizar`) rodou duas vezes, numa cópia. Na primeira, em 7 min, cinco acusações, de três defeitos de encaixe desta rodada: a tabela da torra rolando para o lado e, no celular deitado mais baixo, o botão "Para agora" e a terceira resposta do Treino cortados. Corrigidos, a segunda, em 8 min, passou com 0 falhas. O arquivo final só difere do testado num comentário do código.

**Sem navegador, no arquivo final:** `desenho.js` sem desvio; `regua.js` 63 de 63; `treino.js` 57 de 57; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.33.

- **`regua.js`** (novo) refaz à parte, nos 33 arquivos reais e nos registros do painel, a passagem pela temperatura, o RoR, a queda e a volta, o calor e a junção dos dois arquivos. O registro de outra torra, ou a mesma curva em outro dia, é recusado.
- **`treino.js`** (novo) confere quando cada exercício volta, quanto se acerta sem provar, de onde saem as perguntas e o que um backup estragado pode trazer.
- **`painel`** e **`treino`** (roteiros novos) usam as telas: quatro arquivos de uma vez, o registro que chega depois, a escolha errada; a rodada, a recarga no meio, o toque dobrado, o backup.
- **64 defeitos plantados** nos quatro. Um passou na primeira vez, o do gás, porque o `.alog` já trazia um valor inicial; agora acusa.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar` | contra versões até a v2.33, a curva, a linha do RoR, o repique, o calor no DROP e a origem "automático" saem antes de comparar; no Histórico, os blocos entre sessões se comparam pelos rótulos | é o que entrou; o que essas partes dizem, `regua.js` e `painel` conferem |
| as telas | 55, no lugar de 48; 128 estados raros, no lugar de 115 | as sete telas do Treino, e os estados do treino, do registro e da restauração |

### Limites e pendências

- **Ninguém provou a 371 nem a 372 ainda.** As notas das fotos e dos testes são simuladas; os dados de torra são os dos arquivos.
- **A marca de ouvido depende de quem ouve.** Com as duas de ouvido, a régua é o ouvido da mesma pessoa, e não um instrumento.
- **O repique é lido numa janela de 30 s.** Um pico mais curto que isso não aparece. O corte de 1 °C/min saiu dos 33 arquivos de um torrador só.
- **As referências do Treino são sugestões de cozinha,** não calibradas. Limão e vinagre de casa não são os de um painel.
- Importação feita até a v2.33 não tem a curva: o relatório pede para trazer o `.alog` de novo.
- Escolher vários arquivos de uma vez foi testado no navegador do computador, e não num Android ou iPhone de verdade.
- Continuam da v2.33: nenhuma bancada usou os pares; tudo medido no Edge; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. A 371 × 372 em pares, a partir de 01/01/2027, com o mesmo descanso: "Qual é a mais doce?" e, em outra série, "Qual é a mais limpa?". É a primeira prova com o gás e o repique das duas na mesma tela.
2. A hipótese da próxima torra escrita antes e conferida depois: sustentada, em parte, contrariada, inconclusiva ou a repetir.
3. Duas perguntas sobre o mesmo par de xícaras, sem servir tudo de novo.
4. A posição no dia, lida da hora dos arquivos: em 12 de 13 pares de torras seguidas no mesmo dia, a segunda recebeu mais calor.
5. Alguém que nunca viu o app fazer um exercício do Treino, sem explicação.

---

## v2.33 · 25/12/2026

**Em uma frase:** quem percebe "uma fruta" responde a duas ou três perguntas sobre ela e chega a um ou dois nomes; quem prova em pares passa a saber o quanto as próprias notas variam; e o retrogosto que começa bem e termina mal finalmente aparece.

A rodada parte do pedido de fazer do app um laboratório pessoal, com o guia em primeiro lugar, a prova em pares em segundo e a calibração de quem prova em terceiro. Usei o app inteiro como quem está na bancada, comparei com Cropster Cup, Tastify e Catador e consultei a literatura sobre dar nome a cheiros, repetir a própria nota e o que fica na boca depois do gole.

### Problemas encontrados na v2.32

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| O guia levava até a família e, dali, a uma lista de nomes. Quem sente "uma fruta" e não sabe qual não tinha o que responder, e "Nenhuma dessas" só levava a escrever | as 14 famílias: até 13 opções lidas, sem nenhuma pista do que as separa | alta | toda ficha de quem começa | alto |
| "Comparar duas" pedia dois nomes a quem não tinha nenhum | a tela, quase vazia | média | toda dúvida entre duas | baixo |
| "doce escuro" e "travou a boca", escritos na impressão livre, viravam termo solto, e a busca não os achava | as palavras do pedido, digitadas | média | comum | médio |
| Nos pares servem-se seis xícaras às cegas e só se guardava a escolha: nem o tamanho da diferença, nem quanto a mesma pessoa varia na mesma torra | o dado gravado | alta | toda mesa de pares | médio |
| O app inteiro lê 1 ponto como mudança, e nada dizia se 1 ponto cabe na variação de quem deu a nota | o corte Δ ≥ 1 em todo o relatório | alta | toda A/B | médio |
| O retrogosto perguntava se agrada "no todo". O café que começa agradável e termina ruim virava uma resposta do meio, sem dizer quando o ruim apareceu. Faltava "cinza" | a janela do retrogosto | alta | todo retrogosto anotado | médio |
| Em pares só se perguntava por um atributo. "Prefiro mesmo a B para coado?" não tinha prova | a configuração | média | toda A/B com escolha | médio |
| Não havia um texto para o cliente, e copiar da lista de descritores levaria junto o que está em dúvida e o que o app sugeriu | o relatório | média | toda torra que vai à venda | baixo |
| Nada dizia que um sabor já tinha aparecido na mesma torra em outra prova | o relatório | baixa | torra provada mais de uma vez | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **"Me ajude a identificar"**, na lista de grupos e na de nomes: uma pergunta por vez, sobre a comida e não sobre o café. "Essa fruta parece em que ponto?", "Se ela tivesse cor, qual seria?", "Lembra mais a polpa ou a casca?" | quem não sabe dizer "graviola" sabe dizer branca, cremosa e doce. São perguntas que se respondem com a boca |
| A próxima pergunta é **a que mais separa** o que ainda cabe, e nunca uma que quase não separa. Para em dois nomes. "Não sei" não tira ninguém | ordem fixa faz pergunta inútil e força um nome. Aqui, "Pode ser uma destas" é o mais longe que ele vai |
| **O que quase combina continua à mão**, com o que não bate escrito em cada um | uma resposta errada no caminho não some com o nome certo |
| **Comparar mostra só o que uma tem e a outra não** | o que é igual nas duas não ajuda a escolher |
| **"Descobrir o nome"** numa nota que ficou na família ou nas próprias palavras. Ela continua a mesma, e as palavras de antes ficam | o nome às vezes vem três goles depois |
| **Biblioteca:** 98 termos (entraram graviola, milho cozido, pamonha, brigadeiro e açúcar queimado), "O que observar" e "Para treinar" em cada um, busca pelo que a nota lembra ("doce escuro", "trava a boca") e "Descobrir por características", que faz as mesmas perguntas sem anotar | é onde se treina, com qualquer café ou alimento |
| **Nota de cada xícara nos pares**, de 0 a 10, opcional, só depois da escolha | mostra o tamanho da diferença. E, como cada mesa tem três xícaras às cegas de cada torra, mede quanto a pessoa varia, sem mais uma prova |
| **"Quanto as notas variam"**, no relatório dos pares, na A/B e no Histórico: "uma diferença de até 2,6 pontos cabe nessa variação" | é a pergunta "1 ponto na minha nota é diferença ou sou eu?". Com menos de duas mesas, o app diz que ainda não dá para medir |
| **Retrogosto em dois tempos:** "No começo" e "No fim", cada um agrada, tanto faz ou incomoda. Com o cronômetro correndo, tocar na sensação marca o segundo em que ela apareceu | o amargor que cresce depois de engolir é exatamente o que uma nota só apaga |
| **"Retrogosto que piora no fim"**, no Histórico | responde se isso acontece neste café ou em todos |
| **Preferência em pares:** "Qual você prefere para coado?", com a conta dos dois lados | antes de adotar uma torra, vale saber se a escolha se repete às cegas |
| Uma frase embaixo de cada pergunta diz **o que a resposta vai querer dizer**: intensidade, julgamento ou gosto | "mais doce", "mais limpa" e "prefiro" são respostas de tipos diferentes |
| **Descrição para o cliente**, editável, com "Copiar" e a origem de cada palavra | só leva o que a pessoa disse sozinha, sem dúvida e sem achar ruim |
| "também em 2 outras sessões desta torra", ao lado do descritor | o que volta vale mais do que o que apareceu uma vez |
| Quanto durou cada mesa e quantos dias de descanso as torras ganharam da primeira à última | os 20 min por mesa ainda são estimativa, e 5 dias de descanso a mais podem explicar parte da mudança |
| A busca do Histórico acha o que ficou na boca | "retrogosto secura" |

### A conta

- **Variação de quem prova.** Em cada mesa, três diferenças B − A do mesmo atributo. O desvio-padrão delas dentro da mesa, juntando as mesas (2 graus de liberdade por mesa), vezes o t de Student, dá até quanto uma diferença cabe. Precisa de duas mesas com notas; nunca diz menos de 1 ponto.
- **Preferência.** Binomial exata dos dois lados: 6 pares → 6, 9 → 8, 12 → 10, 18 → 14, 24 → 18, 30 → 21. Pede mais pares do que um atributo, porque qualquer das duas pode ganhar.
- **Nada disso entra na decisão nem na confiança.** Sessão antiga abre com a mesma conclusão.

**O que a pesquisa sustenta** (lida pelos resumos): ter opções à vista ajuda a dar nome a um cheiro e a lembrar dele (Frank et al., 2010, *Chemical Senses*); a cor que se associa a um cheiro se repete entre pessoas (Gilbert et al., 1996, *American Journal of Psychology*), com diferenças de uma cultura para outra (Levitan et al., 2014, *PLoS ONE*); alguns amargores crescem depois de engolir e caem devagar (Higgins et al., 2020, *Food Quality and Preference*); na limpeza da xícara, provadores concordam pouco entre si e muito consigo mesmos (Giacalone et al., 2020, *Journal of Sensory Studies*). Para o treino da próxima rodada: a resposta na hora melhora o acerto (Cain et al., 1998, *Chemical Senses*).

### Antes e depois

| Medida | v2.32 | v2.33 |
|---|---|---|
| "é uma fruta, não sei qual" | uma lista de até 13 nomes para ler e escolher | 2 a 3 perguntas em média e cerca de 2 nomes no fim (6 no pior caminho), com "não sei" e o que quase combina à mão |
| "1 ponto a mais é diferença ou variação minha?" | sem resposta | respondido a partir de duas mesas de pares com notas |
| retrogosto que começa bem e termina mal | "neutro" | "começa agradando e termina incomodando", com o segundo de cada sensação |
| uma mesa de pares, sozinho | 13 toques | os mesmos 13; com as notas, 2 a mais por par |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| palavras nas 47 telas, em 390×844 | 13.698 | 14.110 (+3 %) |
| biblioteca | 93 termos, 42 pares com o que os separa | 98 termos, 75 pares |
| abrir o app, no processador | 147 ms | 164 ms |
| Histórico · relatório · cada letra de um termo | 54 · 103 · 11,8 ms | 59 · 112 · 12,7 ms |
| tamanho da página · comprimida | 702.523 · 232.921 bytes | 776.618 · 256.623 bytes |

O guia não ficou mais curto: ficou possível de responder. Quem acerta tudo lê, na média, 9,2 opções até o nome, contra 7,4 na lista de antes. A conta é de simulação, com respostas perfeitas. Os tempos de processador são a média de duas medidas, com a ordem das versões trocada; a página ficou 10 % maior, e os tempos subiram perto disso.

### Revisão

| Defeito | De onde veio |
|---|---|
| no celular deitado, escolher a xícara rolava a página: a 800×304 a xícara escolhida saía cortada, e a segunda régua ficava embaixo da barra do sistema | desta rodada; achado pela bateria |
| dois "De onde vem" iguais no relatório, para quem usa leitor de tela | desta rodada; achado pela bateria |
| a janela do retrogosto passava 30 px do tablet em pé, e com a letra a 200 % sobrava um botão sozinho numa linha | desta rodada; visto na foto |
| "Mesa a mesa" rolava para o lado a 320 px | desta rodada |
| embaixo do título "Preferência não confirmada", a frase começava repetindo o título | desta rodada; visto na foto |
| a busca do Histórico não achava o retrogosto | já existia; o rótulo dizia "descritor" |

### Decisões

- **O guia fala da comida, não do café,** e continua sem saber da torra. As características são da referência ("graviola é branca, cremosa e doce"), e é a pessoa quem diz o que sente.
- **A nota nos pares vem depois da escolha e nunca antes,** para não virar a resposta. A do par anterior não reaparece.
- **A variação é da pessoa, no atributo perguntado.** Não é erro nem defeito, e o app não a transforma em pontuação.
- **O corte de 1 ponto fica.** O relatório avisa quando a diferença cabe na variação medida, e não troca a regra por um número tirado de poucas mesas.
- **Três goles não são três provas.** Os segundos viram mediana; começo e fim são uma resposta cada.
- **Preferência não é qualidade.** A tela diz que é de quem provou, neste preparo, e que para espresso é um palpite.
- **A descrição é sugestão** e acompanha a ficha até alguém a editar. Palavra que veio do guia ou da lista fica de fora, e a dobra diz por quê.

**Pensado e recusado:** uma prova só de calibração, com a mesma torra em dois códigos (quem monta sabe, e gasta uma bancada: as três xícaras iguais de cada mesa já respondem); marcos fixos de 5, 15 e 30 s no retrogosto (não achei padrão que os sustente, e pedem olho na tela); perguntas do guia em ordem fixa; pontos e medalhas; trocar o corte de 1 ponto pela variação da pessoa.

### Maturidade

As 23 notas são as da v2.32. O guia responde a mais gente, mas ninguém de fora o usou ainda, e a Intuitividade continua 7, a mais baixa.

### Testes

**A bateria inteira** (74 roteiros, 13 min, com a v2.32, que está no ar, como base de `comparar` e `atualizar`) rodou numa cópia, pouco antes do fim, e acusou nove:

- três eram o computador travado, com a página de teste passando de 30 s para abrir. Refeitos sozinhos, 115 de 115 estados raros em cada um;
- cinco eram o par já escolhido no celular deitado: a 800×304 a xícara escolhida saía cortada, e a segunda régua ficava embaixo da barra do sistema. O nono, dois "De onde vem" com o mesmo nome para quem usa leitor de tela.

**No código final,** depois de corrigir os dois: os 35 roteiros por onde eles passam, 0 falhas, entre eles as 48 telas em muitas larguras, a primeira tela em pé, deitado e com letra ampliada, os estados raros, o teclado, o alto contraste, o papel, `comparar` e `atualizar` contra a v2.32. Os outros 39 passaram na bateria e não foram refeitos: a diferença são duas regras de desenho da tela baixa e um rótulo. Sem navegador: `desenho.js` sem desvio; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.32.

- **`tracos.js`** responde às perguntas do guia como quem percebe cada um dos 98 termos, em todos os 302 caminhos: chega a ele sempre, e uma resposta trocada não o tira de vista.
- **`variacao.js`** refaz à parte a conta das notas dos pares: t de Student por integração, desvio das diferenças, limite.
- **`descricao.js`** confere o que pode e o que não pode ir para o cliente.
- **`pares`** ganhou as notas, a preferência e o dedo de verdade: escolher, dar nota, arrastar, rolar por cima, tocar duas vezes, em pé, deitado e no tablet. A conferência do toque dobrado passou com o defeito plantado na primeira vez, porque o segundo toque caía fora da régua; agora acusa.
- **A tela do par já escolhido** entrou no roteiro das telas, que são 48, e há 5 estados raros a mais.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar` | contra versões até a v2.32, as colunas novas do retrogosto e das características, a descrição para o cliente, "também em N sessões" e "Confirmar em pares" com a própria escolha saem antes de comparar | é o que entrou; quem confere o que dizem são `relato`, `pares` e `paresdados` |
| `termos` | 31 frutas no lugar de 30, e duas partes de "Tropicais" | entrou a graviola |
| primeira tela | com a xícara já escolhida, pede a xícara, as réguas e "Confirmar", e não mais o título e o relógio | a pergunta já foi respondida, e na tela baixa não cabe tudo |
| `ajuda390` `ajuda768` | o par antes e depois da escolha dividem a mesma ajuda | é a mesma tela |

### Limites e pendências

- **Nenhuma bancada usou nada disto.** Séries, notas e retrogostos dos testes são simulados. Os toques são de navegador, com o dedo emulado.
- **As características dos 98 termos são leitura minha** da comida de referência, sem painel que as confira. Se uma pergunta não faz sentido com a fruta na mão, ela está errada.
- **A variação sai de xícaras da mesma mesa,** com a mesma água e a mesma hora. De um dia para outro costuma ser maior, e o Histórico mostra as duas.
- "Diferença que cabe" vale para o atributo que se perguntou. Doçura não responde por acidez.
- **O Treino continua sendo só leitura:** não pergunta nem guarda.
- Os 20 min por mesa seguem sendo estimativa até a primeira mesa de verdade. O app já grava quanto cada uma dura.
- Continuam da v2.32: tudo medido no Edge; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. A série que falta: 369 × 370, "Qual é a mais doce?", 6 pares em dois dias, dando nota às xícaras. Mede de uma vez a doçura, a variação de quem prova e quanto dura uma mesa.
2. Treino que pergunta: as referências de casa às cegas, com resposta na hora, voltando no que a pessoa mais confunde. "Para treinar" e as perguntas do guia já são a base.
3. A hipótese da próxima torra escrita antes e conferida depois: sustentada, contrariada ou inconclusiva.
4. Mapa de evolução: o que se percebe sem ajuda, o que só com o guia, e se isso muda com os meses.
5. Queda e recuperação de RoR em volta do 1º crack, lidas dos `.alog`, em "O que a torra fez na xícara, entre sessões".
6. Alguém que nunca viu o app usar o guia, sem explicação.

---

## v2.32 · 25/12/2026

**Em uma frase:** quando já se sabe o que procurar ("B é mais doce?"), o app pergunta só isso, em pares às cegas, e diz em quantos a torra esperada venceu, em quais dias e o que a prova não responde.

A rodada parte de uma sessão real, a OCR 369 × 370: a 370 saiu mais doce, e faltava como confirmar sem gastar dezenas de xícaras. Três fontes: a nota escrita depois dela, os 31 `.alog` reais da pasta (OCR 340 a 370) e a literatura sobre testes de discriminação.

### Problemas encontrados na v2.31

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| "B é mais doce?" não tinha prova. A ficha é uma observação de bancada, e o triângulo pergunta outra coisa ("são diferentes?") | 12 tríades, 36 xícaras: 63 % de chance de concluir quando a diferença é clara, 7 % quando é fina | alta | toda vez que se quer confirmar | alto |
| O objetivo podia não dizer o que precisava melhorar ("Comparação prévia"), e o app não perguntava | a sessão real | média | objetivo vago | médio |
| O relatório não conferia o objetivo: "mais doçura" escrito, a nota de doçura na ficha, e nada ligando as duas coisas | a primeira tela do relatório | média | toda A/B | baixo |
| "Outras explicações" não olhava o calor que chega ao grão antes do 1º crack | na 369 × 370, a ET − BT foi 9,5 °C maior na segunda. Em 11 de 12 pares de torras seguidas no mesmo dia, a segunda teve mais | média | toda A/B com os dois `.alog` | baixo |
| A data da nota .md era a de Greenwich: a sessão das 22 h saía com o dia seguinte | leitura do código e uma sessão tarde da noite | baixa | prova à noite | baixo |
| "demonstração" partida ao meio no Histórico, no celular estreito com a letra a 200 % | 344 e 360 px | baixa | rara | baixo |
| "Corpo Corpo é peso", "Doce Doce é gosto": na janela da nota, a linha do que se confunde repetia a palavra | duas das 84 linhas, contadas nos 93 termos. O primeiro toque foi ao acaso, na última bateria | baixa | rara | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **Prova em pares**, uma quarta opção em "Como comparar". Em cada par, uma xícara de cada torra e uma pergunta: "Qual é a mais doce?" | com a pergunta certa, escolher entre duas é mais fácil do que achar a diferente entre três |
| **O atributo e a direção.** O app lê do objetivo o que ele já diz ("coado menos seco" → menos secura), mostra o que leu e deixa mudar. Nos pares é a pergunta do teste; na A/B é opcional, numa dobra | é uma pergunta a menos para quem já escreveu, e a pergunta que faltava para quem não escreveu |
| **A mesa:** três pares servidos juntos, para uma pessoa, com um relógio só. Uma por pessoa a cada dia, e a série espera na tela inicial | seis xícaras é o que se prova de 8 a 14 min sem uma atrapalhar a outra. É regra do app, não de norma |
| **Uma chance em faixa** em cada plano, da diferença fina à clara, na mesma régua do triângulo, com xícaras, café, dias e tempo | antes de provar ninguém sabe o tamanho da diferença. Um número só pareceria promessa |
| **A pergunta é sempre por "mais"**, também quando se quer menos | perguntar "qual é a menos amarga?" diria o que se espera |
| **O relatório diz** em quantos pares a torra esperada venceu, cada dia ao lado do total, e que só se perguntou por aquilo | o total sozinho esconde o dia que foi para o outro lado |
| **"O objetivo pede mais doçura: apareceu em B (+2)"**, na primeira tela da A/B | é a pergunta que a pessoa fez ao começar |
| **"Confirmar em pares"**, no relatório da A/B, com o mesmo par, o mesmo objetivo e o atributo já postos | só aparece quando há o que confirmar: some se a ficha mostrou o contrário, se A serviu melhor, se o preparo destoou ou se mudou mais de uma coisa na torra |
| **"Ou corpo?"**, no lugar de "Corpo", antes do que separa dois nomes, na janela da nota | é a dúvida de quem está provando, e a palavra não se repete |
| **"Calor antes do 1º crack"** em "Outras explicações": a ET − BT média dos 198 °C ao 1º crack em cada torra, e o que fazer | é explicação ao lado das outras, nunca causa. Sem a medida nos dois arquivos, não aparece |
| Depois de confirmar, a próxima batelada é **torrar B de novo, na mesma posição do dia** | a prova fala destas duas bateladas. Se foi a mudança que trouxe a doçura, só a repetição diz |

### A conta

Binomial exata de um lado, acaso 1/2, α 0,05, com o número de pares travado antes de provar. "Fina" é a diferença em que se acertam cerca de 3 em cada 4 pares (76 %); "clara", a que faz acertar 2 em cada 3 triângulos, e que nos pares dá 95 %.

| Prova | Xícaras | Conclui com | No palpite | Fina | Clara |
|---|---|---|---|---|---|
| 6 pares | 12 | 6 | 1,6 % | 19 % | 73 % |
| 9 pares | 18 | 8 | 2,0 % | 33 % | 93 % |
| 12 pares | 24 | 10 | 1,9 % | 42 % | 98 % |
| 24 pares | 48 | 17 | 3,2 % | 80 % | mais de 99 % |
| triângulo, 12 tríades | 36 | 8 | 1,9 % | 7 % | 63 % |
| triângulo, 24 tríades | 72 | 13 | 2,8 % | 15 % | 93 % |

As chances vêm de um modelo (Thurstone), e só valem se o atributo e a direção estiverem certos.

### Antes e depois

| Medida | v2.31 | v2.32 |
|---|---|---|
| confirmar "B é mais doce", com 36 xícaras | 12 tríades: de 7 a 63 % de chance | 18 pares: de 75 a mais de 99 % |
| uma mesa, sozinho | não havia | 13 toques; 20 min pela estimativa do app |
| do relatório da A/B até a prova travada | montar do zero | "Confirmar em pares", o plano e o lembrete de bancada |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| abrir o app, no processador | 149 ms | 167 ms |
| Histórico · relatório · cada letra de um termo | 51 · 100 · 12,4 ms | 50 · 95 · 12,0 ms |
| tamanho da página · comprimida | 636.429 · 214.087 bytes | 702.523 · 232.921 bytes |

A seção da v2.31 diz 16 toques no caminho mais curto. A conta deixava de fora os quatro do lembrete de bancada, que são obrigatórios, e somava um numa opção que já vem marcada. Contado de novo, dá 19 nas duas versões.

### Revisão

| Defeito | De onde veio |
|---|---|
| importar, trocar e remover o `.alog` pararam de funcionar: `data-alvo` passou a servir a duas coisas, e o clique lia a outra primeiro | desta rodada. Um estado raro acusou, por um erro no console; os outros testes punham o arquivo direto no campo, e a foto não mostra. `desenho.js` recusa agora dois nomes que brigam, e `configurar` abre a janela de arquivos tocando no botão |
| código dentro do atributo de um backup era executado na linha do Histórico | desta rodada; achado com um arquivo feito para isso |
| a A/B mandava confirmar em pares um atributo que a ficha tinha mostrado ao contrário | desta rodada |
| "Criar próxima prova em pares" chegava sem o que mudou na torra | desta rodada |
| no celular deitado com a barra do navegador à vista (800×304), a terceira linha do mapa e a dos fundos ficavam fora da tela | desta rodada; achado pela bateria |
| ali mesmo, com código comprido, a letra A ficava colada na xícara B | desta rodada; visto na foto, depois de corrigir o de cima |
| código comprido numa palavra só passava da borda do relatório a 320 px e com a letra a 200 % | desta rodada; visto na foto |
| o placar aparecia três vezes na primeira tela | desta rodada |

### Decisões

- **Uma moeda por par, sem equilibrar.** Metade para cada lado parece mais justo, mas quem reparte as respostas ao meio acertaria os 6 de 6 em 5 % das vezes, e não em 1,6 %.
- **O número de pares não muda depois de travado.** Não se para ao alcançar o limiar nem se somam pares a uma série fechada.
- **O total decide, e o dia pesa na confiança.** Uma pessoa só, um dia que foi para o outro lado, duas mesas da mesma pessoa no mesmo dia, mesa invalidada ou desvio: no máximo "indicativa". Provas da mesma pessoa se parecem, e somá-las como se fossem de pessoas diferentes daria certeza demais.
- **O contrário do esperado é observação forte, não conclusão:** o plano só testava um lado.
- **Não confirmar não é mostrar que são iguais.** O relatório diz até onde a diferença ainda poderia ir, pelo limite de 95 %.
- **Os pares não dizem qual agrada mais, e não adotam B.**
- **5 °C na ET − BT é regra do app,** tirada dos arquivos do próprio torrador: em torras seguidas do mesmo dia, as diferenças se separavam entre 4,6 e 8 °C. Só marca "atenção"; não entra na decisão.
- **Sessão antiga abre com a mesma decisão.** Nada foi acrescentado ao que ela guarda, e o atributo só é lido do objetivo em sessão nova.

**Pensado e recusado:** pares com a dupla em "Embaralhar sem olhar" (uma resposta sobre o fundo teria de servir a duas escolhas diferentes); mostrar o placar de cada dia ao fim dele (saber muda o jeito de provar no dia seguinte); recomendar um plano (quanto vale confirmar é de quem torra); semelhança em pares (a pergunta seria outra); medir a chance com um número só.

### Maturidade

As 23 notas são as da v2.31. A rodada abre um caminho e não muda os que existiam. A Intuitividade, 7, continua a mais baixa, e agora há quatro jeitos de comparar: cada um diz para que serve antes do toque, e ninguém de fora escolheu entre eles ainda.

### Testes

**No código final:** bateria inteira, 74 roteiros, 0 falhas, em 10 min, numa cópia à parte, com a v2.30, que está no ar, como base de `comparar` e `atualizar`; `comparar` e `paresdados` também contra a v2.31; `desenho.js` sem desvio; `pares.js` 156 de 156; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.31. A bateria anterior, com o "Corpo Corpo" ainda na tela, tinha acusado só ele.

- **Dois roteiros novos.** `pares`: do objetivo ao relatório, sozinho, com duas pessoas e com preparador dedicado, em dias diferentes, recarregando em cada passo e lendo a página inteira de cada tela de quem prova. `paresdados`: 36 séries geradas, contadas de novo contra a tela, o resumo, o CSV, a nota .md, o JSON e o Histórico; backup com defeito e com código dentro; e a volta de uma versão antiga.
- **`pares.js`, sem navegador:** limiares, chances e limites contra uma conta refeita à parte, com inteiros exatos e integração numérica; a leitura do objetivo; o sorteio; os ramos da decisão; a ET − BT dos arquivos reais.
- **14 telas e 25 estados raros a mais** passam pelas auditorias de sempre, em todas as larguras, com letra ampliada, só pelo teclado, no alto contraste e no papel. O `macaco` começa dois dos sete sorteios já dentro de uma série em pares.
- **`comparar` amarra cada exceção à versão em que ela nasceu.** Contra a v2.31, descritores e retrogosto voltaram a ser comparados letra por letra: antes, a exceção da rodada anterior continuava valendo para sempre.
- **Voltar atrás:** 7 séries em pares abertas na v2.31 e de novo na v2.32, com as respostas, o plano e o atributo como estavam. A v2.31 não conhece a prova: mostra essas sessões como comparação sem ficha.
- **A janela de cada nota, nos 93 termos,** em `guia`: definição, referência, com o que se confunde, e nenhuma palavra repetida.
- **Defeitos plantados: 45, todos acusados.** Três só depois de apertar o teste.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar` | contra versões até a v2.31, a linha do calor, o botão "Confirmar em pares" e a data da nota saem antes de comparar, cada um conferido antes contra o dado da sessão | é o que entrou ou foi corrigido |
| `relatorio` | a frase do objetivo, com a nota que faltou | é a frase nova da primeira tela |
| `conclusao` | o complemento da decisão é comparado com as aspas da tela trocadas pelas do dado | a decisão passou a citar a pergunta dos pares |
| `primeirouso` | sete opções na configuração, no lugar de seis; 13 itens no porquê do método, no lugar de 11 | a quarta forma de comparar, os pares e a mesa por dia |
| `saidas` | no triângulo sozinho, "Marque e sirva as três" no lugar de "Marque os fundos e sirva" | o título diz quantas; nos pares são seis |

### Limites e pendências

- **Nenhuma mesa de pares foi provada ainda.** As séries dos testes são simuladas, e os 20 min por mesa são estimativa, não medida.
- **A vantagem dos pares depende de acertar a pergunta.** Num estudo com bebidas complexas, o triângulo achou mais do que os pares, ao contrário do que o modelo previa. Por isso o app diz "deve confirmar com menos xícaras", e manda ao triângulo quem não sabe onde está a diferença.
- **Sozinho, a pessoa viu o mapa e vira as xícaras no fim de cada mesa,** e então pode saber parte do placar antes do fim, como já acontecia no triângulo. O número de pares travado impede de parar na hora boa, mas não apaga essa lembrança. Alguém que embaralhe ou anote os fundos resolve.
- Três pares por mesa, 6 s no retrogosto e 5 °C na ET − BT são regras do app. As duas primeiras não foram medidas.
- Uma torra registrada em outro lugar, sem a ET no arquivo, não tem a linha do calor; importação feita antes da v2.32 também não, até o arquivo ser trazido de novo.
- Continuam da v2.31: tudo medido no Edge; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. Uma série de verdade: a 369 × 370, "Qual é a mais doce?", 6 pares em dois dias. De quebra, mede quanto dura uma mesa.
2. Uma mesa de calibração: um par óbvio e um par de xícaras iguais, para saber se quem prova distingue o que diz distinguir.
3. Treino que volta no que a própria pessoa mais confunde, a partir dos pares e das fichas dela.
4. Seis goles da mesma xícara no cronômetro, para trocar os 6 s por uma medida.
5. ET − BT também na tabela Torra A × B e em "O que a torra fez na xícara, entre sessões", com os descritores.
6. Alguém que nunca viu o app escolher entre os quatro jeitos de comparar, sem explicação.

---

## v2.31 · 24/12/2026

**Em uma frase:** quem percebe algo e não sabe o nome tem agora um caminho até a palavra, pode parar na família, e o que percebeu abre o relatório e vai inteiro nas exportações.

A rodada parte do pedido que fez do app uma ferramenta de inteligência sensorial aplicada à torra, com a descoberta guiada em primeiro lugar. Três fontes: a sessão real OCR 369 × 370, o Sensory Lexicon da WCR (só os nomes, para conferir correspondência) e a literatura sobre listas de termos, temperatura da xícara e retrogosto. A roda, as famílias, as definições e os testes são redação e desenho do app.

### Problemas encontrados na v2.30

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Para anotar era preciso saber o nome. "É algo doce, não sei o quê" não tinha onde ficar, a não ser escrito à mão | a janela de termos: busca, ou família e lista de termos, sem como parar na família | alta | toda ficha de quem começa | médio |
| O que se percebeu quase não saía da ficha: duas palavras por xícara na primeira tela, sem força, momento nem dúvida. No resumo copiado, só os de aroma, e só com os dois `.alog`; no CSV, no cabeçalho da nota .md e no CSV do histórico, nenhum | o código e uma sessão com 8 termos | alta | toda sessão | baixo |
| Termo anotado numa xícara só lia-se como ausência na outra, mesmo que ninguém tivesse procurado | a lista "Descritores predominantes" | média | toda sessão com termos | baixo |
| O retrogosto era uma nota de 0 a 10 que junta quanto dura e se é bom | o eixo Finalização, e a pesquisa de julho sobre retrogosto, que separa duração, limpeza e defeito | média | toda ficha | médio |
| Ao esfriar, só um texto livre: não dava para dizer que o caramelo sumiu | o passo 3 | média | toda ficha | médio |
| Palavra da pessoa e palavra escolhida numa lista ficavam iguais no dado e no relatório | a ficha gravada | média | toda ficha com termo da lista | baixo |
| A biblioteca não dizia de onde vem cada nome nem como separar os que se confundem, e tinha uma família "Outros (geralmente indesejáveis)", que não descreve nada | as 79 fichas de termo | baixa | consulta | médio |
| Aviso contado desde antes de a tela se redesenhar: num aparelho lento ele sai sem ser lido | segurando a página por 2,5 s, ficou 1 ms à vista, de 2.200 | média | aparelho lento | baixo |
| Avisos com aspas retas. Na demonstração, o motivo da escolha não aparecia | leitura | baixa | rara | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| **Guia sensorial**, em "Não sei o nome", ao lado de "Anotar termo", ou em "algo doce · descobrir", quando foi isso que se escreveu na impressão livre: onde aparece, com o que se parece, o grupo e a nota. Dá para parar na família ou no grupo, ficar "entre as duas", comparar, voltar ou escrever do próprio jeito | do geral ao específico, uma pergunta por vez. Quem para na família disse a verdade; quem é empurrado até a nota inventa precisão |
| **Roda própria**, com 12 famílias do tamanho e da cor umas das outras, e "Não tenho certeza" no centro. Com a letra ampliada ou em tela baixa, a mesma coisa em lista | fatia maior ou mais viva chama. A ordem gira de uma ficha para outra, e é igual nas duas xícaras: o que vem primeiro numa lista é mais marcado |
| **A janela da nota**: quanto aparece, certeza do nome, se agrada nesta xícara, onde aparece, o que é e com o que se confunde | são respostas diferentes, e nenhuma é obrigatória |
| **"Como identificar?"** em cada passo da ficha: o que mais se confunde ali (corpo e viscosidade, amargor e adstringência, fim longo e fim bom), com um teste para fazer na hora | a dúvida aparece com a xícara na mão, não no treino |
| **"Com ajuda"** fica gravado e escrito no relatório | a palavra espontânea e a reconhecida numa lista valem coisas diferentes |
| **Retrogosto cronometrado**, no passo 2: um toque ao engolir, outro quando some, até três goles; como termina, o que fica e se agrada | duração, limpeza e agrado separados: durar mais não é ser melhor |
| **"Rever as notas nas duas xícaras"**, no passo 3: como cada nota está mais fria e, na xícara em que ela não foi anotada, "achei" ou "não achei" | é a mesma conferência para as duas perguntas, com um gole de cada. Não ter procurado deixa de parecer ausência |
| **O relatório abre pelas xícaras**: até três descritores de cada uma e o retrogosto, depois o que mudou, a preferência, a confiança e o que fazer | é a ordem em que se decide: o que existe, o que mudou, qual foi preferido, quanto confiar, o que torrar |
| Nos detalhes, tabela por família com "não anotado" e "procurado e não achado", e o retrogosto de cada pessoa | o que é resposta e o que é falta de resposta |
| Descritores, retrogosto, impressão livre, o que se notou ao esfriar e o motivo da escolha no resumo, no CSV e na nota .md; no histórico, em colunas e na busca | é por ali que a prova chega ao registro da torra |
| Em "Outras explicações", a ordem das torras do dia, quando os dois arquivos têm a hora | na 369 × 370, a segunda torra saiu 45 min depois: tambor mais quente pode explicar parte da diferença |
| **Biblioteca** pela mesma roda, com uma ficha por termo: definição, onde aparece, referência de casa, com o que se confunde e de onde vem o nome. 14 termos novos, 11 deles do que se come por aqui | acerola, caju, cajá, castanha de caju, jabuticaba, goiaba, goiabada, rapadura, melado, doce de leite e coco queimado são lembrança de quem prova no Brasil |
| **Treino** termina com dez comparações de dois em dois | antes terminava com a lista das famílias |
| O aviso conta o tempo de quando aparece | é o tempo de ler |

### Antes e depois

| Medida | v2.30 | v2.31 |
|---|---|---|
| "é doce, não sei o quê" | só escrevendo | 5 toques, do botão ao "Pronto": momento, família, "Anotar só Doce e caramelo" |
| nota específica, sem saber o nome antes | não havia caminho | 5 ou 6 toques |
| descritores na primeira tela do relatório | 2 por xícara, só a palavra | 3 por xícara, quantos ficaram de fora, o que está em dúvida e o retrogosto |
| descritores no resumo, no CSV, na nota .md e no CSV do histórico | só os de aroma, no resumo, com os dois `.alog` | todos, com força, momento, certeza, como ficaram ao esfriar, se agradam e se houve ajuda |
| biblioteca | 79 termos, 11 famílias | 93 termos, 14 famílias, 42 pares com o que os separa; nenhum termo saiu |
| caminho mais curto até a decisão, sozinho, A/B | 16 toques, 5 campos, 12 telas | o mesmo: nada do que entrou é obrigatório |
| "Criar próximo A/B" em 390×844, com descritores | de 667 a 723 px | de 665 a 721; com retrogosto, de 683 a 739 |
| abrir o app, no processador | 126 ms | 146 ms |
| cada letra na busca de um termo | 7,1 ms | 8,8 ms |
| demonstração impressa | 8 folhas | 9 folhas |
| tamanho da página · comprimida | 567.787 · 191.747 bytes | 636.429 · 214.548 bytes |

### A sessão real, OCR 369 × 370

O arquivo exportado em 09/12 tem médias, preferência e decisão, e nenhuma palavra de sabor. Não dá para saber se nada foi anotado: a v2.19, que o gerou, também não punha os descritores na nota. Se a sessão ainda estiver no aparelho em que foi feita, a v2.31 mostra o que ela guardou.

Refeita a partir desse arquivo e dos dois `.alog`, com o que ele traz e nada além, ela dá nas duas versões a mesma decisão. A v2.31 acrescenta que nenhum descritor foi anotado e uma explicação que faltava: a 370 foi torrada 45 min depois da 369. O que decide é repetir com a ordem trocada.

### Revisão

| Defeito | De onde veio |
|---|---|
| o cronômetro perdia o toque do "sumiu" num aparelho lento: a trava do toque repetido o tomava por engano | desta rodada. O teste só falhava com o computador ocupado, e o defeito era do app |
| voltar de "Comparar duas" deixava o anel de foco cortado na borda da lista, em 7 famílias, no celular pequeno | desta rodada; achado pelos toques ao acaso |
| no tablet em pé, o retrogosto pedia rolagem para uma janela que cabia inteira | desta rodada; visto na foto |
| com a letra a 200 %, "Como identificar?" empurrava a primeira régua para fora da primeira tela | desta rodada |
| "quebra da crosta" cortado nas listas de escolha; palavras partidas no Histórico e no Treino com a letra a 200 % | desta rodada |
| a biblioteca repetia o nome em inglês quando é igual ao português | desta rodada |
| o aviso que some antes de ser lido | já existia; apareceu num roteiro que falhou uma vez e passou na seguinte. Freando o processador, voltou em 6 de 16 |

### Decisões

- **O guia não sabe da torra.** Nem do `.alog`, nem da previsão, nem do que se anotou em outra sessão. Também não lembra o que procurar na próxima prova: seria soprar a resposta.
- **Só abre depois da impressão livre,** e a palavra que a pessoa escreveu vai junto, até ganhar um nome.
- **Nada disso decide.** Descritor, retrogosto e ajuda não mudam a decisão nem a confiança: 3.217 sessões geradas, com e sem o que o guia grava, dão as mesmas. Entram como descrição e, com os `.alog`, como hipótese.
- **Sessão antiga continua lida como antes.** Só o que se gravou desde a v2.31 conta também como sinal nas hipóteses, e nada do que está em dúvida.
- **6 s é suposição.** É a diferença mínima de duração para o relatório falar em mudança, e ele diz que o número é do app. Falta medir quanto a mesma pessoa varia na mesma xícara.
- **"Nota" na ficha, "descritor" no relatório.** Uma palavra para quem prova, outra para quem lê.
- **Nomes de família:** "Doce" sozinho também é gosto básico, e virou "Doce e caramelo"; "Outros" virou "Papel e químico", porque a saída para o que não cabe é "Nenhuma dessas" ou "Com minhas palavras". O nome gravado nas sessões antigas fica como está.

**Pensado e recusado:** botão do guia já na impressão livre (chamaria antes de a pessoa tentar); como a nota ficou ao esfriar também na janela dela (duas vezes a mesma pergunta); limite de tempo no cronômetro (não há medida que o sustente); a primeira tela do relatório por atributo, e não por xícara (a pergunta que se faz é o que há em cada uma).

### Maturidade

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Intuitividade | 6 | 7 | quem não sabia o nome não tinha caminho, e a v2.30 dizia 7. Continua a mais baixa: ninguém de fora usou o app ainda |
| Visualização de dados | 7 | 8 | duas palavras por xícara, e o que ninguém procurou parecendo ausência |
| Usabilidade | 7 | 8 | o aviso fica o tempo de ler também num aparelho lento |
| Tipografia | 7 | 8 | os avisos ganharam as aspas do resto do app |
| As outras 19 | as da v2.30 | as mesmas | nenhuma passa de 8 sem aparelho de verdade e outra pessoa usando |

### Testes

**72 roteiros, 0 falhas**, em 8 min, no código final e numa cópia à parte, com a v2.30 como base de `comparar` e `atualizar`. `desenho.js`: 82 tokens, 27 ícones, 246 classes, menor contraste de texto 4,5. `conclusao.js`: 55 de 55. `decide_cmp.js`: 4.000 sessões com a mesma decisão, síntese, passos, confiança, médias, previsão e torra × xícara da v2.30.

- **Dois roteiros novos.** `guia`: cada caminho da impressão livre à nota, cada saída, a roda, o cronômetro, a revisão ao esfriar e a biblioteca, em até 7 tamanhos, com letra ampliada e só pelo teclado, e nenhuma tela que diga de qual torra é a xícara. `relato`: conta de novo, a partir do que está gravado, o que o relatório, as exportações e o Histórico têm de dizer.
- **As sessões geradas têm tudo o que o guia grava** (`testes/app.js`), por um sorteio à parte. O `macaco` passou a tocar na roda e a conferir se a ficha perde algo ao travar, que ninguém olhava.
- **`avisos` confere o tempo à vista** depois de um redesenho demorado; `digita` ganhou o campo do guia com o teclado aberto.
- **Na auditoria, dentro de uma lista que rola só conta o que está no quadro.** Ela acusava texto sobre texto em linhas que ninguém via.
- **Voltar atrás:** 30 sessões, 26 com dados do guia, abertas na v2.30 e de novo na v2.31. Nada mudou no que está guardado.
- **Defeitos plantados: 33, e duas contraprovas na conta da decisão.** Quatro dos 35 passaram na primeira vez, e o furo era do teste: fatia da roda que diz um nome e leva a outro, a frase antiga do aroma aceita na versão nova, o que se perde ao travar e a quebra da crosta, que nenhuma sessão sorteada tinha.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar` | os descritores saem do texto comparado e são conferidos à parte: nenhum que a v2.30 mostrava pode faltar. Nas exportações, o que é novo sai antes de comparar, e quem confere o que diz é o `relato` | a primeira tela e os detalhes mudaram de forma; o resto continua comparado letra por letra |
| `comparar`, `decide_cmp.js` | o que se cheira na quebra da crosta conta como aroma em "Torra × xícara" | é o momento em que mais se cheira, e ficava fora |
| `primeirouso` | o porquê do método tem 11 itens, com "Da percepção à palavra"; a primeira linha do relatório diz o que há em cada xícara | é o que entrou |
| `termos` | as famílias novas; tocar na nota da ficha abre a janela dela | é onde estão a certeza e o quanto agrada |
| `acesso` | no alto contraste, o que está rolado para fora de uma lista não conta | não está na foto |

### Limites e pendências

- **Nenhuma bancada usou o guia ainda.** Os toques e os segundos aqui são de navegador, com toque simulado. Se ele leva a palavras melhores, só a mesa diz.
- **Uma lista sempre sugere um pouco.** O app reduz isso (impressão livre antes, ordem que gira, "com ajuda" escrito), e não elimina.
- **As referências de casa são sugestão, sem calibração.** 66 dos 93 nomes têm correspondente no léxico da WCR; 16 são de uso corrente e 11 são do app. A correspondência dos nomes brasileiros é leitura minha.
- Na demonstração, que tem retrogosto e três fichas de texto, "Criar próximo A/B" fica em parte abaixo da primeira tela em 390×844.
- No alto contraste, um dos lados do contorno da fatia em foco fica mais fino, porque a fatia seguinte passa por cima.
- Continuam da v2.30: tudo medido no Edge; faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

1. Uma bancada de verdade com o guia: duas torras, 30 min, e anotar onde se para.
2. Medir o retrogosto: a mesma xícara, a mesma pessoa, seis goles. Troca a suposição dos 6 s por um número.
3. Objetivo vago ("comparação prévia"): perguntar qual atributo importa e oferecer a prova direcional ("qual é a mais doce?"), que decide com menos xícaras que o triângulo.
4. Diferença entre ET e BT na carga em "Outras explicações", ao lado da temperatura de carga, que o app já aponta.
5. Treino que volta no que a própria pessoa mais confunde, a partir dos pares e das fichas dela.
6. Descritores em "O que a torra fez na xícara, entre sessões".

---

## v2.30 · 24/12/2026

**Em uma frase:** o "não percebido", que é o 0 da régua, passou a contar como 0. Quem sente doçura 6 numa xícara e nenhuma na outra lê "menos doçura (−6)", e não mais uma frase à parte, sem número.

A v2.29 deixou essa decisão em aberto, com a recomendação de contar. Aceita a troca, a rodada é de uma regra só: ela muda a média, o Δ e tudo o que os lê. O desenho é o mesmo, fora uma folga de 4 px na régua do perfil, no celular.

### Problemas encontrados na v2.29

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| 6 contra 0, a maior diferença de uma ficha, não tinha Δ: ficava fora de "Reobservar", da previsão e do que o Histórico junta entre sessões. 6 contra 1 entrava em tudo | a mesma ficha, com 1 e com 0 | alta | toda ficha com um 0 de um lado só | baixo |
| Duas fichas da mesma xícara, 6 e "não percebido", davam média 6, como se a segunda pessoa não tivesse provado | a tabela do relatório | alta | prova a dois com um 0 | baixo |
| A ajuda da ficha dizia que a nota em branco "não vale zero", e não dizia que o 0 marcado também ficava fora da conta | leitura | média | quem começa | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| "Não percebido" entra na média e no Δ como 0. "Não avaliado" continua fora | quem provou e não percebeu deu uma nota; quem não avaliou não deu nenhuma |
| A primeira tela diz "OCR 902: menos doçura (−6); mais corpo (+5)". "Percebido só em X" saiu | a frase existia porque faltava o número. Com ele, seria dizer o mesmo duas vezes. A tabela continua dizendo "1 não percebido em B" |
| Na régua do perfil, o 0 é um ponto no começo, ligado ao da outra xícara | antes ficava um ponto só, e a diferença não se via |
| "Sem as duas notas" só aparece quando faltou avaliar | é o único caso que continua sem Δ |
| A legenda, a ajuda da ficha, o "Δ B − A" e o resumo copiado dizem que o 0 conta e a nota em branco não | são os dois jeitos de não dar nota de 1 a 10, e é fácil trocar um pelo outro |
| O aviso "leem esta sessão de outro jeito" só aparece quando a decisão passa a dizer outra coisa | ver "Sessões já reveladas" |
| 4 px entre o texto e a régua do perfil, onde ela fica embaixo dele | com 0 nas duas xícaras, o ponto de cima cobria a última linha |

### Antes e depois

| Medida | v2.29 | v2.30 |
|---|---|---|
| doçura 6 em A e 0 em B, na primeira tela | "Percebido só em OCR 901: doçura" | "OCR 902: menos doçura (−6)" |
| esse eixo em "Reobservar" · na previsão "menos doçura" | não entra · "sem as duas notas" | entra · "como previsto" |
| duas fichas da mesma xícara, 6 e "não percebido" | média 6 | média 3 |
| tamanho da página | 568.215 bytes | 567.787 bytes |

Em 4.000 sessões geradas, 1.035 com "não percebido":

- decisão, controle, próxima prova e confiança são os mesmos em todas;
- "Reobservar" muda em 977 das 1.035, e a previsão em 338;
- as 2.965 sem nenhum 0 são iguais em tudo.

### Sessões já reveladas

A conclusão gravada continua valendo. Em outras 4.000 sessões, reveladas pela v2.29 e abertas nesta versão, nenhuma foi trocada, e nas que não têm 0 nada muda.

Das 2.224 com "não percebido", 618 ganhariam o aviso de que esta versão lê a sessão de outro jeito, todas por causa da previsão, que agora tem o que conferir. Em 144 delas a decisão seria a mesma, palavra por palavra: com a série incompleta ou o preparo destoado, a previsão nem entra nela. O aviso mostraria duas conclusões iguais. Agora ele olha também o texto, e aparece nas 474 em que a decisão diz mesmo outra coisa.

### Revisão

| Defeito | De onde veio |
|---|---|
| com 0 nas duas xícaras, o ponto de cima cobria a perna do "p" da última linha, de 320 a 600 px de largura e no tablet com a letra a 200 % | desta rodada: antes, 0 e 0 não tinham ponto. Nenhum teste reclamou; apareceu na foto a 390 px. A auditoria passou a conferir em toda tela |
| o aviso de outra versão em sessões cuja decisão não muda | desta rodada, medido antes de mexer |

### Decisões

- **O 0 conta como nota; a nota em branco, não.** O 0 já era uma posição da régua, e agora vale o que mostra.
- **O dado gravado não muda.** A ficha continua guardando "não percebido", e o CSV continua trazendo esse estado com o valor vazio. Quem refizer a média fora do app precisa contar 0 ali. Em troca, o backup abre nas duas versões, e voltar atrás não perde nada.
- **A conclusão gravada não se troca sozinha.** Quem quiser a leitura nova toca em "Usar a conclusão desta versão".

**Pensado e recusado:** nunca avisar, porque a primeira tela diria que a previsão se confirmou, e a decisão gravada, logo abaixo, não falaria dela; avisar em qualquer diferença de texto, porque uma vírgula mudada numa versão futura avisaria em todas as sessões antigas.

### Maturidade

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Visualização de dados | 7 | 8 | a maior diferença da ficha tem número e se vê na régua. "Antes" é a nota corrigida: a v2.29 dizia 8 com a média errada quando só uma de duas pessoas percebia o eixo |
| As outras 22 | as da v2.29 | as mesmas | nada que as altere. A Intuitividade, 7, continua a mais baixa |

### Testes

**70 roteiros, 0 falhas**, em 7 min, no código final e numa cópia à parte, com a v2.29 como base de `comparar` e `atualizar`. `desenho.js` sem desvio. `conclusao.js`: 55 de 55. `decide_cmp.js`: 4.000 sessões nos 16 ramos, iguais às da v2.29 (com o "não percebido" escrito como nota 0, ver abaixo).

- **`relatorio` confere a regra inteira:** a frase, a tabela, "Reobservar", a legenda, o resumo, a previsão, o CSV, a nota .md, o JSON, o que "Repetir A/B" prevê, a média de duas fichas e o "não avaliado", que continua fora.
- **`conclusao.js` grava 500 sessões com a regra antiga** e as abre com a nova: vale a gravada, e o aviso só aparece quando a decisão diz outra coisa.
- **A auditoria recusa ponto da régua em cima do texto,** e o estado raro dos eixos com 0 ganhou um que ninguém percebeu em nenhuma das duas.
- **`decide_cmp.js` roda em partes ao mesmo tempo,** cada uma com o seu sorteio (quinto argumento): 8 de 500 sessões levam 4 s, contra 12 s de uma vez só.
- **Defeitos plantados: 8, todos acusados.** Entre eles: o "não avaliado" valendo 0, o 0 que conta na média e some da linha, a previsão que ignora o 0 e três jeitos errados de avisar.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `relatorio` | com 6 em A e 0 em B, "menos doçura (−6)" no lugar de "Percebido só em"; a previsão conferida no lugar de "sem as duas notas"; com duas fichas, média 3 no lugar de 6 | é a regra nova |
| `decide_cmp.js` | contra versões até a v2.29, a sessão com "não percebido" vai para a versão velha com o 0 escrito como nota | é a mesma conta, e assim tudo tem de sair igual, letra por letra. Com a sessão tal como foi gravada, as duas versões têm de dar o mesmo ramo, controle, próxima prova e confiança. Nas sem 0, duas em cada três, a igualdade é a de sempre |
| `comparar` | contra versões até a v2.29, só sessões sem "não percebido"; aceita a legenda nova e, no resumo e na nota .md, que o leva dentro, "escala OCR 0–10 de intensidade, 0 = não percebido" | textos mudados de propósito; o resto continua comparado letra por letra |

### Limites e pendências

- **Uma frase gravada pode citar o Δ de antes.** Em 6 das 2.224 sessões com "não percebido", a decisão gravada diz, por exemplo, "A mudança mexeu também em corpo (−1,5)" e a tabela mostra −3, sem aviso: o app compara o que foi decidido, não a redação. Numa das 6, o sinal também mudou. Só acontece com duas fichas ou mais.
- Tudo medido no Edge, com toque, tamanhos e teclado simulados. Faltam telefone, tablet, Safari e leitor de tela de verdade.

### Oportunidades

As da v2.29 continuam, na mesma ordem: alguém que nunca viu o app, sem explicação; uma bancada inteira no tablet, com outra pessoa; o backup num iPhone de verdade.

---

## v2.29 · 23/12/2026

**Em uma frase:** quem abre o app pela primeira vez entende o que cada tela pede, nenhum toque apaga uma sessão sem volta, e o relatório não chama mais de parecido o que só uma das xícaras tem.

A v2.28 deixou a Intuitividade como a nota mais baixa. Esta rodada partiu daí: li, palavra por palavra, as 19 telas de quem usa o app pela primeira vez, sozinho, do início ao relatório; depois, os 84 estados raros. O desenho é o mesmo. Mudaram a ajuda, a configuração, o Histórico vazio, a primeira tela de quem ainda não tem sessão e, no relatório, a régua do perfil e o que se diz do "não percebido".

### Problemas encontrados na v2.28

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| Apagar uma sessão não tinha volta. E, se outra janela tivesse gravado antes, o app dizia "Sessão apagada" e ela continuava guardada | duas janelas abertas, lendo o que ficou no aparelho | alta | raro, e perde tudo | baixo |
| Com o 0 da régua ("não percebido") numa xícara só, o relatório afirmava o que não era verdade: "Intensidades parecidas", "Nenhum eixo com sentidos opostos", "Previsto, sem dado na ficha" | doçura 6 em A e 0 em B. Com 6 e 1, o mesmo relatório dizia "menos doçura (−5)" | alta | toda ficha com um 0 de um lado só | baixo |
| Com dados que esta versão não lê (de uma mais nova, ou corrompidos), o Histórico oferecia "Baixar backup", e o arquivo saía sem nenhuma sessão | o arquivo baixado: `{"schema": 3, "sessoes": []}` | alta | raro | baixo |
| A ajuda era a mesma em todas as telas: 467 palavras sobre por que o método é assim, e nada sobre o que fazer ali | leitura das telas; 913 px de rolagem no celular, 496 no tablet | média | quem começa, ou volta depois de semanas | médio |
| Na configuração, só a opção marcada dizia para que serve: para entender as outras, era preciso escolhê-las | 2 de 6 com explicação; com triângulo, 3 de 8 | média | quem começa | baixo |
| A régua do perfil não dizia onde ficam o 0, o 5 e o 10; no celular, nem que ia de 0 a 10 | leitura do relatório | média | todo relatório com ficha | baixo |
| O relatório de demonstração ficava no pé do Histórico, onde ninguém procura antes de ter usado o app. E dizia "0 com cegamento registrado" | percurso do primeiro uso | média | quem começa | baixo |
| A regra e o poder do triângulo apareciam para quem escolheu só a comparação A/B | leitura da configuração | baixa | toda sessão A/B | baixo |
| Enter não fazia nada nos campos da configuração | teclado, campo a campo | baixa | toda configuração | baixo |
| Histórico vazio com backup, exportação e conselhos para sessões que não existem | leitura da tela: 99 palavras | baixa | quem começa | baixo |
| "6 posições sem marcar", "Ficha de Você", "léxico" numa tela e "biblioteca" na outra, aspas retas em 14 textos | leitura e verificador novo | baixa | comum | baixo |
| Quase alinhados, por 4 px: a faixa "Tela privativa" contra os passos, a assinatura do início contra a lista e, em todo relatório, "Início" contra os códigos logo abaixo. Com a letra a 200 %, 8 px no relatório e 20 na assinatura. "Preferência" em duas linhas a 360 e 375 px, empurrando a decisão | medida das bordas em 33 telas, em três tamanhos, e com a letra ampliada | baixa | todo relatório | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| O botão de ajuda explica a tela em que a pessoa está, no modo em uso, em 2 a 4 frases que cabem sem rolar | a dúvida é "o que faço agora?". As palavras do app e o porquê do método ficam embaixo, a um toque: nada foi retirado |
| Toda opção da configuração tem uma linha que diz para que serve; a marcada mostra o texto inteiro | escolher pede comparar, e não se compara o que não se lê |
| Sessão apagada volta inteira por 10 s, ao mesmo lugar da lista e à tela de onde saiu. A pergunta antes de apagar diz se ela está em algum backup | é o único toque que perdia uma prova inteira |
| Se o aparelho não gravar, ou se outra janela tiver gravado, a sessão continua na lista, e o app diz que não apagou | nunca dizer que fez o que não fez |
| Com dados que esta versão não lê, o Histórico não oferece backup e aponta para "Baixar os dados como estão" | um backup vazio parece um backup |
| "Percebido só em OCR 901: doçura", no lugar de "Intensidades parecidas". A tabela diz em qual xícara, a legenda diz o que é o 0, a divergência entre pessoas conta o "não percebido" e a previsão diz que faltam as duas notas, na tela e no resumo copiado | num relatório de comparação, chamar de parecido o que só uma xícara tem é o pior erro. **Médias, Δ, previsão e decisão são os mesmos:** o 0 continua fora da média. Só a divergência, que olha apenas o sentido, passou a contar o "não percebido" como menos que qualquer nota |
| O 0, o 5 e o 10 no alto da régua do perfil, cada um em cima do seu traço, também no celular | sem escala, dois pontos numa linha dizem quem tem mais, mas não quanto |
| "Ver relatório de demonstração" na tela inicial, até a primeira sessão de verdade; a demonstração agora é cega e cronometrada | mostra aonde se chega antes de pedir trabalho, e não ensina errado |
| Controle e variante explicados na configuração, também só até a primeira sessão | é a primeira palavra que trava quem não é da área |
| A regra do triângulo só aparece quando há triângulo | quem faz A/B não precisa passar por ela |
| Enter, "próximo" no teclado do celular, passa ao campo seguinte | é o que essa tecla promete |
| Histórico vazio só com restaurar e ver a demonstração | é o que serve sem sessões |
| "N notas em branco", "Sua ficha", "biblioteca" em toda parte, aspas curvas | uma coisa, um nome. As aspas mudam só na tela: o que está gravado e o que se exporta ficam como estavam |
| Linhas de ícone e texto com o texto na linha vertical do que vem embaixo: a faixa do preparo, a assinatura do início e o alto do relatório inteiro (faixa, "Início", códigos, confiança), com a letra em qualquer tamanho. O escudo da assinatura cresce junto. Preferência numa linha só | quase alinhado parece erro. O ícone crescia com a letra e o espaço ao lado dele, não: agora a coluna do ícone tem a largura do selo, que cresce também |

### Antes e depois

| Medida | v2.28 | v2.29 |
|---|---|---|
| sessão apagada por engano | perdida | volta em um toque, por 10 s |
| relatório com doçura 6 em A e 0 em B | "Intensidades parecidas" | "Percebido só em OCR 901: doçura" |
| ajuda: textos diferentes nas 28 telas conferidas | 1 | 22 |
| ajuda aberta no celular: palavras · rolagem | 467 · 913 px | 42 a 83 · nenhuma |
| opções da configuração explicadas antes do toque: A/B · com triângulo | 2 de 6 · 3 de 8 | 6 de 6 · 8 de 8 |
| Histórico vazio | 99 palavras, 1.089 px | 62 palavras, uma tela |
| configuração aberta por inteiro, só A/B: celular · tablet | 8.063 · 5.681 px | 7.658 · 5.288 px |
| configuração, preparador dedicado: celular · tablet | 2.991 · 2.632 px | 3.110 · 2.675 px |
| configuração, triângulo de semelhança: celular · tablet | 3.513 · 3.209 px | 3.853 · 3.381 px |
| linha da preferência no relatório, a 390 · 375 · 360 px | 1 · 2 · 2 linhas | 1 · 1 · 1 |
| texto fora da linha do de baixo, no alto do relatório · na assinatura: letra normal | 4 · 4 px | 0 · 0 |
| o mesmo, com a letra a 200 % | 8 · 20 px | 0 · 0 |
| processador: abrir o app · uma escolha na configuração | 135 · 32,4 ms | 143 · 31 ms |
| processador: um relatório · Histórico com 48 sessões | 93,6 · 48 ms | 93,5 · 49,4 ms |
| tamanho da página | 551 KB | 568 KB |

A configuração ficou um pouco mais comprida para quem usa o triângulo: é o preço de cada opção se explicar. Sem triângulo, ficou mais curta. O tempo é o de processador gasto pela própria página (`testes/tempo.py`), e as diferenças cabem na variação entre voltas: noutra medida, abrir deu 140 ms nas duas versões. Os números não se comparam com os da seção de baixo, porque as sessões de teste agora têm termos, sinais e texto. Imagens: `comparativos/v2-28_v2-29/` (fora do Git).

### Revisão

Revisão interna, em passadas sucessivas: quem nunca usou o app, direção de arte e geometria, letra, acessibilidade, estados raros, papel, código e testes, e uma última só para derrubar as minhas conclusões. O que ela achou, tudo corrigido com o teste antes:

| Defeito | De onde veio |
|---|---|
| duas frases da ajuda mandavam fazer o que "Embaralhar sem olhar" não pede | desta rodada. A ajuda passou a olhar o modo, e o roteiro lê as duas versões de cada frase |
| o rótulo alinhado empurrou a preferência para duas linhas a 390 px, onde antes cabia: faltava 0,8 px | desta rodada, e só apareceu ao olhar os estados raros um por um. `primeira390` agora confere |
| o backup vazio, com dados de uma versão mais nova | da v2.28 ou antes. Apareceu na foto de um estado raro: o texto mandava restaurar, com o botão desligado |
| o botão da demonstração recuado 12 px da margem; um vão de 90 px no Histórico vazio | desta rodada |
| a comparação entre versões prometia "exportações iguais" sem nunca ter visto um termo, um sinal ou um texto livre: as sessões de teste não tinham nenhum | desde que o comparador existe. Apareceu porque ele não acusou uma mudança que eu sabia ter feito. Agora as sessões têm tudo isso, e sete defeitos plantados ali foram pegos |
| última linha com uma palavra só nas explicações novas | desta rodada |
| com o espaçamento de letra da norma, "Descritores", "Preferência" e o 10 da régua quebravam no meio | desta rodada. Só a bateria inteira pegou (`espaco390`, `espaco768`) |
| dois nomes para a mesma demonstração, um no início e outro no Histórico | desta rodada, na leitura do código inteiro |
| ao alinhar a faixa do preparo, a da demonstração, que estava certa, saiu 4 px da linha, e eu tinha anotado isso como sobra antiga | desta rodada. Apareceu na prancha de antes e depois, já com a bateria verde. A auditoria passou a conferir as linhas de ícone e texto, e o mesmo teste mostrou o alto de todo relatório, que vinha torto da v2.28 |
| esse alinhamento só valia na letra normal: com ela a 125, 150 e 200 %, sobravam de 2 a 6 px | desta rodada, em cima de um defeito maior que a v2.28 já tinha. Eu só tinha rodado a conferência nova na letra normal; na bateria inteira, 13 roteiros acusaram |
| as frases falsas do "não percebido" | "parecidas" está no código desde a v2.7. Apareceu ao olhar a régua do perfil na prancha de antes e depois: a doçura com um ponto só, e a frase dizendo "parecidas" |

### Decisões

- **A ajuda fala da tela, não do app.** O porquê do método continua inteiro, numa dobra. Sem passeio guiado ao abrir: ele passa antes de a dúvida chegar.
- **Apagar continua perguntando, mesmo com volta.** Dez segundos passam, e o que se perde é uma prova inteira. Sinal e termo, que se refazem num toque, continuam saindo sem pergunta.
- **A demonstração sai da tela inicial com a primeira sessão de verdade.** Continua no Histórico.
- **O 0 continua fora da média.** É regra de análise, não de tela: mudá-la mexe no Δ, em "Reobservar", na previsão e no que o Histórico junta entre sessões. O relatório passou a dizer a verdade com a regra que existe, e a troca fica para quem usa decidir (Limites e pendências).
- **As aspas mudam na tela, não no dado.** O que a pessoa escreveu fica como ela escreveu.

**Pensado e recusado:** impedir a quebra no hífen de "pós-torra" (o caractere iria junto no texto copiado e atrapalharia a busca da página); trocar a pontuação de "(Ana: 4, Bruno: 4)" na confiança (está nas conclusões gravadas e nas exportações); escolher os dois `.alog` de uma vez (o risco de trocar A por B é maior que o toque poupado).

### Maturidade

Pelo critério do topo, oito notas da v2.28 estavam altas: os defeitos desta rodada já existiam lá. "Antes" é a nota corrigida.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Intuitividade | 6 | 7 | ajuda da tela, opções que se explicam, demonstração à vista. Continua 7 porque ninguém de fora usou o app ainda, e é isso que esta nota mede |
| Prevenção de erros | 6 | 8 | sessão apagada que volta; o app não diz que apagou nem que guardou sem ter feito |
| Visualização de dados | 6 | 8 | a régua do perfil tem escala, e o relatório não chama mais de parecido o que só uma xícara tem |
| Consistência | 7 | 8 | um nome para cada coisa; aspas iguais em toda parte |
| Arquitetura da informação | 7 | 8 | a demonstração onde se começa; o Histórico vazio só com o que serve; a regra do triângulo só com triângulo |
| Usabilidade | 7 | 8 | Enter anda; a explicação vem antes do toque |
| Alinhamento | 7 | 8 | as linhas de ícone e texto alinhadas com o que vem embaixo, conferidas pela auditoria em toda tela, tamanho e letra |
| Tipografia | 7 | 8 | aspas curvas; nenhuma palavra sozinha nas explicações novas |
| Identidade visual, Composição, Geometria, Proporção, Harmonia cromática, Hierarquia, Iconografia, Espaçamento, Ergonomia, Responsividade, Acabamento estético, Acessibilidade, Desempenho, Estabilidade visual, Maturidade do design system | 8 | 8 | sem mudança que altere a nota; nenhuma passa de 8 sem aparelho de verdade e outra pessoa usando |

### Testes

**70 roteiros, 0 falhas**, em 11 min, no código final e numa cópia à parte, com a v2.28 como base de `comparar` e `atualizar`. `desenho.js`: 82 tokens, 27 ícones, 235 classes, menor contraste de texto 4,5. `conclusao.js`: 50 de 50. `decide_cmp.js`: 4.000 sessões nos 16 ramos, com a mesma decisão, síntese, passos, confiança, médias e previsão da v2.28.

- **Quatro roteiros novos:** `ajuda390` e `ajuda768` (a ajuda de cada tela), `primeirouso` (demonstração, opções, teclado, Histórico vazio, primeira sessão sozinho) e `apagar` (volta, prazo, outra janela, falha ao gravar, sessão da v1, só leitura).
- **Regras novas nos verificadores:** `desenho.js` recusa tela, fase ou passo sem a própria ajuda, e ajuda que sobrou; a auditoria recusa aspas retas ou sem par, botão discreto fora da margem e linhas de ícone e texto quase alinhadas (de 1 a 6 px); `primeira390` confere a linha da preferência.
- **`relatorio` confere o "não percebido"** na frase, na tabela, na legenda, no resumo copiado, na previsão e na divergência. `decide_cmp.js` compara também médias, Δ e previsões, com "não percebido" em 946 das 4.000 sessões: iguais às da v2.28.
- **85 estados raros:** entrou o relatório com eixos que só uma das xícaras tem, com os textos mais compridos.
- **As sessões de teste ganharam termos, sinais, texto livre, hora, tempo de bancada e, em uma de cada três, "não percebido"** (`testes/app.js`), por sorteios à parte: os 16 ramos da decisão ficaram com as mesmas contagens. Contra versões até a v2.28, `comparar` usa as sessões sem "não percebido", porque ali a frase muda de propósito; da v2.29 em diante, com.
- **Defeitos plantados: 43, todos acusados.**

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar`, `atualizar` | na tela, aceitam aspas curvas no lugar das retas, o 0, o 5 e o 10 no lugar de "0 a 10", o título "Descritores", a legenda que diz o que é o 0 e "sem as duas notas" no lugar de "sem dado na ficha" | textos mudados de propósito. As exportações continuam comparadas letra por letra, e agora com mais dados |
| `comparar` | no resumo, no .md e no JSON, a previsão de um eixo sem Δ termina em "sem as duas notas", no lugar de "sem dado, sem dado nas fichas" | com nota numa xícara só, a frase antiga era falsa. Fora isso, as exportações só ganharam "(só em A)" no resumo, ao lado do eixo que só uma das xícaras tem |
| `termos` | "não está na biblioteca" no lugar de "léxico" | o nome é um só |
| `teclado390`, `teclado768` | "caramelo · na biblioteca" no lugar de "no léxico" | o nome é um só |

### Limites e pendências

- **O 0 fora da média é uma decisão em aberto.** (Resolvida na v2.30: passou a contar.) Hoje, 6 contra 1 dá −5, vai para "Reobservar" e confere uma previsão; 6 contra 0, que é a diferença maior, não faz nada disso. A recomendação é contar como 0, a posição que o "não percebido" já ocupa na régua. Com duas fichas, a média também mente: 6 de uma pessoa e "não percebido" da outra dão 6. Medido em 946 sessões geradas com "não percebido": contar como 0 não muda a decisão, o controle, a próxima prova nem a confiança em nenhuma; muda "Reobservar" em 900 e a previsão em 303. A conclusão gravada das sessões já reveladas continua valendo.
- Tudo medido no Edge, com toque, tamanhos e teclado simulados. Faltam telefone, tablet, Safari e leitor de tela de verdade.
- "Mais fácil para quem começa" é leitura minha, não de quem começa. O que se mediu foi o que dá para medir sem essa pessoa: quantas palavras, quanta rolagem, o que se explica antes do toque.
- Continuam da v2.28: no iPhone com Safari antes do 27.3, a ação fica atrás do teclado; no celular deitado com o teclado aberto, a ação fica uma rolagem abaixo; o conserto do backup no iPhone instalado não foi visto num aparelho.

### Oportunidades

- Pôr o app na mão de alguém que nunca o viu, sem explicar nada, e anotar onde a pessoa para. É o que falta para a Intuitividade passar de 7.
- Uma bancada inteira no tablet, com outra pessoa.
- Num iPhone: instalar, mandar o backup para o app Arquivos e restaurar dali.
- Medir quanto tempo cada plano do triângulo leva de fato.

---

## v2.28 · 23/12/2026

**Em uma frase:** com o teclado aberto nada mais se esconde, o backup sai do iPhone sem prender a pessoa, e as chances dos planos do triângulo se comparam de relance.

A rodada partiu do app em uso, não das telas paradas: escrever, guardar os dados, escolher um plano, ler um resultado. Seis alvos, do que mais pesa para o que menos pesa. O desenho continuou o mesmo; das 33 telas do roteiro mudaram a configuração, as duas entregas, o Histórico e o relatório com triângulo.

### Problemas encontrados na v2.27

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| No app instalado no iPhone, baixar um arquivo abre uma tela que não deixa voltar: só fechando o app à força. E a v2.27 pede para instalar e baixar o backup | erro aberto no WebKit, [290847](https://bugs.webkit.org/show_bug.cgi?id=290847), com o mesmo relato em [275288](https://bugs.webkit.org/show_bug.cgi?id=275288) | alta | todo backup e toda exportação ali | baixo |
| Com o teclado aberto, a ação principal e os avisos ficavam atrás dele | teclado imitado em 9 lugares em que se escreve: a ação sumia em todos, no celular em pé, no deitado e no tablet deitado; o aviso, nos dois em que há um | alta | toda sessão | médio |
| O backup ficava longe: 8 telas abaixo do topo do Histórico com 48 sessões, 30 com 200 | medido a 390 × 844 | média | comum | médio |
| A chance de cada plano do triângulo vinha no fim de uma frase de duas linhas, sem referência: nada dizia que os três planos curtos ficam abaixo dos 80 % usuais, nem quanto custa chegar lá | leitura da tela: 35, 56 e 63 % com duas pessoas; 80 % pede 16 tríades | média | todo triângulo | médio |
| A faixa de pd do relatório existia só em texto: três números para comparar de cabeça | leitura da tela | baixa | todo triângulo | baixo |
| Celular deitado: o aviso passageiro ficava sob o recorte da câmera | áreas seguras de um iPhone impostas ao navegador | baixa | raro | baixo |
| "Entregue o tablet" num celular; "Lote lote de demonstração"; "se se repetir" | verificadores novos: 6 textos e 2 repetições | baixa | comum | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| A página encolhe com o teclado (`interactive-widget=resizes-content`) | a barra da ação e os avisos moram no pé da página; encolhendo, eles ficam em cima do teclado, onde se vê |
| O campo em uso sobe se a barra ou um aviso caírem nele, e só então | quem escreve olha para o que escreve |
| Abrir o teclado não troca o desenho da página | baixa pelo teclado, a página do tablet deitado virava a do celular deitado, e o campo mudava de coluna no meio da palavra |
| Onde o navegador não encolhe a página (Safari antes do 27.3), o aviso sobe com o teclado; a ação, não | o aviso some em segundos e não volta; a ação continua lá quando o teclado fecha |
| No iPhone instalado, backup e exportações saem pela folha de compartilhar | é o caminho do sistema, e volta ao app |
| Backup só conta como feito depois de entregue | quem fecha a folha sem escolher não tem o arquivo |
| Aviso de backup no alto do Histórico, com o botão, enquanto há o que perder; depois, uma linha no pé | quem precisa vê; quem não precisa não tropeça nele |
| As 8 sessões mais recentes à vista e as outras por mês, numa linha cada | o que se procura é quase sempre recente, e o resto se acha pelo mês ou pela busca |
| Os meses fechados só são escritos quando abrem | abrir o Histórico não paga por sessões que ninguém vai olhar |
| A busca abre os meses em que achou, e apagada os devolve como estavam | um mês fechado não pode esconder o que se procura |
| A chance de cada plano fica numa régua de 0 a 100 %, com a marca de 80 % e o número ao lado | preço e chance se comparam no mesmo olhar. A condição ("se metade dos provadores distinguisse") é dita uma vez, em cima, e não três |
| Uma linha diz com quantas tríades se chega a 80 % e quanto custa | mostra que o plano curto é uma escolha, não um engano. Nada vem marcado |
| "Conclui com nenhum acerto", no lugar de "até 0 acertos" | é assim que se fala |
| O relatório desenha a faixa de pd na régua, com 25 e 35 % marcados | os limites que a frase usa ficam visíveis. O ponto é a estimativa; a faixa, o que os dados sustentam |
| "Aparelho" no lugar de "tablet" | quem lê está com ele na mão |
| O aviso do celular deitado respeita o recorte | o texto não pode ficar atrás da câmera |

### Antes e depois

| Medida | v2.27 | v2.28 |
|---|---|---|
| escrever com o teclado aberto, 9 lugares, ação à vista: celular em pé · tablet deitado | 0 de 9 · 0 de 9 | 9 de 9 · 9 de 9 |
| o mesmo no celular deitado, onde sobram 190 px | nem ação nem aviso | o campo e o aviso; a ação só em 1 de 9, porque não cabe |
| do topo do Histórico ao botão de backup: 48 sessões · 200 sessões | 8 · 30,5 telas | já na primeira |
| altura do Histórico a 390 px, com 48 sessões | 7.168 px | 2.332 px |
| abrir o Histórico num aparelho 4 vezes mais lento: 48 sessões · 200 sessões | 243 · 831 ms | 111 · 197 ms |
| processador: abrir o app com 48 sessões, 10 aberturas alternadas | 241 ms | 242 ms |
| processador: Histórico com 48 sessões · um relatório · uma escolha na configuração | 67 · 80 · 27,5 ms | 44,8 · 83,9 · 28,9 ms |
| processador: abrir a janela de termos · cada letra · cada quadro de rolagem | 44,2 · 9,8 · 0,10 ms | 46,6 · 10 · 0,10 ms |
| tela que pula sem ninguém tocar, nas 33 telas | nenhuma | nenhuma |
| tamanho da página | 539 KB | 551 KB |

O tempo de processador é o gasto pela própria página (`testes/tempo.py`); diferença menor que a faixa entre as voltas não é diferença, e é o caso de tudo aqui menos o Histórico. Os tempos do aparelho lento são de relógio, mediana de quatro voltas: valem pela ordem de grandeza. Imagens: `comparativos/v2-27_v2-28/` (fora do Git).

### Revisão

Revisão interna, em passadas sucessivas: direção de arte, letra e geometria, uso, acessibilidade, tamanhos de tela, código e regressão, e uma última só para derrubar as minhas conclusões. O que ela achou, tudo corrigido com o teste antes:

| Defeito | De onde veio |
|---|---|
| a página que encolhe trocava de desenho: no tablet, em 7 dos 11 lugares em que se escreve o campo mudava de coluna ou de altura, e em 3 ficava atrás da barra | desta rodada, e o mais grave dela. O teste do celular em pé passava, porque lá o desenho não depende da altura |
| o Histórico impresso saía com os meses fechados | desta rodada |
| numa busca, sumia a linha entre o nome do mês e a primeira sessão achada | desta rodada |
| "conclui com até 0 acertos" | da v2.27 ou antes |
| "Novembro" partido no nome do mês, com a letra a 200 % | desta rodada |
| a faixa da régua de pd quase sumia no trilho: 2,3 para 1 na tela e 1,5 nas cores do sistema | desta rodada. Agora 3 para 1 nas duas |
| entrar num campo passou de 22 para 116 ms num aparelho lento | desta rodada: o app segurava todas as regras de altura de antemão. Agora segura só quando o teclado abre, e só as que iam mudar |
| celular deitado com o teclado aberto: a janela de termos mostrava o campo e "Fechar", e nenhum resultado | da v2.27 ou antes. Agora o "Fechar" fica no fim da lista quando falta altura, e o primeiro achado aparece |
| "se se repetir", "Lote lote", "tablet" | da v2.27 ou antes. Achados por verificadores escritos nesta rodada |

### Decisões

- **O desenho não muda enquanto se escreve.** As regras de altura ficam como estavam até o teclado fechar ou o aparelho virar.
- **Folha de compartilhar só no iPhone e no iPad instalados.** No Android e no computador o download funciona, e a folha do Chrome [não aceita .json nem .md](https://chromium.googlesource.com/chromium/src/+/main/chrome/browser/webshare/share_service_impl.cc).
- **O aviso de backup não conta desistência.** Fechar a folha não é erro nem backup: nada aparece, e o aviso continua.
- **A chance não escolhe por ninguém.** Nenhum plano vem marcado nem é chamado de melhor. A régua mostra; a pessoa decide quanto quer gastar.
- **Oito sessões à vista.** É mais que uma tela de celular. Mês com até quatro sessões de sobra não vira dobra: a linha dela ocuparia o lugar que poupa.

**Pensado e recusado:** um botão para pôr as tríades dos 80 % (levaria a 16 ou mais, que é outro dia de trabalho, com um toque só); juntar os dois botões de backup do Histórico no computador, onde aparecem ao mesmo tempo (o do aviso some depois de usado).

### Maturidade

Pelo critério do topo, sete notas 8 da v2.27 estavam altas: os defeitos desta rodada já existiam lá. "Antes" é a nota corrigida.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Ergonomia | 5 | 8 | a ação e os avisos à vista com o teclado aberto; falta um teclado de verdade |
| Prevenção de erros | 6 | 8 | backup que não prende a pessoa nem conta sem ter saído; falta um iPhone instalado de verdade |
| Responsividade | 6 | 8 | o teclado não troca o desenho; recorte da câmera conferido nos quatro lados |
| Arquitetura da informação | 7 | 8 | backup no alto, meses recolhidos, busca que abre o mês |
| Visualização de dados | 7 | 8 | chance e faixa de pd desenhadas, conferidas com uma conta à parte |
| Consistência | 7 | 8 | um nome só para o aparelho; a mesma régua para toda porcentagem |
| Acabamento estético | 7 | 8 | palavras repetidas e aviso sob o recorte |
| Intuitividade | 7 | 7 | ninguém de fora usou o app ainda, e é isso que esta nota mede |
| Identidade visual, Composição, Alinhamento, Geometria, Proporção, Tipografia, Harmonia cromática, Hierarquia, Iconografia, Espaçamento, Usabilidade, Acessibilidade, Desempenho, Estabilidade visual, Maturidade do design system | 8 | 8 | sem mudança que altere a nota; nenhuma passa de 8 sem aparelho de verdade e outra pessoa usando |

### Testes

Bateria inteira no código final, com a v2.27 como base: 66 roteiros, 0 falhas. Dados, decisões, exportações e sessões antigas iguais. `conclusao.js`: 50 de 50. `decide_cmp.js`: 4.000 sessões geradas, 16 ramos, nenhuma diferença.

- **Sete roteiros novos:** `digita`, `digitatablet` e `digitadeitado` (escrever com o teclado aberto), `instalado` (iPhone e iPad com o app na tela de início), `planos` e `distinguidores` (as réguas contra uma conta refeita à parte), `recorte` (câmera e barra do sistema). `historico` saiu do `rodar.py` e ganhou os meses, o aviso de backup e a impressão.
- **Regras novas nos verificadores:** `desenho.js` recusa "tablet" num texto de tela; a auditoria recusa a mesma palavra duas vezes seguidas e passou a cobrar a ação à vista também na tela baixa e estreita, que antes era exceção; `forcadas` mede o contraste das réguas nas cores do sistema.
- **Defeitos plantados: 41 de 41 pegos, no código final.** Cinco tinham passado na primeira vez, e o furo era do teste: media a impressão tarde demais, buscava só em meses já abertos, não conferia o número de acertos da regra e não virava o aparelho de pé para deitado com o teclado aberto.

**Expectativas que mudaram, com o motivo:**

| Teste | O que mudou | Por quê |
|---|---|---|
| `comparar` | aceita a legenda nova da régua de pd e "ela só vale se aparecer de novo" no lugar de "ela vale se se repetir" | texto mudado de propósito. No Histórico, compara cada linha, na ordem, e exige que toda frase de antes continue lá |
| `rajadas` | conta o tempo da tela desenhada, não da troca da página | é como o app conta. Com o computador ocupado, o teste tocava antes da hora e acusava falso. Travas plantadas de 0,9 e 4 s continuam pegas |
| `termos` | no celular deitado com o teclado aberto, "Fechar" pode estar no fim da lista | em troca, exige o campo e o primeiro achado à vista, que antes faltavam |
| `aparelho`, `macaco`, `captura` | frase do backup, "aparelho" no título da entrega, meses abertos antes de ler | acompanham a tela nova |

### Limites e pendências

- Tudo medido no Edge, com toque, teclado, áreas seguras e folha de compartilhar simulados. O defeito do iPhone instalado vem do registro de erros do WebKit; não foi visto acontecer, nem o conserto.
- O teclado foi imitado encolhendo a janela, que é o que o navegador do Android faz com essa opção. Vale para o Chrome desde a versão 108, o Firefox desde a 133 e o Safari desde o 27.3 ([MDN](https://raw.githubusercontent.com/mdn/browser-compat-data/main/html/elements/meta/name/viewport/interactive-widget.json)). Antes disso, no iPhone, a ação continua atrás do teclado, e o aviso sobe.
- No celular deitado com o teclado aberto sobram 190 px: cabem a barra do topo, o campo e o aviso. A ação fica uma rolagem abaixo.
- Virar o aparelho com o teclado aberto pode pôr o tablet no desenho de celular deitado até sair do campo.

### Oportunidades

- Uma bancada inteira no tablet, com outra pessoa: continua sendo o que falta para qualquer nota passar de 8.
- Num iPhone: instalar, mandar o backup pela folha de compartilhar para o app Arquivos e restaurá-lo dali.
- Medir quanto tempo cada plano do triângulo leva de fato: o custo em minutos ainda é estimativa.

---

## v2.27 · 23/12/2026

**Em uma frase:** anotar o que se percebeu ficou tão simples quanto escrever uma palavra, e no iPhone o app avisa que as sessões correm risco e não perde mais o lugar na página.

Rodada pequena, de propósito. A v2.26 arrumou as telas; esta procurou o que ainda falhava no uso. Três alvos escolhidos, do que mais pesa para o que menos pesa, e um quarto medido e descartado. No fim, uma falha da bateria que parecia ser do teste mostrou um defeito antigo, que puxou outro maior: a página saía do lugar ao virar o aparelho e, no iPhone, ao fechar qualquer janela. O resto do desenho não se mexeu: das 33 telas do roteiro, mudaram o passo dos descritores, a janela de termos e a ordem das famílias na Biblioteca e no Treino ("Outros" foi para o fim). Nas demais, só o número da versão, a frase do último backup no Histórico e o anel de foco, que não aparece mais depois de um toque.

### Problemas encontrados na v2.26

| Problema | Prova | G | F | E |
|---|---|---|---|---|
| No iPhone, o navegador pode apagar os dados de um site depois de 7 dias sem uso, e o app não dizia | [regra do WebKit](https://webkit.org/tracking-prevention/) | alta | raro, e perde tudo | baixo |
| No iPhone, o app instalado guarda os dados à parte e abre vazio, sem aviso: parece que tudo sumiu | [WebKit](https://webkit.org/blog/10218/full-third-party-cookie-blocking-and-more/) | alta | uma vez | baixo |
| Palavra fora do léxico era um beco: "Nada encontrado", fechar a janela, achar outro campo, escolher a xícara e escrever de novo | 35 de 107 palavras comuns de prova | alta | toda ficha | médio |
| O termo procurado não vinha primeiro | 7 dos 79 nomes; "mel" trazia 11 termos, com Mel em nono | média | comum | baixo |
| Com o teclado aberto não sobrava resultado à vista, e o campo pulava na primeira letra | "mel" a 390 × 844: nenhum dos 11 cabia inteiro, e o campo subia 223 px | média | toda ficha | médio |
| "Buscar no léxico" ficava abaixo da primeira tela | celular de 360 × 640 e, a 390 × 844, letra a 200 % | média | comum | baixo |
| Fase e intensidade eram escolhidas antes do termo e não se corrigiam depois | leitura da tela | média | comum | médio |
| "mel" escrito à mão e "Mel" do léxico contavam como dois termos no relatório | roteiro `termos` | média | comum | baixo |
| Com a letra ampliada no iPhone, "Instalar" caía sobre o nome do app | 2 a 31 px de sobreposição, de 320 a 390 px | média | raro | baixo |
| No iPhone, fechar qualquer janela levava a página ao topo: o app devolvia o foco a quem o tinha, e o Safari [não põe o foco no botão tocado](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/button#clicking_and_focus) | as 7 janelas medidas com um toque que não põe o foco; no relatório, de 14.760 px para 0 | alta | toda janela | baixo |
| Virar o aparelho tirava a pessoa do lugar | 8 de 41 blocos do relatório e 26 de 50 da configuração saíam da tela ao virar e desvirar o celular; o maior salto foi de 1.443 px | média | comum no celular | baixo |
| Fechar a ajuda, em qualquer aparelho, arrastava a página uns 300 px | roteiro `aparelho` | baixa | raro | baixo |
| "Voltar" do Android com uma janela aberta saía da página em vez de fechar a janela | leitura do código | média | comum | baixo |
| O Histórico pedia backup a cada 14 dias mesmo sem nada novo, e calava com sessões novas | roteiro `aparelho` | baixa | comum | baixo |

### O que mudou, e por quê

| Mudança | Por quê |
|---|---|
| Uma janela só para buscar, ver por família ou escrever o próprio termo | quem prova tem a palavra na cabeça; onde ela mora é problema do app |
| O que se escreveu aparece sempre como opção, mesmo fora do léxico | nenhuma busca termina sem saída |
| Cada xícara tem o seu "Acrescentar termo" | a xícara se escolhe com o olho, não numa lista |
| A janela tem altura fixa e só a lista rola | o campo não anda enquanto se escreve |
| Cada resultado mostra o que decide a escolha: nome, original e definição | cabem mais resultados acima do teclado; o resto está na biblioteca |
| "Anotar" vira "Anotado", e tocar de novo tira | errar custa um toque |
| "Outros (geralmente indesejáveis)" foi para o fim das famílias, também na Biblioteca e no Treino | no meio, a lista parecia acabar ali, antes de Gostos básicos e Sensação na boca |
| Fase e intensidade ficam na linha do termo anotado, e tocar no termo da ficha volta a elas | são do termo, não do próximo |
| O nome igual vem primeiro; depois sinônimo, começo do nome, família | a ordem depende só do que se digitou, nunca da torra nem da origem |
| "Parecidos no léxico" quando nada tem aquele nome | "cítrico" leva a Limão e Laranja. Só mostra: quem anota escolhe |
| Fechar com um termo escrito e não anotado: "Não anotado", com o botão "Anotar" | podia ser só uma busca, então não entra sozinho; e não se perde calado |
| Início do iPhone: "3 sessões sem backup", com o motivo e os dois caminhos | o risco é de lá, e some com um toque |
| "Instalar" no iPhone são três passos, com o backup no primeiro | sem isso, instalar parece perder tudo |
| O Histórico diz quantas sessões mudaram desde o último backup | aviso que insiste sem motivo vira paisagem |
| Restaurar um arquivo que tem tudo o que há no aparelho conta como backup | ele está na mão da pessoa |
| "Voltar" do Android fecha a janela aberta | é o que se espera de uma janela |
| Fechar uma janela devolve o foco a quem foi tocado, sem mover a página | quem abriu a janela sabe onde estava; o app é que não sabia |
| Virar o aparelho volta ao mesmo bloco, ou ao campo em uso, e desvirar volta ao ponto de partida | o navegador segura o trecho que está atrás da barra, não o que se lê |
| O anel de foco some depois de um toque e volta na primeira tecla | ele é de quem usa teclado. No Safari cercava o que o dedo tocou e, nas janelas, disputava com a ação principal |

### Antes e depois

| Medida | v2.26 | v2.27 |
|---|---|---|
| nome digitado que vem em primeiro lugar | 72 de 79 | 79 de 79 |
| 107 palavras comuns de prova: acha · mostra parecidos · sem saída | 72 · 0 · 35 | 75 · 6 · 0 (as outras 26 entram como termo da pessoa) |
| anotar uma palavra fora do léxico, na xícara da direita | 6 toques, e a palavra escrita duas vezes | 3 toques, uma vez |
| blocos que saem da tela ao virar e desvirar o celular: relatório · configuração | 8 de 41 · 26 de 50 | 0 · 0 |
| janelas que levam a página ao topo onde o toque não põe o foco no botão | 7 de 7 | 0 de 9 (duas são novas) |
| "mel" com o teclado aberto, resultados inteiros à vista: 390 × 844 · 360 × 640 · 768 × 1024 | 0 de 11 · 0 de 11 · 1 de 11 | 2 de 2 · 1 de 2 · 2 de 2 |
| campo de busca, da janela aberta à primeira letra | sobe 223 px no celular e 181 no tablet | não se move |
| botão de anotar termo já na primeira tela: 360 × 640 · letra a 200 % | não · não | sim · sim |
| altura do passo dos descritores a 390 px, ficha vazia · preenchida | 1.186 · 1.680 px | 922 · 1.444 px |
| processador: abrir a janela de termos · cada letra | 67,8 · 16,8 ms | 48,2 · 10,7 ms |
| processador: abrir o app · Histórico com 48 sessões · um relatório · uma escolha na configuração | 146 · 78,2 · 94,3 · 30,9 ms | 146 · 77,4 · 92,5 · 30,2 ms |
| processador: o que o app faz a cada quadro de rolagem | 0,06 ms | 0,11 ms, de 16,7 que o quadro tem |

O tempo é o de processador gasto pela própria página, contado pelo navegador (`testes/tempo.py`). Vale a comparação, não o número: com o computador mais livre, o mesmo teste deu cerca de 10 % menos nas duas versões. Imagens: `comparativos/v2-26_v2-27/` (fora do Git).

### Decisões

- **O léxico não adivinha.** Correspondência aproximada só mostra; nunca troca o que a pessoa escreveu.
- **Termo escrito e não anotado não entra sozinho**, ao contrário do sinal: na mesma caixa se busca e se escreve, e uma busca largada no meio não é um termo.
- **"Voltar" só age com janela aberta.** Fora dela é do aparelho: a sessão está gravada, e reabrir volta à mesma tela. Criar um histórico de telas poria o mapa das xícaras a um gesto de quem prova.
- **O aviso do iPhone só aparece quando há o que perder** e já existe comparação terminada. No meio de uma prova, o que importa é retomar.
- **O app não promete que os dados estão a salvo.** O navegador pode conceder armazenamento persistente, mas o WebKit [não diz](https://webkit.org/blog/14403/updates-to-storage-policy/) se isso livra dos 7 dias.

**Recusado, com o motivo:** desenhar só a parte visível do Histórico (`content-visibility`). Medido com 48 sessões, a primeira abertura foi de 422 para 405 ms e a segunda piorou, de 265 para 306.

### Revisão

Revisão interna, sem painel independente: a rodada é pequena. Reli a mudança inteira e olhei as fotos como cinco pessoas diferentes: quem prova com uma mão, quem lê com letra grande, quem usa leitor de tela, quem instala no iPhone e quem mantém o código. Saíram daí, todos corrigidos com teste:

| Defeito | De onde veio |
|---|---|
| "caramelizado" partido no botão da família a 360 px | desta rodada, visto na foto |
| a mesma palavra partida com a letra a 150 e 200 %, em seis larguras: o limite tinha sido posto no olho | desta rodada. Apareceu quando um defeito plantado passou pelo teste e o teste foi reforçado; o limite agora sai da medida da palavra |
| fase e intensidade empilhadas sem precisar | desta rodada, visto na foto |
| termo antigo "noz moscada", sem hífen, oferecido outra vez como não anotado | desta rodada |
| anel de foco em volta do que o dedo tocou, no iPhone, até se tocar num campo de texto | na ficha, desta rodada: veio com a correção do foco. Na configuração e nas janelas, da v2.26 ou antes. Achado ao comparar as fotos das 33 telas e confirmado no [código do WebKit](https://github.com/WebKit/WebKit/blob/main/Source/WebCore/dom/Element.cpp). O primeiro conserto não chegava às janelas e dependia de uma opção que o Safari [só tem desde a versão 18.4](https://raw.githubusercontent.com/mdn/browser-compat-data/main/api/HTMLElement.json); o que ficou é uma regra só, na folha de estilo |
| com dois toques seguidos na ficha, o foco voltava ao primeiro botão | desta rodada, onde o toque não põe o foco no botão. Achado ao refazer as mesmas fotos |
| "Instalar" sobre o nome do app com a letra ampliada | da v2.26 ou antes. O primeiro teste media a caixa do botão e não via; agora mede o texto |

### Maturidade

Pelo critério do topo, seis notas 8 da v2.26 estavam altas: os defeitos desta rodada já existiam lá. "Antes" é a nota corrigida. As outras 17 dimensões não mudaram: Intuitividade continua em 7, porque ninguém de fora usou o app ainda, e as demais em 8.

| Dimensão | Antes | Depois | Por quê · o que falta |
|---|---|---|---|
| Usabilidade | 6 | 8 | nenhuma palavra termina em "Nada encontrado"; falta ver outra pessoa usando |
| Prevenção de erros | 6 | 8 | dados do iPhone avisados, termo escrito não se perde; falta um iPhone de verdade |
| Arquitetura da informação | 7 | 8 | buscar, escrever, dizer a fase e tirar no mesmo lugar |
| Estabilidade visual | 7 | 8 | o campo de busca não anda mais |
| Acessibilidade | 7 | 8 | barra do topo com letra ampliada; o foco volta a quem abriu a janela também no Safari; falta leitor de tela de verdade |
| Responsividade | 7 | 8 | virar o aparelho não perde o lugar; falta um celular de verdade |

### Testes

Dois roteiros novos, `termos` e `aparelho`, e sete adaptados: o campo de termo que havia na página saiu, e cada um cobra o mesmo pelo caminho novo. `girar` foi refeito: olhava um bloco no meio da página, que quase sempre continuava à vista por acaso; agora olha bloco por bloco, com janela aberta, campo em uso e letra a 200 %. São 59 roteiros. 56 defeitos plantados, todos pegos; cinco passaram na primeira vez, e o furo era do teste. `desenho.js` passou a recusar anel de foco fora da regra, e `tempo.py` compara o trabalho que duas versões dão ao processador. No código final: 59 roteiros sem falha em 5 min; exportações e textos do relatório iguais aos da v2.26; a mesma decisão, os mesmos passos e a mesma confiança em 4.000 sessões geradas, nos 16 ramos; 50 de 50 na conclusão gravada; 33 telas fotografadas em dois tamanhos, com cada diferença explicada.

### Limites e pendências

- O salto ao fechar uma janela foi visto com um toque que não põe o foco no botão, como a documentação diz que o Safari faz; não num iPhone. Ao virar, o app espera dois quadros antes de voltar ao lugar: no Edge dá no mesmo ajustar antes, e a espera é cautela com o navegador do celular.
- Tudo medido no Edge, com toque, teclado e tamanho simulados. O iPhone foi imitado pelo que o navegador diz de si, e o "voltar", pela tecla que o Edge trata do mesmo jeito.
- A regra dos 7 dias e o app instalado que abre vazio vêm da documentação do WebKit; não foram vistos acontecer.
- `CloseWatcher` existe no Chrome e no Edge desde a versão 126. Onde não existe, "voltar" fica como era.
- Com a letra a 200 % e o teclado aberto, o primeiro resultado mostra o nome e o botão, sem a descrição inteira; num celular de 360 × 640, só o nome. "Buscar" no teclado o fecha e vai a esse resultado.

### Oportunidades

- No app instalado no iPhone, mandar o backup pela folha de compartilhar (`navigator.share` com arquivo). Precisa de um iPhone para saber se o download atual já basta.
- Uma bancada inteira no tablet, com outra pessoa: continua sendo o que falta para qualquer nota passar de 8.
- Um desenho simples para a faixa de pd no relatório do triângulo.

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

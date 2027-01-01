# Registro de rodadas · Triângulo OCR

Uma entrada por rodada, a mais recente no topo. A próxima rodada começa lendo a última entrada e confirmando se a "próxima oportunidade" ainda existe na versão atual.

---

## 2026-12-31 · rodada 38 · v2.37 → v2.38 (`index.html`)

**Origem → entrega.** `index.html` v2.37 (md5 486f08cc, no ar; arquivado como `versoes/index_v2-37_486f08cc.html`) → `index.html` v2.38 (md5 cfbea2b3). Commit `25a8b5d`. **Publicado em 31/12/2026**, a pedido: a página no ar é idêntica à testada e não dá erro no console. Sem internet, uma prova inteira foi da montagem, com a chaleira e a purga, à revelação, com recarga no meio da infusão. O aparelho que guardava a v2.37 recebe a v2.38 na primeira abertura com internet. Duas provas feitas na v2.37, no mesmo endereço, uma de 26 min e outra de 35, abrem já com as quatro etapas, e só a segunda diz onde procurar tempo. As sessões, a prova marcada e a tela clara chegam iguais, a 371 × 372 mantém a decisão e a confiança, e uma série em pares pela metade segue até o relatório. Notas simuladas, relógio do teste. `sw.js` não mudou.

**O problema.** A hora de cada etapa da prova já se gravava, e o relatório só dizia "até a água" e "da água à revelação": dava para saber que a prova levou 26 min, e não onde. Para medir, percorri a 371 × 372 como quem nunca montou uma mesa, com os arquivos de torra reais, relógio e notas simulados. No caminho apareceu o que pesa mais: a montagem mandava moer a dose de cada torra, e não dizia para purgar o moedor entre elas. O resto de uma torra na xícara da outra encolhe a diferença que a prova procura.

**Mudança aplicada.** A montagem começa por "Ligue a chaleira agora" e diz "Moa uma torra por vez: um pouco no lixo, depois cada dose na sua xícara", com "Como fazer?" à mão. Sozinho, a tela fica acesa desde ali. O relatório mostra o tempo em quatro faixas na mesma escala, com a marca dos 30 min, quanto se ficou em cada tela da ficha e, se passou da meta, onde há o que ganhar. Uma interrupção se desconta em "Descontar uma pausa". O Histórico junta o costume de cada etapa, e a configuração o mostra ao lado da estimativa. Motivos e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.37 | v2.38 |
|---|---|---|
| partes em que o relatório divide o tempo de uma A/B | 2 | 4, e mais as telas da ficha |
| na montagem, o que se faz antes de moer | nada sobre chaleira nem purga | os dois, em ordem |
| caminho da 371 × 372, sozinho, do início ao relatório | 34 toques, 9 campos, 3.409 palavras | 34 toques, 9 campos, 3.425 palavras |
| processador: abrir o app · Histórico com 48 sessões · relatório | 119 · 34 · 62 ms | 123 · 36 · 61 ms |
| página · comprimida | 990 · 328 KB | 1.009 · 335 KB |

**A pergunta era de tempo, e o achado foi a purga.** Nenhum teste podia acusar: a tela fazia tudo o que dizia, e o que faltava era na mão de quem monta. **Percorrer a prova perguntando, a cada tela, "o que as minhas mãos fazem agora?" mostra o que a auditoria não vê.**

**"Nenhuma tela dizia" era falso.** Ao escrever este registro, fui conferir, e a purga estava em três lugares: uma dobra da configuração, a conta de café do plano e a ajuda. Faltava onde se mói. **Antes de escrever que algo não existe, procurar: às vezes o defeito é o lugar.**

**A primeira frase da purga podia ser lida ao contrário.** "De cada torra, moa um pouco e jogue fora. Depois, a dose" cabe em quem purga as duas e só então mói as duas, o que não limpa nada. Ficou "uma torra por vez". **Instrução de bancada se lê procurando o jeito errado de cumpri-la.**

**Dois passos a mais empurraram o resto.** Três roteiros acusaram: os passos dos pares fora da primeira tela, o relógio do triângulo deitado, o "Vou usar outra marca" atrás do botão. Encolheu o texto, não a exigência. E a conferência da primeira tela não conhecia o celular de quem usa, 53 px mais baixo que o do roteiro: agora conhece (`primeira393`).

**O mesmo número, dito de dois jeitos, precisa fechar.** Com a pausa na prova, as telas da ficha somavam mais que a etapa em cima delas. Os números estavam certos, e a tela parecia errada. Uma linha diz que a pausa está dentro de uma delas.

**Defeitos plantados: 54, e 5 passaram da primeira vez.** O furo era do teste: a montagem mais longa era sempre a primeira; as sessões geradas com triângulo não tinham hora, nem havia mesa sem a hora da água; no CSV ninguém conferia de quando a quando ia cada faixa; a frase comprida dos pares ainda cabia no tamanho em que se conferia. Hoje os 54 são acusados.

**Evidência.** Bateria inteira duas vezes (88 roteiros na segunda, com uma acusação, corrigida: os nove roteiros que desenham ou comparam o relatório passam no arquivo final). Sem navegador, 723 conferências e 0 falhas. Em 4.000 sessões geradas, a mesma decisão e a mesma confiança da v2.37. Sessões feitas na v2.37 abrem e seguem na v2.38 (`atualizar`), e o app abre sem internet (`semrede`).

**Limites.** Ninguém fez um cupping com esta versão: os minutos passaram no relógio do teste, e as notas são simuladas. Quanto o EK43 daqui retém de uma torra para a outra não foi medido. As quatro etapas existem nas provas da v2.37 em diante. Tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

**Próxima oportunidade.** A 371 × 372, a partir de 01/01/2027: a primeira prova guiada de verdade e a primeira com as etapas medidas. Com três provas medidas, trocar a suposição de cada etapa pelo que se mediu. Depois, xícaras iguais escondidas no meio da prova, para saber quanto as notas de cada um variam sem que se saiba.

---

## 2026-12-27 · rodada 37 · v2.36 → v2.37 (`index.html`)

**Origem → entrega.** `index.html` v2.36 (md5 7bee594d, no ar; arquivado como `versoes/index_v2-36_7bee594d.html`) → `index.html` v2.37 (md5 486f08cc). Commit `805b85e`. **Publicado em 27/12/2026**, a pedido: a página no ar é idêntica à testada e não dá erro no console. Sem internet, uma prova inteira foi da água à revelação, com recarga no meio da infusão, e a torra certa ficou de cada lado. Feita duas vezes na v2.36, no mesmo endereço, a mesma prova deu as duas respostas, conforme o sorteio do "Fundo 1"; aberta na v2.37, só a que podia estar trocada pede conferência, e "Estava trocado" acerta a decisão e guarda a de antes. As outras sessões, a prova marcada e a tela clara chegam iguais, e uma série em pares pela metade segue até o relatório. Os cenários do pedido (esquerda 369 e esquerda 370, celular e tablet, com os códigos e com marcas próprias) e os minutos da prova guiada passaram também na página publicada. Notas simuladas, relógio do teste. `sw.js` não mudou.

**O problema.** Dois, trazidos do uso. No fim da prova o app perguntava "Qual fundo estava à esquerda? Fundo 1 ou Fundo 2", e só na montagem dizia que torra era cada número. E, aos 4 minutos, a tela já pedia a primeira impressão, enquanto o relógio mandava esperar até os 8. A intenção original da tela era boa, escrever com as próprias palavras antes de ver qualquer lista, mas em lugar nenhum estava dito quando.

**Mudança aplicada.** No fundo da xícara vai o código da torra, ou a marca que a pessoa usar, e a revelação pergunta pelo que está escrito ali. O relógio conduz a prova: cheirar o pó, esperar, quebrar a crosta, cheirar enquanto esfria e, aos 8:00, provar. Antes disso a primeira prova não abre, salvo por escolha ("Provar antes dos 8:00", "Seguir sem relógio"), que fica registrada. Cada cheiro tem o seu lugar. "Como fazer?" ensina a técnica em cada tela. Motivos, norma e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.36 | v2.37 |
|---|---|---|
| resultado trocado de quem escreve o código na xícara e responde pela ordem | 1 em 2 sessões | nenhuma |
| primeira impressão antes dos 8:00 | a qualquer minuto, sem aviso | só por escolha, e fica registrado |
| caminho mais curto até a decisão, sozinho, A/B, com relógio | 20 toques, 5 campos, 12 telas | 18 toques, 5 campos, 13 telas |
| lugar para os cheiros | nenhum | 4 por xícara, opcionais |
| processador, em quatro medidas: abrir o app · Histórico com 48 sessões · relatório | 115 a 121 · 34 a 36 · 60 a 64 ms | 122 a 130 · 36 a 41 · 61 a 63 ms |
| página · comprimida | 917 · 303 KB | 990 · 328 KB |

**A pergunta estava certa para quem a escreveu.** O número do fundo era sorteado, o que parecia mais cego. Mas quem tem 369 e 370 escritos na xícara lê "Fundo 1" como "a primeira": metade das vezes, a torra errada. Refiz na v2.36 uma prova em que a segunda torra era melhor em tudo, e a decisão saiu "manter a primeira". Nenhum teste podia acusar, porque o teste sabia que número era qual. **Dado que a pessoa lê num objeto se pergunta com o que está escrito no objeto, e o teste responde como quem só vê o objeto.**

**Sessões que já existem podem estar trocadas.** O app não corrige nenhuma: diz quais são, e pergunta a quem estava na mesa. Só pede onde a dúvida existe, que é onde o "Fundo 1" era a segunda torra.

**A falha de uma vez em três era do app.** Deitado, com letra grande, a barra do botão se soltava por um instante. Frear o processador 6 e 12 vezes não a mostrou; três navegadores ao mesmo tempo, com cada mudança anotada, sim: a barra era medida antes de a etapa esconder os botões que não eram dela. **Falha que vai e volta se persegue anotando o que mudou, não repetindo até passar.**

**Um teste errado mostrou um furo do app.** Um roteiro lia a ajuda uma tela antes da hora, porque a espera tinha entrado no caminho. Ao corrigir, vi que o caminho vizinho passava sem espera nenhuma: no triângulo e nos pares, se quem monta esquecesse o relógio, a pergunta aparecia no primeiro minuto. **Ao consertar um teste, conferir se o que passou ao lado dele passou pelo motivo certo.**

**A foto viu, a auditoria não. De novo.** A 320 px, "OCR 369" saía em duas linhas e "OCR 370" em uma, e as duas xícaras deixavam de ser iguais. Virou regra da auditoria. A outra regra nova, texto espremido, acusou também um defeito antigo no relatório, no computador com letra grande.

**Medir com outros navegadores abertos inventou uma piora.** Abrir o app deu 138 → 179 ms; sozinho, em quatro medidas, foi de 115 a 121 para 122 a 130. Com 200 sessões guardadas pareciam 30 ms a mais; com uma página por vez, são 8 (170 → 178), e a conferência das sessões antigas custa 0,5. **Tempo se mede com o computador parado e uma página por vez, mesmo contando só o processador.**

**Defeitos plantados: 64, e 7 passaram da primeira vez.** Quase sempre porque o cenário nunca mostrava a frase que o teste dizia conferir. Hoje os 64 são acusados.

**Evidência.** Bateria inteira três vezes (86 roteiros). Na última, no arquivo final, 5 roteiros pararam pela mesma causa, do teste, e passam depois de corrigidos. Sem navegador, 671 conferências e 0 falhas. Em 4.000 sessões geradas, a mesma decisão e a mesma confiança da v2.36. Sessões feitas na v2.36 abrem e seguem na v2.37 (`atualizar`), e o app abre sem internet (`semrede`). Os dois roteiros novos, `identidade` e `guiada`, rodados contra a v2.36, acusam os defeitos do pedido.

**Limites.** Ninguém fez um cupping com esta versão: os minutos passaram no relógio do teste, e as notas são simuladas. Falta o critério do pedido, alguém que nunca provou café seguir só o app até o fim. Tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

**Próxima oportunidade.** A 371 × 372, a partir de 01/01/2027: a primeira prova guiada de verdade, de preferência com alguém que nunca provou, sem ajuda. No app, mostrar onde vão os 30 minutos: a hora de cada etapa já é gravada.

---

## 2026-12-27 · rodada 36 · v2.35 → v2.36 (`index.html`)

**Origem → entrega.** `index.html` v2.35 (md5 d3e9480b, no ar; arquivado como `versoes/index_v2-35_d3e9480b.html`) → `index.html` v2.36 (md5 7bee594d). Commit `03f429f`. **Publicado em 27/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet e não dá erro no console. O que foi feito na v2.35, no mesmo endereço, chega igual: três sessões, uma prova marcada e a tela clara. A 371 × 372, com os arquivos da torra e notas simuladas, abre com a mesma decisão e a mesma confiança, e a previsão que já tinha vira hipótese; a demonstração decide o mesmo; uma série em pares pela metade continua na v2.36 até o relatório. O ciclo inteiro foi percorrido na página publicada, com relógio e notas simulados: a hipótese escrita antes da torra não aparece em nenhuma das 13 telas da prova, o veredito vem depois de revelar, e um toque guarda a próxima batelada. `sw.js` não mudou.

**O problema.** O app sabia comparar duas torras e não sabia acompanhar uma ideia. A previsão era conferida só na própria sessão: três provas da mesma mudança eram três respostas soltas. Quem quisesse escrever a ideia antes de torrar não tinha onde, porque travar pede os dois códigos e marcar pede o dia. E, do relatório à próxima torra, a ideia se perdia.

**Mudança aplicada.** "Sua hipótese": oito atributos que se podem esperar de B, com o porquê, escrita antes da torra e escondida durante a prova. Depois de revelar, o veredito (sustentada, em parte, contradita, inconclusiva ou necessita de repetição) com o porquê e o que falta, somando todas as provas da mesma ideia. "Guardar até a torra": a configuração espera na tela inicial, sem dia e sem código. "Torrar B de novo": um toque guarda a próxima prova. "Suas hipóteses", no Histórico, junta o que já se aprendeu. Motivos, contas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.35 | v2.36 |
|---|---|---|
| do veredito à próxima prova guardada | não havia onde guardar sem o código de B e sem o dia | 1 toque |
| o que se pode esperar de B | 6 atributos | 8, com o porquê |
| provas somadas para responder | 1 | todas as da mesma ideia |
| "sustentada" quando não há efeito nenhum (simulado, até 8 provas) | não se aplica | 5 a 9 % |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | igual |
| processador: abrir o app · Histórico com 48 e com 200 sessões | 107 · 35 · 49 ms | 115 · 41 · 60 ms |

**Cada tela certa, o caminho quebrado.** O veredito dizia "torre B de novo" e o botão ao lado abria uma prova sem a mudança e sem a hipótese. Os testes de cada tela passavam. Só apareceu quando percorri o ciclo inteiro, da ideia à segunda batelada, tocando só no que a tela oferece. **Função que atravessa telas se testa pelo caminho, não pelas telas.** A mesma coisa voltou na bateria: do relatório de uma prova para o de outra, a volta levava ao início, e não ao Histórico de onde se saiu.

**Uma prova quase nunca diz.** Pela simulação, a sorte sozinha muda uma nota em 1 ponto ou mais em 62 a 82 % das provas. A primeira versão das regras chamava de "parcialmente sustentada" o que vinha uma vez, e derrubava um "igual" com uma prova. **Regra de veredito se simula com efeito nenhum antes de se escrever a frase.**

**O verificador que dizia sim.** Um nome de função repetido deixou o app inteiro em branco, e `desenho.js` passou, porque lia o texto do script e nunca o interpretava. Agora interpreta. **Verificação que não abre o que verifica dá certeza falsa.**

**A foto viu, a auditoria não.** Com a letra a 200 %, a tabela "o que se esperava × o que apareceu" virou uma pilha de valores sem rótulo. Nada passava da borda, e a auditoria dizia "ok". Ensinei a ela o caso antes de corrigir. **Foto que mostra um defeito que a auditoria não vê vale uma regra nova.**

**A bateria não vê o que só cresce com os anos.** Com 48 sessões geradas, a lista de hipóteses abria depressa; com 300, só a conta levava 600 ms no computador, porque cada hipótese relia todas as sessões. Hoje, com 200, o Histórico inteiro abre em 60 ms de processador. Só apareceu perguntando "e daqui a cinco anos?". **Função que percorre todas as sessões se mede com 300.**

**Defeitos plantados: 62, e 7 passaram da primeira vez.** O mais instrutivo: pus o que se espera dentro do plano lido em frases, e o teste disse "ok". Ele só olhava quem prova sozinho, e a frase é montada de três jeitos, um para cada modo. **O que a tela monta de três jeitos se testa nos três.** Hoje os 62 são acusados.

**Evidência.** Bateria inteira duas vezes (84 roteiros): 20 acusações de seis causas na primeira, todas corrigidas; uma na segunda, do teste. Depois dela, quatro correções pequenas, com respostas iguais em 248 sessões e os dez roteiros que elas tocam repetidos no arquivo final; a bateria inteira não foi repetida nele. Sem navegador, no arquivo final: 586 conferências, 0 falhas. `decide_cmp`, 4.000 sessões: mesma decisão e mesma confiança da v2.35. Sessão da v2.35 aberta na v2.36, e o backup de volta à v2.35: nada se perde.

**Limites.** O ciclo só foi percorrido com sessões simuladas, com data e nota inventadas para o teste, fora do aparelho. As regras do veredito são do app, não de uma norma. Tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

**Próxima oportunidade.** Duas perguntas sobre o mesmo par de xícaras, na prova em pares: servir uma vez e responder a duas dúvidas, dentro dos 30 minutos. Na bancada, a primeira hipótese de verdade: a 371 × 372, a partir de 01/01/2027.

---

## 2026-12-26 · rodada 35 · v2.34 → v2.35 (`index.html`)

**Origem → entrega.** `index.html` v2.34 (md5 1ae675be, no ar; arquivado como `versoes/index_v2-34_1ae675be.html`) → `index.html` v2.35 (md5 d3e9480b). Commit `0b28be0`. **Publicado em 26/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet e não dá erro no console. Três sessões feitas na v2.34, no mesmo endereço, chegam iguais, e a tela abre como antes, escura. A 371 × 372, com os arquivos da torra e notas simuladas, abre com a mesma decisão e a mesma confiança; a demonstração decide o mesmo; uma série em pares pela metade continua na v2.35 até o relatório. Marcada na página publicada para 01/01/2027, com o relógio do teste nesse dia, a 371 × 372 vira a ação principal do início e trava com 7 dias de descanso. `sw.js` não mudou.

**O problema.** O app só conhecia o agora. A próxima prova de verdade é a 371 × 372 com sete dias de descanso, no dia 1º de janeiro, e o que se preenchesse hoje se perderia ao sair da tela; o descanso desigual de duas torras só aparecia no relatório, quando já não havia o que fazer. No computador, os detalhes do relatório eram uma pilha de dobras da largura da tela, sem índice. E havia uma cor, uma letra e um jeito de o relógio chamar.

**Mudança aplicada.** "Marcar para outro dia": duas semanas à vista, cada dia com o descanso que as torras terão, e no dia a prova é a ação principal do início. "Confira o plano": o que vai ser travado, lido de volta em frases. Relatório com a lista dos detalhes à esquerda e a parte escolhida ao lado; Treino em duas colunas. Preferências: tema claro, letra maior, como o relógio chama. Arquivos soltos em cima da página. Motivos, contas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.34 | v2.35 |
|---|---|---|
| ler uma parte do relatório no computador | achar a dobra numa página de 2.051 a 13.315 px | um clique na lista, sempre à vista |
| Treino no computador | 2.222 px, linhas de 1.152 px | 1.274 px, linhas de 544 px |
| prova preparada para outro dia | perdia-se ao sair | guardada; no dia, 6 toques e nenhum campo até a mesa |
| cor da tela · letra · aviso do relógio | uma de cada | três de cada, com o padrão de antes |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| processador: abrir o app · Histórico com 48 sessões · relatório | 170 · 58 · 103 ms | 176 · 58 · 106 ms |

**O que se controla só pelo dia.** O descanso não é campo de formulário: é a escolha de quando provar. O app dizia "pode ter sido o descanso" depois da prova; agora mostra os dias antes, na hora de escolher. **Uma ressalva que sempre aparece no relatório talvez seja uma decisão que faltou oferecer antes.**

**A regra que eu mesma quebrei.** O rodapé ganhou um botão e passou da borda com a letra ampliada, de 600 a 932 px. Decidia pela largura do aparelho, e a regra do projeto é medir o espaço em letras. A foto a 768 estava perfeita, e só a bateria com a letra a 200 % acusou. **Peça que recebe um filho novo volta a ser medida, também quando parece igual.**

**A marca que some.** Virar o tablet no relatório perdia o lugar em 3 de 17 pontos, porque o título da dobra não existe na tela larga e era ele a marca do lugar. O teste media o título escondido e chamava de zero. Ampliado para começar também deitado, acusou 9 de 18: a marca escolhida era a lista ao lado, e não a parte que se lia. **Tela que muda de forma precisa de teste nos dois sentidos.**

**A queda que era o relógio.** Três vezes o teste disse "Target crashed", e pareceu que o app derrubava o navegador. Aconteceu sempre no segundo em que o meu limite de tempo vencia: ele mata o navegador antes do programa que o dirige. Uma página em branco, só esperando, dá o mesmo erro. **Antes de procurar o defeito, olhar que horas eram.** No mesmo roteiro, dei mais toques a uma sequência que respondia poucos pares; não adiantou, porque a causa era outra: sobrava um provador da sessão anterior, e "Travar" recusava com razão. Desfeito o palpite, corrigida a causa.

**Defeitos plantados: 36.** Dois passaram na primeira vez, e um terceiro só parecia acusado: a falha vinha de uma frase do rodapé que às vezes chegava depois da medida. Reforçados os testes, os três são acusados pela verificação certa. **Acusar não basta: conferir qual verificação acusou.** No mesmo reforço, um critério novo apontou um "defeito" do app, e eu o corrigi antes de medir. Medido, o teste olhava a coluna errada; a correção saiu, e ficou no lugar o arquivo que a bateria inteira tinha visto.

**Evidência.** Bateria inteira, 83 roteiros, duas vezes, numa cópia, com a v2.34, que está no ar, como base. A primeira (18 min) fez 79 acusações, de sete causas, cinco desta rodada. Corrigidas, a segunda, no arquivo final (26 min, com o computador dividido com outra sessão), deixou duas: a janela de arquivos não abriu em 20 s em `configurar390` e `configurar768`. Sozinhos, passaram quatro de quatro, e com o processador 15 vezes mais lento a janela abre em até 4,7 s nas duas versões. No arquivo final: `desenho.js` sem desvio, nos dois temas; `regua.js` 63 de 63; `treino.js` 57 de 57; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp` com 4.000 sessões, igual à v2.34. Depois da bateria só mudaram dois testes, `agenda` e `preferencias`, e os dois passam no arquivo final.

**Limites.** Ninguém usou a prova marcada numa bancada: o primeiro dia de verdade é 01/01/2027. O tema claro foi medido, não vivido à luz do dia. Tudo no Edge, com toque emulado; faltam telefone, tablet, Safari e leitor de tela de verdade.

**Próxima oportunidade.** A hipótese da próxima torra, escrita antes e conferida depois da prova: sustentada, em parte, contrariada, inconclusiva ou a repetir. A prova marcada já guarda a configuração até o dia: a hipótese pode ir junto, escondida durante a prova. Na bancada, a 371 × 372 em pares, marcada para 01/01/2027.

---

## 2026-12-25 · rodada 34 · v2.33 → v2.34 (`index.html`)

**Origem → entrega.** `index.html` v2.33 (md5 e103207f, no ar; arquivado como `versoes/index_v2-33_e103207f.html`) → `index.html` v2.34 (md5 1ae675be). Commit `329e8c0`. **Publicado em 25/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet e não dá erro no console. Três sessões feitas na v2.33, no mesmo endereço, chegam iguais. A 371 × 372, com os `.alog` importados na v2.33 e notas simuladas, abre com a mesma decisão e a mesma confiança, sem os 56 s, e pede para importar de novo; importada com os registros do painel, mostra 38,9 s e o desenho do RoR. A demonstração decide o mesmo, e uma série em pares pela metade continua na v2.34 até o relatório. Um aparelho que guardava a cópia da v2.33 recebe a nova na primeira abertura com rede. Os roteiros `treino` e `painel` passam inteiros na própria página publicada, com os arquivos de torra lidos do disco. `sw.js` não mudou.

**O problema.** A próxima prova planejada é a 371 × 372. Abertas na v2.33, o relatório dizia que a 372 tinha desenvolvido 56 s a mais, com DTR 6,8 pontos maior. Eram dois relógios diferentes: o 1º crack da 372 foi marcado pelo Artisan, quando a BT passou de 205 °C, e o da 371, por quem ouviu, 28 s depois disso. Contadas do mesmo ponto, são 28 s e 3,1 pontos. E "Gás não registrado", quando os ajustes estão no registro do painel de torra desde outubro. O Treino, enquanto isso, continuava sendo três trios para ler.

**Mudança aplicada.** O 1º crack na mesma régua: automático com automático, ouvido com ouvido, e, misturados, as duas contadas da passagem pela mesma temperatura, com a frase que diz isso. O registro do painel (`.md`) entra junto do `.alog`, só se for da mesma torra, e traz gás, ar, rotação, peso verde e o 1º crack ouvido. "RoR em volta do 1º crack": as duas torras no mesmo desenho, com cada ajuste de gás e uma frase por torra. Treino com dez exercícios às cegas, seis perguntas de palavra, volta em 1, 3, 7, 21 e 60 dias e um "Para agora" com o motivo. Motivos, contas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.33 | v2.34 |
|---|---|---|
| 371 × 372, desenvolvimento · DTR | +56 s · +6,8 p.p. | +28 s · +3,1 p.p. do mesmo ponto; +38,9 s · +4,7 p.p. pelo 1º crack ouvido nas duas |
| 370 × 371, desenvolvimento | −6 s | +22 s |
| ajustes de gás da 371 e da 372 | nenhum | dez em cada uma |
| trazer os arquivos das duas torras | duas escolhas e quatro toques | uma escolha e três toques |
| treino | leitura | exercício a 2 toques do início, conferido na hora |
| processador: abrir o app · Histórico com 48 sessões · relatório | 151 · 54 · 89 ms | 163 · 47 · 95 ms |

**O número certo, da régua errada.** Os dois arquivos estavam certos, a subtração estava certa, e a diferença era falsa. Nenhum teste acusava, porque todos conferiam a conta. **Antes de subtrair dois valores, perguntar se foram medidos do mesmo jeito.** O app agora pergunta, e cada valor diz de onde vem.

**O gás que já estava lá.** A conferência "o gás do painel entrou" passou com a leitura do registro desligada: o `.alog` tem um valor inicial de gás, e bastava existir um. Agora o roteiro compara os dez ajustes de cada registro, em ordem. **Conferir contra a fonte, não contra "tem algum".** O mesmo valeu para o texto: a decisão mandava repetir "os mesmos passos do .alog", e os passos estavam no registro. Cada frase diz agora de que arquivo se leu.

**A linha que não fechava.** "sem repique" em A, "+2,2" em B e "+2,1" na diferença: três números certos, cada um por uma conta, e uma linha que ninguém entenderia. Só apareceu quando listei, uma a uma, as 139 diferenças contra a v2.33. **A lista do que mudou se lê inteira, também quando tudo era esperado.**

**Defeitos plantados: 64.** Um passou na primeira vez (o do gás) e é acusado agora.

**Evidência.** Bateria inteira, 76 roteiros, duas vezes, numa cópia, com a v2.33, que está no ar, como base: a primeira (7 min) acusou cinco vezes três defeitos de encaixe desta rodada; corrigidos, a segunda (8 min) passou com 0 falhas. O arquivo final só difere do testado num comentário do código. No arquivo final: `desenho.js` sem desvio; `regua.js` 63 de 63; `treino.js` 57 de 57; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.33. As telas novas olhadas em foto no celular em pé e deitado, no tablet, com a letra a 200 % e no papel.

**Limites.** Ninguém provou a 371 nem a 372: as notas dos testes e das fotos são simuladas; os dados de torra são os dos arquivos. Tudo no Edge, com toque emulado. O corte de 1 °C/min no repique saiu dos 33 arquivos de um torrador só. As referências do Treino são sugestões de cozinha, não calibradas.

**Próxima oportunidade.** A 371 × 372 em pares, com o mesmo descanso, a partir de 01/01/2027. No app, a hipótese da próxima torra escrita antes e conferida depois: sustentada, em parte, contrariada, inconclusiva ou a repetir.

---

## 2026-12-25 · rodada 33 · v2.32 → v2.33 (`index.html`)

**Origem → entrega.** `index.html` v2.32 (md5 8aa7cdd7, no ar; arquivado como `versoes/index_v2-32_8aa7cdd7.html`) → `index.html` v2.33 (md5 e103207f). Commit `f371576`. **Publicado em 25/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet e não dá erro no console. Três sessões feitas na v2.32, no mesmo endereço, chegam iguais: a A/B revelada e a demonstração abrem com a mesma conclusão, e uma série em pares pela metade continua na v2.33, agora com notas, até o relatório. Um aparelho que guardava a cópia da v2.32 recebe a nova na primeira abertura com rede. Os roteiros `pares` e `guia` passam inteiros na própria página publicada. `sw.js` não mudou.

**O problema.** O guia da v2.31 levava até a família e parava numa lista de nomes: servia a quem já reconhecia a fruta. A prova em pares da v2.32 servia seis xícaras às cegas e só guardava a escolha. O retrogosto perguntava se agrada "no todo", e o café que começa bem e termina mal sumia na média. E nada, em lugar nenhum, dizia se 1 ponto de diferença é do café ou de quem dá a nota.

**Mudança aplicada.** "Me ajude a identificar": perguntas sobre a comida que a nota lembra, uma por vez, a que mais separa primeiro, até sobrar uma ou duas, com o que quase combina sempre à mão. Nota opcional de cada xícara nos pares, de onde saem o tamanho da diferença e a variação da própria pessoa. Retrogosto com começo, fim e o segundo de cada sensação. Preferência em pares, com a conta dos dois lados. Descrição para o cliente só com o que a pessoa disse sozinha e sem dúvida. Biblioteca com 98 termos, busca por característica e exercício em cada ficha. Motivos, contas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.32 | v2.33 |
|---|---|---|
| "é uma fruta, não sei qual" | lista de até 13 nomes | 2 a 3 perguntas em média e cerca de 2 nomes no fim (6 no pior caminho), com "não sei" e o que quase combina à mão |
| "1 ponto é diferença ou sou eu?" | sem resposta | respondido a partir de duas mesas de pares com notas |
| retrogosto que começa bem e termina mal | "neutro" | dito, com o segundo de cada sensação |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| processador: abrir o app · Histórico com 48 sessões · relatório | 147 · 54 · 103 ms | 164 · 59 · 112 ms |

**A medida que já estava na mesa.** O pedido era uma modalidade nova, com a mesma torra em dois códigos. Quem monta sabe qual é, e custa uma bancada. Só que a mesa de pares já serve três xícaras iguais de cada torra a quem não sabe quais são: faltava perguntar a nota. **Antes de criar uma prova, ver se a que existe já produz o dado.**

**A régua que mudou de lugar no celular deitado.** Os testes de cada tela passavam, as fotos do celular em pé e do tablet estavam boas, e só a bateria inteira mostrou que, deitado, escolher a xícara rolava a página e cortava a xícara escolhida. **O que aparece depois de um toque se confere também na tela baixa.** O roteiro das telas ganhou o par já escolhido.

**A frase que repetia o título.** "Preferência não confirmada (…)" embaixo de "Preferência não confirmada": a regra que tira a repetição conhecia só os títulos antigos. Título novo passa por ela.

**O teste que não encostava no defeito.** Para provar que o toque dobrado na xícara não vira nota, tirei a trava numa cópia. O roteiro passou assim mesmo: o segundo toque caía entre as duas réguas. Movido o dedo, acusou nos dois tamanhos em que ele cai sobre uma régua. **Defeito plantado que passa é notícia sobre o teste, não sobre o app.**

**Evidência.** Bateria inteira, 74 roteiros, em 13 min, numa cópia, com a v2.32, que está no ar, como base: nove acusações. Três eram o computador travado (refeitas sozinhas, 115 de 115 estados em cada uma) e seis vinham de dois defeitos, corrigidos. **No código final,** os 35 roteiros por onde os dois passam, 0 falhas, entre eles `comparar` e `atualizar` contra a v2.32; os outros 39 não foram refeitos. `desenho.js` sem desvio; `tracos.js` 29 de 29; `variacao.js` 51 de 51; `descricao.js` 48 de 48; `pares.js` 182 de 182; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.32. As telas novas olhadas no celular em pé e deitado, no tablet, com a letra a 200 % e no papel.

**Limites.** Nenhuma bancada usou nada disto: séries, notas e retrogostos dos testes são simulados, com toque emulado no Edge. As características dos 98 termos são leitura minha da comida de referência. A variação sai de xícaras da mesma mesa e só vale para o atributo perguntado. O Treino continua sendo só leitura.

**Próxima oportunidade.** A 369 × 370, "Qual é a mais doce?", 6 pares em dois dias, com nota em cada xícara: mede a doçura, a variação de quem prova e quanto dura uma mesa. Depois, um treino que pergunta: as referências de casa às cegas, com resposta na hora.

---

## 2026-12-25 · rodada 32 · v2.31 → v2.32 (`index.html`)

**Origem → entrega.** `index.html` v2.31 (md5 f2e165c7, não publicado; arquivado como `versoes/index_v2-31_f2e165c7.html`) → `index.html` v2.32 (md5 8aa7cdd7). Commit `34821c1`. **Publicado em 25/12/2026**, a pedido, junto com a v2.31: a página no ar é idêntica à testada, abre com e sem internet, não dá erro no console e abre com a mesma conclusão uma sessão feita na v2.30. Um aparelho que guardava a cópia da v2.30 recebe a nova na primeira abertura com rede, e o roteiro `pares` passa inteiro na própria página publicada. `sw.js` não mudou.

**O problema.** Depois da OCR 369 × 370 ficou uma pergunta simples: a 370 é mesmo mais doce? O app não tinha como responder. A comparação A/B é uma observação de uma bancada, e o triângulo pergunta outra coisa, se as duas são diferentes, com 36 xícaras para 63 % de chance quando a diferença é clara. E o objetivo escrito era "Comparação prévia": nada dizia qual atributo decidia, e o app não perguntou.

**Mudança aplicada.** Prova em pares: em cada par, uma xícara de cada torra e uma pergunta só, "Qual é a mais doce?". Três pares por pessoa a cada dia, número travado antes de provar, leitura do total e de cada dia. O atributo e a direção saem do que o objetivo já diz, e dá para mudar. Na comparação A/B, o relatório confere o objetivo com a ficha e oferece "Confirmar em pares" quando há o que confirmar. Em "Outras explicações" entrou o calor antes do 1º crack (ET − BT dos 198 °C ao 1º crack), lido dos dois `.alog`. Decisão, confiança, conclusão gravada, resumo, CSV, nota .md, JSON, Histórico, busca e restauração conhecem a prova nova; sessão antiga abre com a mesma decisão. Motivos, contas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.31 | v2.32 |
|---|---|---|
| confirmar "B é mais doce", com 36 xícaras | triângulo, 12 tríades: de 7 a 63 % de chance | 18 pares: de 75 a mais de 99 % |
| objetivo que diz o atributo | um texto que ninguém confere | lido, mostrado e conferido com a ficha |
| caminho mais curto até a decisão, sozinho, A/B | 19 toques, 5 campos, 12 telas | o mesmo |
| processador: abrir o app · Histórico com 48 sessões · relatório | 149 · 51 · 100 ms | 167 · 50 · 95 ms |

**O nome que já tinha dono.** Os botões do atributo nasceram com `data-alvo`, que já era dos botões do `.alog`. O clique lia o atributo primeiro, e importar, trocar e remover o `.alog` pararam de funcionar. A bateria não via: os roteiros punham o arquivo direto no campo. Um estado raro acusou pelo erro no console, e ainda assim dava a tela por boa, sem notar que a janela não tinha aberto. Agora `desenho.js` recusa dois nomes que o clique disputa, `configurar` abre a janela de arquivos tocando no botão, e os estados raros conferem se a janela abriu. **Antes de batizar um `data-*`, procurar se ele já existe. E o teste toca no botão que a pessoa toca.**

**O teste que só falhava com o computador cheio, desta vez, estava errado.** `configurar` passou de 4 s esperando um clique. Pela regra da rodada 31, freei o processador antes de julgar: 15 vezes mais lento, o toque responde em 2,4 s e funciona. O app estava certo e o prazo do teste, curto. **A regra vale nos dois sentidos: olhar primeiro, culpar depois.**

**A exceção que não vencia.** `comparar` ignorava descritores e retrogosto, porque a v2.30 não os exportava. Contra a v2.31, isso esconderia qualquer erro neles. Cada exceção diz agora até que versão vale. **Exceção de teste sem prazo vira ponto cego.**

**A foto que não mudava.** Corrigi o placar repetido no Histórico e a foto continuava igual. A sessão de exemplo trazia a conclusão gravada pelo código de antes, e a gravada vale, de propósito. **Mexeu em `decide`: tirar `conclusao` e `proximo` dos exemplos antes de olhar.**

**O defeito que o acaso achou.** Na última bateria, um toque ao acaso abriu a nota Cremosidade e leu "Corpo Corpo é peso". O erro vinha da v2.31, em duas das 84 linhas, e nenhum roteiro lia todas. Agora `guia` abre a janela dos 93 termos. A primeira versão dessa conferência passou com o defeito à vista: numa string comum do Python, `\1` vira outro caractere e a busca não acha nada. **O que o acaso acha vira conferência fixa, e a conferência só vale depois de acusar.**

**O número repetido de memória.** A tabela dizia 16 toques no caminho mais curto, como na v2.31. Contado de novo, dá 19 nas duas versões: a conta antiga deixava de fora os quatro do lembrete de bancada, que são obrigatórios, e somava um numa opção que já vem marcada. É a mesma lição da rodada 30: **medida herdada se refaz.**

**Defeitos plantados: 45.** Três passaram na primeira vez, por furo do teste, e são acusados agora.

**Evidência, no código final.** Bateria inteira, 74 roteiros, 0 falhas, em 10 min, numa cópia à parte, com a v2.30, que está no ar, como base de `comparar` e `atualizar`; `comparar` e `paresdados` também contra a v2.31; `desenho.js` sem desvio; `pares.js` 156 de 156; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões, com a mesma decisão, a mesma confiança e as mesmas contas da v2.31. Voltar atrás: 7 séries em pares abertas na v2.31 e de novo na v2.32, com as respostas, o plano e o atributo como estavam. As telas novas olhadas no celular em pé e deitado, no tablet e com a letra a 200 %.

**Limites.** Nenhuma mesa de pares foi provada: as séries dos testes são simuladas, e os 20 min por mesa são estimativa. Tudo no Edge, com toque e tamanhos simulados. A vantagem dos pares sobre o triângulo vem de um modelo e de estudos com outros alimentos; num deles, com bebidas complexas, foi o contrário. Três pares por mesa e 5 °C na ET − BT são regras do app.

**Próxima oportunidade.** Uma série de verdade: a 369 × 370, "Qual é a mais doce?", 6 pares em dois dias, anotando quanto dura cada mesa. Depois, uma mesa de calibração, com um par óbvio e um par igual.

---

## 2026-12-24 · rodada 31 · v2.30 → v2.31 (`index.html`)

**Origem → entrega.** `index.html` v2.30 (md5 156bf149, publicado; arquivado como `versoes/index_v2-30_156bf149.html`) → `index.html` v2.31 (md5 f2e165c7). Commit `6342b4a`, enviado em 25/12/2026 com a v2.32; esta versão não chegou a ficar no ar. `sw.js` não mudou.

**O problema.** Para anotar um aroma era preciso já saber o nome dele. Quem sentia "algo doce" não tinha onde pôr isso, e o que se anotava quase não saía da ficha: duas palavras por xícara na primeira tela do relatório, e nenhuma no CSV nem no cabeçalho da nota .md. O arquivo da sessão real OCR 369 × 370 mostra o resultado: médias, preferência, decisão, e nenhuma palavra de sabor. Não dá para saber dele se nada foi anotado ou se a exportação deixou de fora.

**Mudança aplicada.** Um guia que vai do momento em que a sensação aparece até a família, o grupo e a nota, e em que parar no meio é resposta; uma roda própria; a janela de cada nota, com certeza e agrado; "Como identificar?" em cada passo; retrogosto cronometrado; a revisão das notas nas duas xícaras, ao esfriar. O relatório abre pelo que há em cada xícara, e os descritores e o retrogosto vão no resumo, no CSV, na nota .md, no JSON e no histórico. A biblioteca foi de 79 para 93 termos, cada um com a origem do nome. A decisão e a confiança não leem nada disso. Motivos, medidas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.30 | v2.31 |
|---|---|---|
| "é doce, não sei o quê" | só escrevendo | 5 toques |
| descritores na primeira tela do relatório | 2 por xícara, só a palavra | 3, com o que ficou de fora, o que está em dúvida e o retrogosto |
| descritores no resumo, no CSV, na nota .md e no CSV do histórico | só os de aroma, no resumo, com os dois `.alog` | todos |
| caminho mais curto até a decisão, sozinho | 16 toques, 5 campos, 12 telas | o mesmo |
| processador: abrir o app · cada letra na busca de um termo | 126 · 7,1 ms | 146 · 8,8 ms |

**O teste instável que tinha razão.** Um roteiro falhou uma vez, com a máquina ocupada, e passou sozinho na seguinte. Em vez de repetir até passar, freei o processador: o aviso "Já está na lista" sumia em 6 de 16. O tempo dele contava desde antes de a tela se redesenhar. Num aparelho lento, qualquer aviso do app saía sem ser lido, em todas as versões até aqui. É a segunda vez na rodada: o cronômetro do retrogosto também só falhava com o computador cheio, e também era o app. **Teste que só falha sob carga pode estar imitando um aparelho lento: antes de chamar de instável, frear o processador e olhar.**

**A primeira versão do teste novo não acusava.** Escrevi a conferência do aviso com o processador freado, e ela passou sem a correção: a máquina estava livre. Trocada por segurar a página 2,5 s logo depois do toque, acusa sempre (1 ms à vista, de 2.200). **Teste de lentidão não pode depender de quão cheio está o computador.**

**O furo que o defeito plantado mostrou.** Tirei a quebra da crosta da conta do aroma e a comparação de decisões passou: nenhuma das sessões sorteadas tinha um termo nesse momento. É a mesma lição da rodada 29, noutro lugar: **valor que a tela deixa escolher tem de aparecer nas sessões de teste.**

**A auditoria que acusava certo e errado ao mesmo tempo.** "Texto sobre texto" numa lista do guia era falso: a linha estava rolada para fora do quadro. Ao olhar de perto, a mesma tela tinha um defeito que ninguém acusava: o anel de foco cortado na borda. Corrigi os dois, cada um no seu lugar.

**Defeitos plantados: 33, e duas contraprovas na conta da decisão.** Quatro passaram na primeira vez, por furo do teste, e são acusados agora.

**Evidência, no código final.** Bateria inteira: 72 roteiros, 0 falhas, em 8 min, numa cópia à parte, com a v2.30 como base de `comparar` e `atualizar`; `desenho.js` sem desvio; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões iguais às da v2.30, e 3.217 com tudo o que o guia grava, com a mesma decisão e a mesma confiança. Voltar atrás: 30 sessões, 26 com dados do guia, abertas na v2.30 e de novo na v2.31, sem nada alterado. As telas novas olhadas no celular, no tablet e no computador, com letra a 200 %, no alto contraste e no papel.

**Limites.** Tudo no Edge, com toque e tamanhos simulados; nenhuma bancada usou o guia. Os 6 s a partir dos quais o relatório fala em retrogosto mais longo são suposição do app, e ele diz isso. As referências de casa não são calibradas.

**Próxima oportunidade.** Uma bancada de verdade com o guia: duas torras, 30 min, e anotar onde se para. Junto dela, seis goles da mesma xícara no cronômetro, para trocar a suposição dos 6 s por uma medida.

---

## 2026-12-24 · rodada 30 · v2.29 → v2.30 (`index.html`)

**Origem → entrega.** `index.html` v2.29 (md5 02034942, publicado; arquivado como `versoes/index_v2-29_02034942.html`) → `index.html` v2.30 (md5 156bf149). Commit 1b5e726. **Publicado em 24/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet, não dá erro no console e abre com a mesma decisão uma sessão feita na v2.29. `sw.js` não mudou.

**O problema.** O 0 da régua é "não percebido" e ficava fora da média. 6 contra 1 era Δ −5, ia para "Reobservar" e conferia a previsão; 6 contra 0, diferença maior, não fazia nada disso. Com duas pessoas, 6 e "não percebido" davam média 6. A v2.29 só tinha corrigido as frases falsas que saíam daí, e deixado a troca da regra em aberto.

**Mudança aplicada.** O "não percebido" conta como 0 na média e no Δ (`profile`); o "não avaliado" continua fora. Saiu o que existia por causa da regra antiga: "Percebido só em X" (`soNuma`), "(só em A)" no resumo e a legenda que dizia que o 0 ficava fora. O dado gravado é o mesmo, sem `schema` novo. Motivos, medidas e decisões em `DESIGN_EVOLUTION.md`.

| Medida | v2.29 | v2.30 |
|---|---|---|
| doçura 6 em A e 0 em B, na primeira tela | "Percebido só em OCR 901: doçura" | "OCR 902: menos doçura (−6)" |
| esse eixo em "Reobservar" · na previsão "menos doçura" | não entra · "sem as duas notas" | entra · "como previsto" |
| duas fichas da mesma xícara, 6 e "não percebido" | média 6 | média 3 |
| decisão, controle, próxima prova e confiança, em 1.035 sessões geradas com "não percebido" | — | iguais em todas |
| "Reobservar" · previsão, nas mesmas 1.035 | — | mudam em 977 · 338 |

**A medida herdada que não se confirmou.** O pedido trazia que nenhuma sessão já revelada ganharia o aviso `#rOutra`. A conta tinha olhado só a decisão e a confiança, e o app compara também a leitura da previsão. Refeita com a v2.29 gravando e a versão nova abrindo: 618 de 2.224 sessões com "não percebido" avisariam, 144 delas à toa, com as duas decisões iguais palavra por palavra. `conclusaoVigente` passou a olhar também se a decisão diz outra coisa, e o aviso aparece em 474: previsão registrada num eixo com 0, que agora se confirma ou não. A gravada continua valendo em todas, até alguém trocar. **Medida herdada se refaz antes de virar premissa.**

**O ponto em cima do texto.** Com 0 nas duas xícaras, a régua ganhou dois pontos onde não havia nenhum, e no celular o de cima cobria a perna do "p" da linha acima. Tudo passava; vi na foto, ampliando. A auditoria agora confere isso em toda tela, e acusou de 320 a 600 px e no tablet com a letra a 200 %. **Regra de conta também muda o desenho: olhar o que passou a existir na tela.**

**O teste que exigia demais.** Escrevi que, sem aviso, as duas decisões teriam a mesma frase. Uma sessão em 500 mostrou que não: a frase gravada pode citar um Δ que hoje é outro. Medi em vez de afrouxar: 6 em 2.224, e o motivo é antigo e de propósito (o app compara o que foi decidido, não a redação). O teste diz isso, e só tolera o número.

**Defeitos plantados: 8, todos acusados.**

**Evidência, no código final.** Bateria inteira: 70 roteiros, 0 falhas, em 7 min, numa cópia à parte, com a v2.29 como base de `comparar` e `atualizar`; `desenho.js` sem desvio; `conclusao.js` 55 de 55; `decide_cmp.js` com 4.000 sessões iguais às da v2.29, letra por letra, dando a ela o "não percebido" escrito como nota 0; o relatório olhado em 390×844 e 768×1024, com uma e duas fichas e com os textos mais compridos. Voltar atrás também foi testado: 400 sessões reveladas pela v2.30 abrem na v2.29 sem nenhum dado nem conclusão alterados.

**Limites.** Tudo no Edge, com toque e tamanhos simulados. A frase gravada que cita o Δ de antes (6 em 2.224) fica sem aviso. No CSV, a linha da ficha continua com o estado `nao_percebido` e o valor vazio: quem refizer a média numa planilha precisa contar 0.

**Próxima oportunidade.** A mesma da rodada 29: pôr o app na mão de alguém que nunca o viu, sem explicar nada, e anotar onde a pessoa para. Continuam abertas a bancada inteira no tablet com outra pessoa e o backup num iPhone de verdade.

---

## 2026-12-23 · rodada 29 · v2.28 → v2.29 (`index.html`)

**Origem → entrega.** `index.html` v2.28 (md5 f3e891fe, publicado; arquivado como `versoes/index_v2-28_f3e891fe.html`) → `index.html` v2.29 (md5 02034942). Commit 391bf0f. **Publicado em 24/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet, não dá erro no console e abre com a mesma decisão uma sessão feita na v2.28. `sw.js` não mudou.

**O problema.** A nota mais baixa era a de quem abre o app pela primeira vez. A ajuda dizia a mesma coisa em todas as telas, 467 palavras sobre o porquê do método; as opções só se explicavam depois de escolhidas; a demonstração ficava escondida no pé do Histórico. E, no caminho, apareceram dois casos de dados: apagar uma sessão não tinha volta, e com dados de uma versão mais nova o Histórico oferecia um backup que saía vazio. E um de precisão: com "não percebido" numa xícara só, o relatório dizia "Intensidades parecidas".

**Mudança aplicada.** Ajuda própria em cada tela, no modo em uso; toda opção com uma linha que diz para que serve; demonstração na tela inicial até a primeira sessão; sessão apagada que volta por 10 s; escala na régua do perfil; "Percebido só em X" onde o relatório dizia "parecidas", com médias, Δ e decisão iguais; um nome para cada coisa. Problemas, motivos, medidas e notas em `DESIGN_EVOLUTION.md`.

| Medida | v2.28 | v2.29 |
|---|---|---|
| sessão apagada por engano | perdida | volta em um toque, por 10 s |
| relatório com doçura 6 em A e 0 em B | "Intensidades parecidas" | "Percebido só em OCR 901: doçura" |
| ajuda: textos diferentes nas 28 telas conferidas | 1 | 22 |
| ajuda aberta no celular: palavras · rolagem | 467 · 913 px | 42 a 83 · nenhuma |
| opções explicadas antes do toque: A/B · com triângulo | 2 de 6 · 3 de 8 | 6 de 6 · 8 de 8 |
| processador: abrir o app · uma escolha na configuração | 135 · 32,4 ms | 143 · 31 ms |

**O teste que prometia e não olhava.** Há muitas versões o comparador diz "exportações iguais, letra por letra". Nesta rodada ele não acusou um rótulo novo em cima dos descritores, e eu sabia que o rótulo estava lá. As sessões de teste nunca tiveram um termo, um sinal, um texto livre nem uma hora: nada disso era comparado. Agora têm, e sete defeitos plantados nessas partes foram pegos. **Quando um teste não acusa uma mudança que eu fiz, a pergunta é por quê.**

**A ajuda que estava errada para um modo.** Escrevi "marque a que parece diferente" pensando em quem recebe a xícara de outra pessoa. Quem prova sozinho separa, vira só aquela e toca no número. Texto de ajuda errado é pior que nenhum: ela agora olha o modo, e o roteiro lê as duas versões.

**O que só o olho achou.** Alinhar um rótulo empurrou a preferência para duas linhas a 390 px, por 0,8 px, e nenhum teste reclamou: o texto cabia, só que em duas linhas, e a decisão descia. Vi na foto de um estado raro. Outra foto da mesma leva mostrou um texto que mandava restaurar um backup com o botão desligado, e puxou o caso do backup vazio. **Os estados raros se olham um por um, também quando a auditoria passa.**

**O conserto que entortou outra tela.** Alinhei a faixa do preparo mudando um espaço que valia para duas telas, e a faixa da demonstração, que estava certa, saiu 4 px da linha. A medida que eu usava só olhava para bordas com três blocos ou mais e chamou aquilo de sobra. A prancha de antes e depois mostrou o contrário, já com a bateria verde. **Mexeu num estilo que vale para duas telas, comparar as duas com a versão anterior.** O conserto seguinte também saiu pela metade: valia só na letra normal, porque o ícone cresce com a letra e o espaço ao lado dele era fixo. Eu tinha rodado a conferência nova só nessa letra, e 13 roteiros da bateria acusaram. **Conferência nova de tela roda também com a letra a 200 % antes da bateria.**

**A frase falsa que ninguém procurava.** Na prancha de antes e depois da régua, a doçura tinha um ponto só e o relatório dizia "Intensidades parecidas". O 0 da régua é "não percebido" e fica fora da média; sem média não há diferença; e sem diferença a frase caía em "parecidas". A frase está no código desde a v2.7, e nenhuma das sessões geradas pelos testes tinha um único 0. Agora uma em cada três tem. **Todo valor que a tela deixa marcar tem de existir nas sessões de teste.**

**Defeitos plantados: 43, todos acusados.**

**Evidência, no código final.** 70 roteiros, 0 falhas, com a v2.28 como base (md5 conferido antes e depois); `desenho.js` sem desvio; `conclusao.js` 50 de 50; `decide_cmp.js` com 4.000 sessões iguais às da v2.28 em decisão, síntese, passos, confiança, médias e previsão; 33 telas fotografadas em quatro tamanhos e olhadas; com a letra a 200 %, olhados o início, o preparo e o relatório no celular (o resto, só pela auditoria); seis pranchas de antes e depois em `comparativos/v2-28_v2-29/`. Tempo de processador igual ao da v2.28, dentro da variação.

**Limites.** Tudo no Edge, com toque, teclado e tamanhos simulados. "Mais fácil para quem começa" é leitura minha: ninguém de fora usou o app ainda. Faltam iPhone, Android, tablet e leitor de tela de verdade.

**Decisão em aberto** (resolvida na rodada 30: passou a contar)**.** Contar o "não percebido" como 0 na média e no Δ. Recomendado: hoje 6 contra 1 é uma diferença de 5 pontos, e 6 contra 0 não é nenhuma. Em 946 sessões geradas com "não percebido", nenhuma decisão, controle ou confiança mudaria; "Reobservar" mudaria em 900 e a previsão em 303. Não foi feito porque muda regra de análise.

**Próxima oportunidade.** Pôr o app na mão de alguém que nunca o viu, sem explicar nada, e anotar onde a pessoa para. Continuam abertas: uma bancada inteira no tablet com outra pessoa; no iPhone, instalar, mandar o backup para o app Arquivos e restaurar dali.

---

## 2026-12-23 · rodada 28 · v2.27 → v2.28 (`index.html`)

**Origem → entrega.** `index.html` v2.27 (md5 c6d68567, publicado; arquivado como `versoes/index_v2-27_c6d68567.html`) → `index.html` v2.28 (md5 f3e891fe). Commit 978647a. **Publicado em 23/12/2026**, a pedido: a página no ar é idêntica à testada, abre com e sem internet, não dá erro no console e abre com a mesma decisão uma sessão feita na v2.27. `sw.js` não mudou.

**O problema.** O que mais atrapalhava não estava em nenhuma tela parada. Com o teclado aberto, a ação principal e os avisos ficavam atrás dele, em todos os lugares em que se escreve. E a v2.27, que está no ar, pede a quem usa iPhone para instalar o app e baixar o backup: ali, segundo o registro de erros do WebKit, baixar abre uma tela que não deixa voltar.

**Mudança aplicada.** A página encolhe com o teclado, sem trocar de desenho. No iPhone instalado, os arquivos saem pela folha de compartilhar. Histórico com o aviso de backup no alto e os meses antigos numa linha cada. A chance de cada plano do triângulo na mesma régua, com a marca de 80 %. Faixa de pd desenhada no relatório. Problemas, motivos, medidas e notas em `DESIGN_EVOLUTION.md`.

| Medida | v2.27 | v2.28 |
|---|---|---|
| escrever com o teclado aberto, 9 lugares, ação à vista: celular em pé · tablet deitado | 0 de 9 · 0 de 9 | 9 de 9 · 9 de 9 |
| o mesmo no celular deitado, onde sobram 190 px | nem ação nem aviso | o campo e o aviso; a ação só em 1 de 9, porque não cabe |
| do topo do Histórico ao botão de backup: 48 sessões · 200 sessões | 8 · 30,5 telas | já na primeira |
| altura do Histórico a 390 px, com 48 sessões | 7.168 px | 2.332 px |
| abrir o Histórico num aparelho 4 vezes mais lento: 48 sessões · 200 sessões | 243 · 831 ms | 111 · 197 ms |
| processador: abrir o app com 48 sessões, 10 aberturas alternadas | 241 ms | 242 ms |

**O defeito que eu mesma criei.** Fazer a página encolher resolveu o celular em pé, e o teste, escrito para o celular em pé, passou. No tablet, baixa pelo teclado, a página caía no desenho do celular deitado: o campo mudava de coluna no meio da palavra, e em três lugares ia parar atrás da barra. Só apareceu quando pus o mesmo teste nos tamanhos em que a altura escolhe o desenho. **Mudança que mexe no tamanho da página se testa em todos os tamanhos, não no que ela veio consertar.**

**O conserto que saiu caro.** Para o desenho não mudar com o teclado, o app passou a segurar as regras de altura ao entrar em qualquer campo. Funcionava, e entrar num campo passou de 22 para 116 ms num aparelho lento, porque refazia o estilo da página inteira. O `resize` chega antes de o navegador refazer o estilo: dá para agir só quando o teclado abre, e só nas regras que iam mudar. **Medir o custo do conserto, e não só se ele conserta.**

**O verificador que valeu por uma leitura.** Recusar a mesma palavra duas vezes seguidas e a palavra "tablet" na tela custou duas regras e achou oito textos, alguns de muitas versões atrás. Nenhuma foto tinha mostrado: o olho pula a palavra repetida.

**O "antes" não se escreve de memória.** O rascunho desta entrada dizia três coisas falsas sobre a v2.27: que a chance do plano só aparecia depois de escolher, que as opções de semelhança falavam de diferença e que a busca por data era nova. As pranchas de antes e depois e o código arquivado desmentiram as três. **Cada "antes" se confere na versão arquivada.**

**Defeitos plantados: 41 de 41 pegos, no código final.** Cinco passaram na primeira vez, e o furo era do teste.

**Evidência, no código final.** Bateria: 66 roteiros, 0 falhas, 7 min, com a v2.27 como base (`comparar` e `atualizar` incluídos). `conclusao.js`: 50 de 50. `decide_cmp.js`: 4.000 sessões, 16 ramos, tudo igual. `desenho.js` sem erro. Das 33 telas fotografadas em quatro tamanhos, mudaram só as esperadas: configuração, as duas entregas, Histórico e relatório com triângulo. Pranchas em `comparativos/v2-27_v2-28/`.

**Limites.** Tudo no Edge, com toque, teclado, áreas seguras e folha de compartilhar simulados. Faltam iPhone, Android, tablet e leitor de tela de verdade.

**Próxima oportunidade.** Uma bancada inteira no tablet, com outra pessoa. Num iPhone: instalar, mandar o backup para o app Arquivos e restaurar dali.

---

## 2026-12-23 · rodada 27 · v2.26 → v2.27 (`index.html`)

**Origem → entrega.** `index.html` v2.26 (md5 0646c33e, commit local 0bda07b, não publicado; arquivado como `versoes/index_v2-26_0646c33e.html`) → `index.html` v2.27 (md5 c6d68567). Commit 3c7e6a0. **Publicado em 23/12/2026**, a pedido, junto com a v2.25 e a v2.26: a página no ar é idêntica à testada, abre com e sem internet e não dá erro no console. `sw.js` não mudou.

**O problema.** As telas estavam arrumadas; faltava olhar o que se faz toda vez e o que se perde uma vez só. Anotar um termo era o passo mais trabalhoso da ficha: de 107 palavras comuns de prova, 35 davam "Nada encontrado", sem saída dali. E no iPhone o navegador pode apagar os dados de um site depois de 7 dias sem uso, coisa que o app não dizia.

**Mudança aplicada.** Uma janela só para achar o termo, procurar por família ou escrever o próprio, em cada xícara; fase e intensidade no termo já anotado. No iPhone, aviso de sessões sem backup e instalação em três passos que leva os dados junto. "Voltar" do Android fecha a janela aberta. Fechar uma janela e virar o aparelho não tiram mais a página do lugar. Problemas, motivos, medidas e notas em `DESIGN_EVOLUTION.md`.

| Medida | v2.26 | v2.27 |
|---|---|---|
| nome digitado que vem em primeiro | 72 de 79 | 79 de 79 |
| palavras de prova sem saída | 35 de 107 | 0 |
| anotar uma palavra fora do léxico, na xícara da direita | 6 toques, escrita duas vezes | 3 toques, uma vez |
| "mel" com o teclado aberto, a 390 × 844: resultados inteiros à vista | 0 de 11 | 2 de 2 |
| blocos que saem da tela ao virar e desvirar o celular | 34 de 91 | 0 |
| janelas que levam a página ao topo onde o toque não põe o foco | 7 de 7 | 0 de 9 |
| processador: abrir a janela de termos · abrir o app | 67,8 · 146 ms | 48,2 · 146 ms |

**O que o teste errado escondeu.** O primeiro teste de "Instalar" com letra ampliada media a caixa do botão e passava; a foto mostrava o nome do app por baixo da palavra. Agora mede o texto desenhado, e exige ter medido as 20 combinações: uma versão intermediária passava sem medir nenhuma.

**A falha que não era do teste.** A bateria falhou em dois roteiros que passavam sozinhos. Em `rajadas`, era o teste: contava 0,6 s do toque, e o app conta da tela desenhada, que com o computador ocupado sai de 0,3 a 0,6 s depois (medido com o processador 4 vezes mais lento). O primeiro conserto só esperava mais, e deixou passar uma trava de 0,9 s plantada; agora a hora vai marcada no próprio toque, contada da tela desenhada, e ela é pega. Em `girar`, era o app: o roteiro olhava um bloco só, no meio da página, que quase sempre continuava à vista. Medido bloco por bloco, virar tirava a pessoa do lugar em 34 de 91 blocos, com salto de até 1.443 px. Ao pôr uma janela aberta no teste apareceu o maior: onde o toque não põe o foco no botão, fechar a janela levava a página ao topo. **Falha rara merece a mesma pergunta que falha fixa: o que ela viu?**

**A falha que era do servidor de teste.** Na última bateria, dois roteiros acusaram "An unknown error occurred when fetching the script". O registro de rede do Edge mostrou conexão recusada: o servidor de teste divide o processo com quem dirige o navegador, com o computador ocupado fica até 3,5 s sem atender, e 80 pedidos não cabiam na fila de 64. Com 200, que é o máximo do Windows, nenhum foi recusado, nem com a parada provocada de propósito. O app já tratava certo: abre igual e não promete a cópia.

**O que as fotos mostraram depois.** Refeitas para conferir o anel de foco, acusaram que ele continuava lá, e no botão errado: onde o toque não põe o foco no botão, o segundo toque devolvia o foco ao primeiro. O conserto que parecia pronto também não alcançava as janelas nem o iPhone anterior ao iOS 18.4. Uma regra na folha de estilo cobre tudo e tirou código. **Refazer a foto depois do conserto é parte do conserto.**

**Defeitos plantados: 56, todos pegos.** Cinco passaram na primeira vez e mostraram furo no teste: termo próprio oferecido só quando nada foi achado, nome da família partido, família aberta sem nome no botão de voltar, parágrafo comprido que perde a linha ao virar e trava de 0,9 s. Reforçar o segundo achou um defeito de verdade: "caramelizado" partido com a letra a 150 e 200 %, em seis larguras. Outros dois plantados não mudaram nada: um trecho de código sobrava, e saiu; o outro é uma espera de dois quadros, mantida por cautela e escrita assim no comentário.

**Medido e recusado.** Desenhar só a parte visível do Histórico (`content-visibility`): de 422 para 405 ms na primeira abertura, de 265 para 306 na segunda.

**Evidência, no código final.** `tudo.py`: 59 roteiros, 0 falhas, 5 min. `decide_cmp.js`: 4.000 sessões nos 16 ramos, decisão, síntese, passos e confiança iguais aos da v2.26. `conclusao.js`: 50 de 50. `desenho.js`: sem desvio, menor contraste de texto 4,5. `comparar` e `atualizar`, dentro da bateria: dados, exportações e textos iguais, e sessões da v2.26 abertas sem mudança. Fotos das 33 telas em 390 × 844 e 768 × 1024, cada diferença explicada. `tempo.py`: abrir o app 146 → 146 ms, janela de termos 67,8 → 48,2, cada letra 16,8 → 10,7.

**Limites.** Tudo no Edge, com toque, teclado e aparelho simulados. A regra dos 7 dias vem da documentação do WebKit. Faltam iPhone, Android, tablet e leitor de tela de verdade.

**Próxima oportunidade.** Uma bancada inteira no tablet, com outra pessoa. Num iPhone: instalar levando o backup e conferir se o arquivo chega ao app Arquivos; se não chegar, mandar pela folha de compartilhar.

---

## 2026-12-23 · rodada 26 · v2.25 → v2.26 (`index.html`)

**Origem → entrega.** `index.html` v2.25 (md5 3c702a8a, commit local 144d043, não publicado; arquivado como `versoes/index_v2-25_3c702a8a.html`) → `index.html` v2.26 (md5 0646c33e). Commit 0bda07b, enviado em 23/12/2026 com a v2.27; esta versão não chegou a ficar no ar. `sw.js` não mudou.

**Pedido.** Auditoria multidisciplinar e evolução incremental do visual, da interface e do uso, com revisão independente, notas antes e depois e documentação cumulativa. Problemas, motivos, medidas, 23 notas, decisões e recusas estão em `DESIGN_EVOLUTION.md`; aqui fica o resumo.

**O problema.** O desenho da v2.24 estava bom, mas o app falhava com a mão: rolar a ficha dava nota, toques em rajada atravessavam telas até o mapa, a ação da configuração ficava no fim de uma página de quase 3.000 px. E falhava fora do tamanho padrão: 5 de 33 telas sem defeito com o celular deitado, 7 com a letra a 200 %.

**Mudança aplicada.** Ação sempre na barra, com o que falta escrito nela; o que se repete da última sessão chega recolhido; celular e tablet deitados em duas colunas; tudo que depende de caber responde à letra, não ao aparelho; toque repetido, rolagem, nome, termo e ficha protegidos; relógio que se zera e que não empurra nada.

| Medida | v2.25 | v2.26 |
|---|---|---|
| telas sem defeito, 11 tamanhos em pé e de computador | 18 a 20 de 33 | 33 |
| telas sem defeito, deitado ou com zoom | 5 de 33 | 33 |
| telas sem defeito, letra a 200 % | 7 e 8 de 33 | 33 |
| telas sem defeito, deitado e com letra ampliada | 4 a 5 de 33 | 33 |
| A/B sozinho: rolagens · palavras na tela | 3 · 910 | 1 · 761 |
| configuração repetida a 390 px | 3.089 px | 1.960 px |
| toque numa escolha, processador 4× mais lento | 120 a 168 ms | 144 a 184 ms |
| abrir o Histórico com 200 sessões, só o cálculo | 278 ms | 122 ms |

**Revisão independente.** Sete especialistas e um contestador sobre uma cópia congelada: 30 achados, todos reproduzidos e corrigidos, 13 deles criados por esta mesma rodada; mais quatro que só o contestador viu.

**O erro que só apareceu no fim.** A trava do toque repetido engolia o lembrete de bancada: quatro caixas tocadas, nenhuma marcada. Passou por todos os roteiros e apareceu ao medir de novo um caminho inteiro. Na mesma procura saíram dois que já existiam na v2.25: o toque duplo no × tirava dois itens da ficha e "Desfazer" devolvia um; e ampliar a tela com dois dedos sobre as réguas trocava as notas (4 virou 8, 6 virou 1). Agora todo botão ignora o segundo toque no mesmo lugar, menos o − e o +, e a régua só aceita toque e arrasto para o lado.

**O que só a comparação mostrou.** Com a letra a 150 e 200 %, a própria rodada tinha empurrado para fora da primeira tela o que antes cabia: as xícaras e "Sem preferência" no tablet, a primeira régua no celular. A auditoria não acusava, porque nada passava da borda; faltava perguntar o que se vê sem rolar. Três roteiros agora perguntam.

**Verificação que ficou.** De 12 para 55 roteiros, 57 com a versão anterior como base; `testes/tudo.py` roda todos em 4 a 8 minutos. Entraram: tela deitada, larguras entre um aparelho e outro, letra a 125, 150 e 200 %, zoom e espaçamento da norma; toques em rajada com hora marcada, réguas com um e dois dedos, relógio, retomada, recusas, avisos, ordem do Tab, cores forçadas, papel, histórico e toques ao acaso. `desenho.js` compara o documento do sistema visual com o código. Na penúltima bateria `girar` falhou uma vez. Reproduzido com o computador carregado, era o teste: ele media 200 ms depois de mudar o tamanho da tela, e o navegador às vezes leva mais de 1 s para desenhá-la. Agora espera a tela, não o relógio.

**Evidência, no código final.** 57 de 57 roteiros sem falha, com a v2.25 como base; `conclusao.js` 50 de 50; `decide_cmp.js` igual em 4.000 sessões; sessões feitas na v2.24, que está no ar, abrem iguais; 33 de 33 telas sem defeito em 34 combinações de tamanho e letra; 107 defeitos plantados, todos pegos.

**Limites.** Tudo no Edge, com toque e tamanho simulados. Faltam celular e tablet de verdade, Safari, leitor de tela, alto contraste do Windows, som e tela acesa.

**Próxima oportunidade.** A mesma das rodadas 24 e 25, agora com motivo: uma bancada inteira no tablet. É o que falta para qualquer nota passar de 8.

---

## 2026-12-22 · rodada 25 · v2.24 → v2.25 (`index.html` + `sw.js`)

**Origem → entrega.** `index.html` v2.24 (md5 550a8551, publicado; arquivado como `versoes/index_v2-24_550a8551.html`) → `index.html` v2.25 (md5 3c702a8a) e `sw.js`, novo. Commit 144d043, enviado em 23/12/2026 com a v2.27; esta versão não chegou a ficar no ar.

**O problema.** O rodapé dizia "Funciona sem internet" desde a v2.0, e nunca foi testado. Aberto, o app funciona até o relatório. Fechado, só reabria até 10 minutos depois do último carregamento, que é a validade do cache do GitHub Pages. Se o celular fechasse o app no meio de uma prova sem sinal, ele só voltava com a rede.

**Mudança aplicada.** `sw.js` guarda a página no aparelho. Rede primeiro, com limite de 3 s, como na agenda. O rodapé só faz a promessa depois de achar a cópia guardada.

| Situação | v2.24 | v2.25 |
|---|---|---|
| fechado, sem internet, mais de 10 min depois | não abre | abre, com a configuração pela metade no lugar |
| site com erro ou fora do ar | mostra o erro | abre a cópia |
| rede que não responde | continua esperando depois de 12 s | abre a cópia em 3 s |
| versão nova no ar, app reaberto em menos de 10 min | mostra a antiga | mostra a nova |

**Dois erros meus que o teste pegou.** Com o armazenamento do aparelho falhando, a primeira versão do `sw.js` impedia o app de abrir até com internet; agora a rede não depende da cópia. E exigir que a página **terminasse** em `</html>` prenderia o aparelho na versão antiga no dia em que alguém pusesse um comentário depois dele.

**Verificação que ficou.** `testes/semrede.py` (roteiro `semrede`): um site falso, em outro processo, que cai, trava, devolve erro, corta a página e publica versão nova; navegador fechado e aberto de verdade. Falhou na v2.24 antes de o código existir e acusou os 12 defeitos plantados.

**Medida que enganou.** Comparar o tempo total de abertura com o computador dividido com outra sessão deu +140 ms, depois 70 ms, depois o contrário. Medido passo a passo: 17 ms por abertura, 43 ms com o processador 6× mais lento. Nada foi otimizado por causa do número errado.

**Evidência, no código final.** 14 roteiros de `rodar.py` contra a v2.24 sem falha; `conclusao.js` 50/50; `decide_cmp.js` igual em 4.000 sessões; 33 telas em 390×844 e 768×1024 iguais às da v2.24, menos o número da versão.

**Limites.** Medido no Edge do computador. Falta ver no celular: abrir uma vez com internet, conferir a frase no rodapé, ligar o modo avião e reabrir.

**Próxima oportunidade.** A mesma da rodada 24: uma prova real com o app no celular e no tablet, anotando onde a mão hesita.

---

## 2026-12-22 · rodada 24 · v2.23 → v2.24 (`index.html`)

**Origem → entrega.** `index.html` v2.23 (md5 364faeef, publicado; arquivado como `versoes/index_v2-23_364faeef.html`) → `index.html` v2.24 (md5 550a8551). Commits 658a849 e 7fa3445. **Publicado em 22/12/2026**, a pedido.

**Pedido.** Revisão profunda do design visual, UI e UX, com sistema visual permanente.

**O problema.** 21 tamanhos de letra, 12 pesos, 14 raios e 144 de 265 espaços fora do passo de 4 px; caixa dentro de caixa (até 93 na biblioteca); a ação principal mudava de lugar; o relógio era o menor elemento da tela; no computador, uma coluna estreita solta.

**Mudança aplicada.** Conceito "a mesa vista de cima": círculo é xícara, tempo é régua, o resto é papel. Tokens, componentes e regras em `DESIGN_SYSTEM.md`; Inter e ícones Lucide embutidos; ação principal sempre na barra de baixo; todas as telas refeitas. Também: papel (11 → 7 páginas), alto contraste do sistema, teclado, e "Entre sessões" em tabela.

**Correções de comportamento.** "Adotar B" só é a ação principal com semelhança demonstrada (antes também aparecia com preparo destoado ou várias mudanças). "Sem dado" deixou de ser contado como fora do previsto. No papel, "O preparo destoou" sai com a marca.

**Última passada (olhar as fotos do código pronto).** Doze defeitos achados no olho, e mais alguns que as regras novas acusaram; todos corrigidos. O pior era regressão da própria v2.24: janela comprida abria no meio, com o título escondido. Também: aviso espremido em poucas letras por linha no computador; colunas em px que cortavam texto com a letra a 150 %; "maçã vermelha no léxico" lido como uma frase só.

**Verificação que ficou.** `aud.js` acusa palavra partida, opção cortada e janela que abre rolada. Roteiros novos em `rodar.py`: `acesso` (semântica das 33 telas), `teclado390` e `teclado768` (a A/B inteira sem tocar na tela). `fotos.py` tem sorteio e relógio fixos e `--contra`. Cada regra nova acusou um defeito plantado antes de entrar.

**Antes → depois** (33 telas, a mesma sessão, a mesma auditoria):

| Medida | 390×844 | 768×1024 | 1440×900 |
|---|---|---|---|
| telas sem defeito | 28 → 33 | 23 → 33 | 23 → 33 |
| tamanhos de letra | 16 → 9 | 18 → 8 | 18 → 8 |
| pesos · raios | 12 → 3 · 7 → 4 | 12 → 3 · 7 → 4 | 12 → 3 · 7 → 4 |
| caixas por tela | 18,8 → 9,9 | 18,8 → 9,9 | 18,8 → 9,9 |
| inícios de linha por tela | 6,5 → 2,8 | 4,6 → 2,7 | 4,6 → 2,4 |

"Criar próximo A/B" inteiro na primeira tela do relatório, em 48 sessões: 412×915 de 47 para 48; 390×844 de 41 para 45; 375×740 de 23 para 29.

**Evidência, no código final.** 13 roteiros de `rodar.py` contra a v2.23 sem falha (48 sessões com os mesmos dados e exportações); `conclusao.js` 50/50; `decide_cmp.js` igual em 4.000 sessões; 33 telas em 13 tamanhos, de 320×568 a 1920×1080, e a 150 % em 360×800 e 768×1024; 54 estados raros em 4 tamanhos. Com 48 sessões guardadas (medianas de 9): abrir o app 95 → 102 ms, histórico 31 → 48 ms, relatório 40 → 25 ms. O arquivo foi de 399 para 486 KB, por causa da letra embutida.

**Limites.** Tudo medido no Edge sem janela. Num Galaxy de verdade faltam: teclado virtual sobre os campos, TalkBack, área segura e toque com a mão molhada.

**Próxima oportunidade.** Uma prova real com o app no celular e no tablet, anotando onde a mão hesita. É o único dado que falta sobre ergonomia.

---

## 2026-12-21 · rodada 23 · v2.22 → v2.23 (`index.html`)

**Origem → entrega.** `index.html` v2.22 (md5 59c0b5bc, commit local 26bc3f6, não publicado; arquivado como `versoes/index_v2-22_59c0b5bc.html`) → `index.html` v2.23 (md5 no commit). Commit local; **não enviado**.

**Pedido.** Fazer aqui a tarefa do cartão "decisão em partes e conclusão congelada", o item 3 do roteiro estrutural da rodada 20 (E5 e E4).

**O problema.**
- A tela dividia "O que faço agora" recortando o texto da decisão por expressão regular: mudar a redação podia tirar a ação de perto dos botões.
- O relatório recalculava a decisão e a confiança a cada abertura. Uma regra nova numa versão futura mudaria a conclusão de sessões antigas sem aviso.

**Mudança aplicada.**
- **Decisão em partes.** `decide` devolve `partes` (ação, complemento, aviso do .alog) e um código do que foi decidido (`chave`, `complementos`). `decisao` é a junção das partes, com o texto de antes.
- **Conclusão gravada ao revelar** (`s.conclusao`), com a versão e a impressão dos dados lidos:
  - Dados iguais e regra nova: vale a gravada. O relatório avisa e só troca por escolha.
  - Dados novos: a conclusão é refeita, e o relatório e o resumo contam o que mudou, por quê e qual era a da revelação.
- **Ficha acrescentada depois de revelar (decisão).** Entra na análise e a conclusão é refeita, porque o dado é válido (quem prova segue às cegas). Mas fica dito que a ficha veio depois da revelação, mesmo quando a conclusão se mantém.
- **Sessões antigas** são gravadas quando o app abre, para a próxima mudança de regra não as alcançar.
- **Testes na pasta `testes/`.** Os roteiros ficavam numa pasta temporária do Windows, que foi limpa no meio desta rodada; foram recuperados e agora rodam juntos em cerca de 20 s, com o Edge sem janela.

**Refeito durante a rodada.** O primeiro desenho comparava as conclusões pelo texto: qualquer ajuste de redação numa versão futura faria todas as sessões antigas avisarem. O botão "Criar próximo A/B" também seguiria a regra nova com a decisão antiga na tela. As duas coisas foram trocadas antes dos testes.

**Muda na tela.**
- Quando a decisão tem uma frase só, a frase da previsão passa para depois dos botões, como nos outros casos.
- "Como cheguei à decisão" diz quando a conclusão foi gravada e com que versão.
- O JSON ganha `sessao.conclusao` e, em `analise.decisao`, `partes`, `chave` e `complementos`.

**Evidência.**
- **O mesmo texto da v2.22:** decisão, síntese, passos, próxima batelada e confiança iguais em 8.000 sessões geradas, nos 16 ramos (Node). Tela inteira do relatório com tudo aberto, campos, resumo, CSV, .md, JSON e Histórico iguais em 48 sessões (navegador), fora o que está em "Muda na tela". Controle negativo: contra a v2.20 a comparação acusa a diferença.
- **Conclusão gravada:** 48 casos no Node e 22 na tela, com três versões simuladas (só redação, corte da previsão, regra da preferência). Ficha que mantém e que muda a conclusão, preparo marcado e desmarcado, adoção, .alog importado depois, série interrompida, série da v1, conclusão malformada e com HTML num backup.
- **Da v2.19 publicada para a v2.23**, no mesmo aparelho: sessões iguais, série de triângulo e configuração pela metade continuam. 40 sessões antigas gravadas na abertura em 0,3 s, sem mudar `atualizadaEm`.
- **Roteiro:** 33/33 a 768×1024 e a 320×640, console limpo. "Criar próximo A/B" a 375×740: 682→734, também com o aviso de outra versão.
- **Duas abas:** em 30 de 30 vezes a segunda foi avisada, em até 0,3 s com o processador cheio, e não gravou por cima.

**Limites.**
- Medido no Edge sem janela, não num celular real.
- Uma conclusão gravada numa versão e lida noutra só foi testada com versões simuladas: a primeira mudança real de regra é que vai mostrar o aviso em uso.

**Próxima oportunidade.** Publicar e usar numa bancada de verdade. O app acumula quatro rodadas desde o que está no ar (v2.19), e os itens 4 a 7 do roteiro estrutural (fusão na restauração, transições puras, chave das versões arquivadas, reiniciar o relógio) rendem menos do que o que uma prova real vai mostrar.

---

## 2026-12-12 · rodada 22 · v2.21 → v2.22 (`index.html`)

**Origem → entrega.** `index.html` v2.21 (md5 607d73f0, commit local c10d536, não publicado; arquivado como `versoes/index_v2-21_607d73f0.html`) → `index.html` v2.22 (md5 no commit). Commit local; **não enviado**.

**Pedido.** Fazer aqui a tarefa do cartão "Triângulo OCR: gravação adiada e regras num lugar só", que são os itens 1 e 2 do roteiro estrutural da rodada 20.

**O problema.**
- **Gravação a cada toque:** o store inteiro era gravado a cada desenho de tela e a cada tecla ou passo de régua (`render` → `save(true)`). Com o histórico crescendo, digitar na ficha regravava tudo a cada letra.
- **Texto do relatório:** o que se digitava num campo do relatório só era gravado ao sair do campo (`change`). Fechar o app com o campo em edição perdia o texto.
- **Regras repetidas:**
  - "ficha que entra na análise" em 6 lugares e o corte Δ ≥ 1 em outros 6;
  - a janela de 8 a 14 min no OCRAN e na interface, e `NMAX` definido duas vezes;
  - três tabelas para os mesmos campos de torra digitáveis.

**Mudança aplicada.**
- **Gravação adiada:**
  - Ficha, rascunho da configuração e redesenho da mesma tela gravam 400 ms depois do último toque.
  - Grava na hora ao trocar de tela, nos `save()` explícitos e ao sair ou esconder o app (`pagehide`, `visibilitychange`), inclusive o campo do relatório ainda em edição.
  - Texto igual ao último gravado não é regravado.
  - **Conferência antes de gravar:** o app verifica se o aparelho ainda guarda o que esta tela gravou ou leu. Se outra aba ou janela gravou, para de gravar, mesmo sem o evento `storage`. Havendo mudança não gravada, oferece baixar o que está na tela.
- **Regras num lugar só:**
  - `REGRAS` no núcleo: ficha válida, corte e direção da mudança (com o texto "1 ponto"), janela e `NMAX`.
  - `CAMPOS_TORRA`: os campos digitáveis com rótulo, campo do .alog e dependências. Dela saem `emptyRoast`, `RFIELDS`, `ALOG_RF` e `ED_DEP`.

**Defeito achado no teste e corrigido.** Recarregar logo depois de um toque fazia a página nova parar de gravar em silêncio.
- A página que sai grava o pendente, e o Chrome entrega o evento `storage` à página nova da mesma aba, que já tinha lido e gravado por cima desse dado.
- O aviso de outra aba some na recarga seguinte, por isso o defeito passava despercebido.
- O evento agora passa pela mesma conferência do `save()`.

**Evidência (no navegador do app).**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas: 33/33 a 768×1024 e a 320×640, console limpo. "Criar próximo A/B" a 375×740: 662→714.
- **O mesmo texto de antes.** Base: 8 sessões montadas na v2.21 — 5 pares com .alog reais, previsão, "Não sei qual estava à esquerda", 1º crack e RoR editados à mão, e a demonstração com triângulo.
  - Comparado: a tela do relatório, o resumo, o CSV, a .md e o JSON de cada sessão, mais o CSV do histórico, o bloco "entre sessões" e a tela do Histórico.
  - Resultado: idêntico entre a v2.21 e a v2.22, exceto o número da versão impresso.
  - A captura repetida na mesma versão também sai idêntica.
- **Tabelas e regras** (Node, contra os literais da v2.21): `emptyRoast`, `RFIELDS`, `ALOG_RF`, `ED_DEP`, `foraEditados` em 330 combinações, corte e direção em 122 valores, estado da previsão em 186 casos. Tudo igual.
- **Gravação:**
  - 21 teclas seguidas na ficha: 0 gravação na hora e 1 depois de 400 ms. Régua com 31 passos: 1 gravação.
  - Tecla seguida de página escondida, e tecla seguida de `pagehide`: gravação na hora.
  - Recarregar logo depois de digitar a impressão livre ou de marcar as réguas do passo 1: nada perdido e nenhum aviso falso.
  - Campo do relatório digitado sem sair dele, seguido de recarga: texto, `mudancaEditado` e `atualizadaEm` gravados. Digitar e voltar ao mesmo texto não aplica nada.
  - Rascunho da configuração recarregado logo depois de digitar: volta como estava.
  - 6 trocas de tela sem mudar dados: 0 gravações.
  - Armazenamento cheio: aparece o aviso. Quando volta a caber, o aviso some e o dado é gravado.
  - Travar e confirmar a resposta do triângulo gravam na hora; "Água servida" grava 400 ms depois.
- **Duas abas:**
  - A aba 2 recebeu o aviso, e a tentativa dela não apagou o que a aba 1 gravou.
  - Gravação direta no aparelho, sem evento: o `save()` seguinte parou, manteve o dado da "outra janela" e ofereceu baixar o que estava na tela, com a alteração não gravada.

**Limites.**
- Medido no emulador; a outra aba foi simulada no mesmo navegador.
- Entre um toque que não troca de tela e a gravação há até 400 ms. Se o navegador cair nesse intervalo, sem `pagehide`, esse último toque se perde.
- As tabelas por campo do .alog (`CAMPOS_ALOG`, `MAPA`, `TORRA_XIC`, `ROT_AP` e os rótulos do resumo) continuam separadas: juntá-las mexeria em muita coisa por pouco ganho.

**Próxima oportunidade.** Os itens 3 a 7 do roteiro estrutural da rodada 20. O próximo é `decide` devolver as partes da decisão já separadas, sem a tela depender da redação, e congelar a conclusão ao revelar.

---

## 2026-12-12 · rodada 21 · v2.20 → v2.21 (`index.html`)

**Origem → entrega.** `index.html` v2.20 (md5 7072cd39, commit local 18f4110, não publicado; arquivado como `versoes/index_v2-20_7072cd39.html`) → `index.html` v2.21 (md5 no commit). Commit local; **não enviado**.

**Oportunidades.** A da rodada 20 (gravação adiada) é estrutural e fica para uma rodada própria; o cartão proposto foi retirado para não haver dois editores no `index.html`. A desta rodada vinha adiada desde a rodada 18: aprender, entre sessões, o que cada diferença de torra fez na xícara cega.

**Mudança aplicada.**
- **Histórico · "O que a torra fez na xícara, entre sessões"** (`OCRAN.aprendizado`, `aprendHtml`).
  - **Entram:** só sessões reais, reveladas, com ficha cega e os dois `.alog`.
  - **Agrupa:** pelas diferenças marcantes de torra B − A de `difsTorra`, com direção (DTR maior, DROP mais quente, carga mais fria, último ajuste de gás mais tarde…).
  - **Conta:** por eixo, as sessões em que B ficou 1 ponto ou mais acima ou abaixo de A, e a escolha pelo objetivo.
  - **Juntas:** diferenças que vieram sempre nas mesmas sessões formam um bloco só ("Vieram juntas: a ficha não separa o efeito de cada uma"); em sessões diferentes, mostrar blocos com os mesmos números pareceria vários achados independentes.
  - **Também mudou:** cada bloco diz o que mais mudou nas mesmas sessões (as 3 mais frequentes, "e mais N").
  - **Rastro:** lista as sessões com os valores de B − A.
  - **Aviso:** associação entre sessões, não causa nem teste.
- **Histórico:**
  - Busca a partir de 5 sessões, sem acento, por código, objetivo, mudança, lote ou data, com contagem.
  - A linha de cada sessão mostra "previsão: X de Y na direção prevista".
- **Dupla no "Embaralhar sem olhar":** a espera do segundo provador avisa quando a xícara já esfriou ("A primeira ficha começou aos 8 min; agora são 15 min desde a água…").

**Evidência (no navegador do app).**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas: 33/33 a 768×1024 e a 320×640. Console limpo.
- **Entre sessões** (5 comparações com `.alog` reais: 342 × 343, 349 × 350, 344 × 345, 359 × 360, 355 × 356):
  - O bloco "torra mais longa · desenvolvimento mais longo · DTR maior · DROP mais quente" (2 sessões) diz "Vieram juntas" e "também mudou: RoR menor no 1º crack (2 de 2)".
  - "Carga mais fria" e "RoR menor no 1º crack" (3 sessões cada) mostram o que mais mudou nas mesmas sessões.
  - A sessão de demonstração fica fora.
  - Sem nada passando da borda a 375 e a 320 px.
- **Busca:**
  - "359" → 1 sessão; "teste 342" (mudança) → 1.
  - "doçura" acha "Mais doçura" sem depender de acento; "zzz" → "nenhuma sessão com esse texto".
- **Previsão no Histórico:** "previsão: 0 de 2 na direção prevista" na linha da sessão.
- **Dupla:** com a água há 15 min e a primeira ficha aos 8, o aviso aparece na espera.

**Limites.**
- O corte de 1 ponto e "diferença marcante" seguem as regras do app.
- Com poucas sessões o bloco diz pouco, e o texto diz isso.
- O agrupamento usa só o que os `.alog` mediram; o texto livre de "O que mudou" não entra.
- Medido no emulador.

**Próxima oportunidade.** O roteiro estrutural da rodada 20, a começar pela gravação adiada (descarga ao sair) e pelas regras num lugar só.

---

## 2026-12-12 · rodada 20 · v2.19 → v2.20 (`index.html`)

**Origem → entrega.** `index.html` v2.19 (md5 320aa95e, igual ao publicado; arquivado como `versoes/index_v2-19_320aa95e.html`) → `index.html` v2.20 (md5 no commit). Commit local; **não enviado**.

**Pedido.** "Nos sinais observáveis, melhore o sistema de cadastramento de sinais. Se eu cadastrar um sinal e desistir, não consigo excluir depois. Examine além disso toda questão estrutural do aplicativo."

**O problema dos sinais.**
- Um sinal escrito em "outro sinal" não tinha como sair. A linha dele só tinha "quando?" e "intensidade".
- A única saída era "Nenhum percebido", que apagava sem aviso todos os sinais daquela posição.
- Os sinais da lista saíam com um novo toque, mas nada mostrava isso.
- Os selects eram ligados pelo nome, e o mesmo sinal podia entrar duas vezes.

**Exame estrutural.** Dois revisores independentes leram a v2.19 inteira (provas em Node, sem navegador): um pela reversibilidade e pelos fluxos, outro pelos dados, pelo estado e pelo código.
- 14 achados de fluxo (F1–F14) e 8 de dados (D1–D8), alguns em comum.
- 10 itens de dívida estrutural (E1–E10), com um roteiro.
- Cada defeito foi conferido no código antes de corrigir.

**Mudança aplicada.**
- **Sinais:**
  - Todo sinal marcado tem linha com quando, intensidade e ✕.
  - Remover e trocar para "Nenhum percebido"/"Não avaliado" mostram "Desfazer" por 6 s; o mesmo vale para os descritores.
  - O sinal da lista mostra ✓ quando marcado.
  - O texto igual a um da lista marca o da lista (sem acento); repetido não entra.
  - Enter anota; os selects são ligados pelo índice.
  - "Percebi algo" sem sinal vira "não avaliado" ao travar.
- **Fluxos:**
  - "Qual fundo estava à esquerda" virou escolher e confirmar, com "Voltar sem virar" enquanto alguém ainda pode provar. A nova opção "Não sei qual estava à esquerda" deixa as fichas do par guardadas e fora da análise (`semLado`), em vez de forçar um palpite.
  - Quem viu o mapa ou já travou ficha nas xícaras da mesa recebe par novo (`fichaNoPar`), com o aviso certo ("já provou" ou "viu o mapa").
  - A entrega sempre oferece "Descartar esta ficha". Retomar uma ficha em andamento passa pela entrega, e "Sou X" volta ao mesmo passo.
  - O começo da ficha tem "Voltar sem nova ficha" ou "Voltar às rodadas concluídas".
  - A adoção só é gravada quando o próximo A/B trava.
  - "Remover .alog de X" (o digitado fica).
  - "Encerrar como incompleta" (série da v1) pede confirmação.
  - O nome digitado só vira avaliador com a ficha travada.
  - O preparador só vale no modo dedicado.
  - Descritor repetido não entra; a escolha pelo objetivo desmarca com novo toque.
  - Sair da configuração pergunta também quando só há idades, torra digitada ou previsão.
- **Dados:**
  - A variante e a mudança gerada da próxima batelada acompanham a decisão atual (`mudancaEditado` protege texto seu).
  - "Acrescentar ficha" retoma a ficha pendente em vez de abandoná-la, e o fundo resolve só as fichas do par na mesa (`ladoDoPar`).
  - Série completa não oferece "Interromper".
  - Duas abas: quando a outra grava, esta para de gravar e pede recarga (evento `storage`).
  - O modo só leitura não cria sessão que se perderia, e a cópia de dados ilegíveis pode ser baixada.
  - O DTR sai junto quando o desenvolvimento foi editado.
  - `navigator.storage.persist()` na abertura.
  - Lembrete do último backup no Histórico (`ST.ultimoBackupEm`).
  - Memória para `nSmallPd`.
  - A sessão guarda `app` (versão que criou) e `reveladoCom`.
  - Encerrar a série da v1 também marca `desc.revelada`.
  - No Início, uma série completa aparece como "rodadas concluídas · falta revelar".

**Evidência (no navegador do app).**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas (agora confirmando o fundo): 33/33 a 768×1024 e a 320×640. Primeira tela a 375×740: "Criar próximo A/B" em 682→734. Console limpo.
- **Sinais:**
  - "mofo leve" anotado sai no ✕ e volta com Desfazer.
  - "Papel" + Enter marca o da lista; "MOFO LEVE" é recusado como repetido.
  - "Nenhum percebido" com 2 sinais tem Desfazer.
  - Linhas de 667×52 no tablet; ✕ de 52×52 no celular.
- **Fluxos:**
  - Na dupla, o fundo só vale depois de "Confirmar: fundo 2 à esquerda" (2 fichas → BA).
  - A Ana de novo e a Ana (que viu o mapa) como quem prova: os dois casos sorteiam de novo (1→2, 2→3).
  - A ficha da Carla descartada antes de revelar volta à tela "Ficha travada", e Carla não entra nos avaliadores.
  - Recarregar no passo 2 leva à entrega ("Continuar a ficha") e volta ao passo 2.
  - A/B + triângulo: sem "Interromper" na série completa, e "Voltar às rodadas concluídas" funciona.
  - Adoção: tocar e desistir não grava; a semelhança 0/6 adotada fica gravada só ao travar OCR 802 × OCR 803.
  - Remover o `.alog` mantém a cor digitada.
- **Dados:**
  - A preferência passada para A zera a variante e a mudança gravadas.
  - O evento `storage` mostra o aviso, e "Travar" é recusado em só leitura.
  - O lembrete de backup passa a "hoje" depois de baixar.
  - "Não sei" → "1 ficha ficou fora da análise".
  - A série da v1 é encerrada com confirmação, e a chave da v1 fica intacta.

**Não feito (roteiro estrutural, em ordem).**
1. Gravação adiada (E1): hoje o store inteiro é gravado a cada desenho e a cada tecla; o plano é gravar ~400 ms depois e descarregar em `pagehide`.
2. Regras num lugar só (E7): o critério de "ficha válida" está em 6 lugares e o corte Δ ≥ 1 em 5; há seis tabelas de campos de torra.
3. `decide` devolvendo as partes da decisão já separadas, sem a tela depender da redação (E5), e congelar a conclusão ao revelar (E4).
4. Fusão por sessão com `rev` e registro de apagadas na restauração (E3, F14).
5. Módulo puro de transições com testes em Node, e OCRAN sem `window` (E6).
6. As versões arquivadas em `versoes/` usam a mesma chave do armazenamento (E9): abrir uma delas no aparelho grava com regras antigas.
7. Reiniciar o relógio (F13).

**Limites.** Medido no emulador; o evento de duas abas foi simulado. O roteiro estrutural (1–7) muda a forma de gravar e precisa de rodada própria.

**Próxima oportunidade.** Item 1 do roteiro (gravação adiada com descarga ao sair), que também protege o texto digitado no relatório quando o app fecha.

---

## 2026-12-08 · rodada 19 · v2.18 → v2.19 (`index.html`)

**Origem → entrega.** `index.html` v2.18 (md5 9918f8cf, commit local 373ced4, não publicado; arquivado como `versoes/index_v2-18_9918f8cf.html`) → `index.html` v2.19 (md5 no commit).

**Origem dos problemas.** A revisão independente da v2.17 (quatro frentes, dois verificadores por achado) terminou em segundo plano: 23 achados. R1–R3 já estavam corrigidos e foram refutados. Dos outros 20, o relato de teste (o clique real que a trava contra toque duplo engole) não pede mudança no app, e 2 repetiam outros. Sobraram 17 correções, várias de defeitos já publicados na v2.17.

**Mudança aplicada.**
- **Ficha presa (alta).** Uma ficha acrescentada depois de revelar e abandonada levava Abrir e Retomar sempre de volta a ela, sem saída.
  - Agora "Abrir" leva a sessão revelada ao relatório.
  - O relatório mostra "Ficha de X em andamento", com Continuar e Descartar (com confirmação).
  - A tela de entrega dessa ficha também tem "Descartar esta ficha".
- **Restauração.** Abrir o relatório mudava `atualizadaEm`, e a restauração passava a preferir a cópia errada. Os campos derivados acompanham a regra sem `touch(s)`.
- **Critério antigo.** Só o texto exato gerado pela v2.17 ("… sucesso se a direção se repetir…") vira "Reobservar"; critério escrito à mão fica.
- **Gás e ar editados: uma regra só.** A comparação usa os passos do `.alog`, com "confira". Só o 1º crack editado tira a fase depois do 1C.
- **Valores derivados.** Com 1C, DROP ou RoR corrigidos à mão, dev, DTR, total e RoR por fase saem marcados "do arquivo; depende de campo editado à mão", na tabela e no resumo. O gás sai sem rótulo de fase.
- **Importações da v2.16.** Voltar ao texto original do gás ou do ar tira a marca "editado".
- **Mesmo dia.** Agora pela data do calendário; com menos de 24 h entre dias diferentes, diz as horas.
- **Fase anotada.** O "(fase: carga / pré-aquecimento)" da próxima batelada não conta mais como carga declarada.
- **Repetir.** "Repetir este A/B" não liga mais a sessão nova ao "Combinado antes".
- **Toques e foco:**
  - Digitar o n e tocar noutro controle: o toque vale e o teclado não reabre.
  - Remover um avaliador leva o foco ao próximo ×.
  - O n que veio da sessão anterior aparece como plano de um toque ("9 tríades (anterior)").
  - "Água servida" fica no rodapé fixo, junto de "Xícaras na mesa".
  - A prévia do `.alog` abre no topo, com o aviso de substituição à vista e os botões fixos.
  - A linha de descritores na primeira tela ocupa uma linha.
  - Com mais de 3 eixos previstos, a primeira tela mostra a contagem e só os que falharam.

**Evidência (no navegador do app).**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas: 33/33 a 768×1024 e a 320×640. Console limpo.
- **Ficha presa:** Abrir vai ao relatório com o aviso. Continuar leva a "Entregue o tablet para Carla". Descartar remove só a ficha não travada; a de Ana fica, e o Início volta a "Nenhuma sessão aberta".
- **Restauração:** `atualizadaEm` = 1700000000000 antes e depois de abrir o relatório.
- **Critério:** o texto gerado pela v2.17 foi trocado; "… Observar: só o final, mais longo", escrito à mão, ficou.
- **Gás e mesmo dia** (`.alog` reais):
  - 342 × 343 com o gás de B editado: o gás não vai para "fora", e a fase depois do 1C vem dos eventos.
  - "23 h e 8 h do dia seguinte" → "torras em dias diferentes, 9 h de diferença".
- **Valores derivados:** 1C de B corrigido para 9:50; dev e DTR saem marcados na tabela e no resumo.
- **Celular:**
  - Prévia a 375×667: aviso em 173→293, "Aplicar" em 552→604.
  - Montagem a 375×667: "Água servida" e "Xícaras na mesa" visíveis, na A/B e no triângulo.
  - Primeira tela a 375×740: "Criar próximo A/B" em 682→734.

**Limites.** Medido no emulador. O caminho de toque no n foi simulado por eventos, não com o dedo. A revisão olhou a v2.17; a previsão da v2.18 não passou por revisão independente.

**Próxima oportunidade.** Juntar as previsões no Histórico por mudança. Seguem abertos: uma A/B real na bancada, a fonte aumentada no celular real, a 2ª ficha mais fria na dupla e o limite de carga (3 °C) com o operador.

---

## 2026-12-07 · rodada 18 · v2.17 → v2.18 (`index.html`)

**Origem → entrega.** `index.html` v2.17 (md5 7ef127c7, igual ao publicado; arquivado como `versoes/index_v2-17_7ef127c7.html`) → `index.html` v2.18 (md5 no commit). Commit local; **não enviado**.

**Oportunidade da rodada 17.** Dos itens abertos, só um dava para fazer sem a bancada: avisar quando a preferência contradiz o objetivo. Ler o objetivo em texto livre seria frágil ("melhor finalização" não diz direção de intensidade). Por isso o app agora pede o efeito esperado de forma explícita, antes da prova.

**Mudança aplicada.**
- **Configuração:** bloco opcional "O que você espera em B?", com os 6 eixos da ficha em menos · igual · mais.
  - Tocar de novo desmarca; o título mostra o resumo.
  - Fica fechado por padrão e some em "Só triângulo".
  - Trava com o plano (`s.par.previsto`) e nunca aparece nas telas de prova.
- **Conferência:** `OCRAN.previsao(s)` compara cada eixo com a média das fichas (Δ ≥ 1 = mudança). Estados: na direção prevista · contra · mudou (quando o previsto era igual) · não apareceu · sem dado.
- **Relatório:**
  - Linha "Previsto: … ✓/✗" na primeira tela.
  - Contagem na linha "Na xícara".
  - Números em "Na xícara, lado a lado".
  - Passo próprio em "Como cheguei à decisão".
- **Decisão:** uma frase por caso, depois dos botões. Casos: B escolhido com a previsão contrariada, em parte ou sem aparecer; A escolhido com a previsão confirmada ou falha; nada apareceu. É hipótese de trabalho e não decide no lugar da preferência.
- **Repetir:** "Repetir este A/B" e "torrar B de novo" preenchem a previsão com o que a ficha mostrou e dizem de onde veio. Uma mudança nova começa sem previsão.
- **Exportações e restauração:** resumo ROAST_HISTORY, nota .md, CSV, JSON e coluna nova no Histórico. A restauração limpa previsões malformadas.
- **Demonstração:** traz uma previsão de exemplo (limpeza ↑, doçura =, corpo =).
- **Primeira tela:** "Observação prática" e "Observação de bancada, não é teste" diziam o mesmo em duas linhas; agora é "Observação prática · não é teste".
- **Configuração:** os blocos recolhidos (preparo, torra, regra) ficam como a pessoa deixou depois de um toque.

**Evidência.**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas: 33/33 a 768×1024 e a 320×640. Console limpo.
- **O caso em aberto** (A/B 349 × 350, objetivo "Mais doçura sem perder acidez", previsão doçura ↑ e acidez =, B preferido com doçura −2):
  - A primeira tela mostra "Previsto: acidez = ✗ · doçura ↑ ✗".
  - A decisão diz "0 de 2 na direção prevista (acidez = mudou, doçura ↑ não). OCR 350 foi escolhido, mas não pelo que se previu: veja nos descritores…".
  - "Criar próximo A/B" fica em 683→735, visível a 375×740 (sem previsão, na v2.17: 685→737).
- **Frases:** 8 combinações de previsão × preferência numa cópia da sessão; cada uma dá a frase do seu caso.
- **Bloco na configuração:**
  - 375 px: botões 56×52, bloco aberto 596 px.
  - 320 px: nome em cima, botões 71×52.
  - Tablet: duas colunas, botões 63×52, 340 px.
  - Cada toque mantém o botão no mesmo lugar (117→117) e com o foco.
- **Repetir:** a previsão chega como "acidez ↓ · doçura ↓ · corpo ↓", com a nota de origem.
- **Restauração:** `{docura: 'muito', foo: 'mais', limpeza: 'igual'}` vira `{limpeza: 'igual'}`; previsão em texto ou em lista sai.
- **Exportações:** resumo, CSV, .md, JSON e Histórico levam a previsão.
- **Demonstração:** "2 de 3 na direção prevista… A mudança mexeu também em corpo (−1), fora do previsto…".

**Limites.**
- O corte de 1 ponto é regra do app (o mesmo do "Reobservar"), não da norma. Com uma ficha, 1 ponto pode ser ruído.
- Na dupla, quem prova não deve ver a previsão. O app avisa, mas não impede: a configuração fica no mesmo tablet.
- A 320/360 px, o bloco aberto é longo (cerca de 800 px).
- Medido no emulador.

**Próxima oportunidade.** Juntar as previsões no Histórico por mudança (ex.: "gás depois do 1C: 3 sessões, limpeza ↑ em 2"), para aprender o que cada decisão de torra faz na xícara do Atilla. Seguem abertos: uma A/B real na bancada (tempo, receita, retomada no tablet), a fonte aumentada no celular real, a 2ª ficha mais fria na dupla e o limite de carga (3 °C) com o operador.

---

## 2026-12-06 · rodada 17 · v2.16 → v2.17 (`index.html`)

**Origem → entrega.** `index.html` v2.16 (md5 80741a7f, igual ao publicado; arquivado como `versoes/index_v2-16_80741a7f.html`) → `index.html` v2.17 (md5 no commit). Commit local; **não enviado**.

**Pedido.** Especificação longa do usuário: importar os dois .alog, A/B cega como caminho principal, triângulo opcional com plano escolhido, decisão para o Atilla e teste pelo fluxo real de uso.

**Oportunidade da rodada 16.** Fonte do sistema aumentada no celular real: depende do aparelho e segue aberta.

**Auditoria.** Cinco frentes (.alog, A/B, triângulo, relatório, robustez), com verificação adversarial de cada achado. Resultado: 36 lacunas confirmadas (5 altas), 2 refutadas e 53 itens que já funcionavam.

**Mudança aplicada.**
- **.alog:**
  - Edição manual com origem própria ("editado à mão", `torra.X.editados`). O campo sai do Δ e vai para "Fora da comparação".
  - Nota de gás/ar no nome do arquivo vira pista, não café.
  - Unidades diferentes bloqueiam os Δ de temperatura.
  - Ordem CHARGE < 1C < DROP conferida por índice e por tempo; uma secagem fora de ordem só descarta o fim da secagem.
  - A prévia avisa o que vai substituir.
  - Conferência contra os valores que o Artisan calculou (carga, BT no 1C, secagem, perda).
  - Anotações do Artisan visíveis, sem interpretar.
- **A/B:**
  - Receita na montagem, só para quem prepara.
  - O modo sozinho avisa que o cegamento é só de tela.
  - "Repetir este A/B" (outro dia ou outra pessoa).
  - Fase no termo livre.
  - Próxima ficha por pessoa.
  - Tempo da linha A/B pela mediana medida.
  - Lembrete de bancada próprio do modo sozinho.
- **Triângulo:**
  - Plano escolhido de propósito (`planoEscolhido`).
  - Tabela de semelhança com a regra que será travada.
  - Aviso ASTM E1885 antes da coleta.
  - Limiar das rodadas planejadas numa série incompleta.
  - pd < 25 % sem desenho de semelhança descrito como limite de pd.
  - Total da sessão A/B + triângulo.
- **Relatório:**
  - Gás e ar na associação torra × xícara.
  - `relacoesXicara` (doçura, finalização e aroma).
  - `alternativas` (descanso, lote e preparo, cada uma com o dado que decide).
  - Secagem, Maillard e RoR por fase.
  - Fase da próxima mudança.
  - Mesma idade pós-torra em "Manter".
  - Descritores de A e B na primeira tela.
  - Próxima batelada resumida.
- **Robustez:**
  - Retomada da ficha acrescentada depois de revelar.
  - CSV sem fichas de lado pendente e com a confiança na A/B.
  - Restauração que confere a sessão inteira e o `importado`.
  - Confirmação antes de descartar o rascunho.

**Revisão independente.** Só a frente de regras terminou; as de lógica e de interface pararam com o reinício da sessão. Três achados, conferidos e corrigidos:
- R1: editar o texto do gás ou do ar apagava o aviso de decisão fora do plano. Agora a comparação usa os passos do .alog e diz "texto de B editado à mão: confira".
- R2: "Observar … sucesso se a direção se repetir" fazia de um Δ de intensidade um critério de sucesso, mesmo contra o objetivo. Agora o critério é o objetivo, e os eixos ficam em "Reobservar: … — conferir se a diferença se repete; intensidade não é qualidade". A linha rápida mostra os dois separados.
- R3: "Repetir este A/B" ignorava a adoção registrada. Agora some quando há `s.adocao`, e a ação também confere.

**Achados no teste pelo fluxo (corrigidos).**
- Cada toque de opção na configuração voltava a tela ao topo (scrollY 536 → 0). Agora `vSetupKeep` mantém o controle tocado no mesmo lugar, com o foco: topo 341→341 e 329→329 nos toques medidos.
- A recusa do "Travar" não aparecia no celular (defeito antigo, mais frequente agora com a escolha do plano): a página ia ao topo e a mensagem ficava a 3.741 px. Agora a mensagem recebe o foco e fica centralizada logo acima do botão (485→550 px, botão 570→630 px, a 375×740).
- Sessões de teste geravam "0 min (medido)": `medidasAB` ignora medidas abaixo de 5 min.

**Evidência.**
- **Roteiro.** `node --check` ok. Roteiro de 33 telas: 33/33 a 768×1024 (duas vezes, a última depois de todas as correções) e a 320×640. Console limpo. Uma configuração nova abre em "Comparação cega A/B".
- **Primeira tela a 375×740** (A/B sozinho, 349 × 350): "Criar próximo A/B" visível em 685→737; "Critério:" e "Reobservar:" separados; nenhum "sucesso se".
- **.alog reais 342 × 343** (só o gás difere):
  - A configuração avisa. Editar o gás de B dá origem "editado" e o aviso continua, com a nota.
  - O relatório diz "Atenção: … gás no fim: A 7,5 mbar · B 5 mbar (passos do .alog; texto de B editado à mão: confira)". A tabela mostra "editado à mão (arquivo: …)" e "Fora da comparação: gás".
  - Resumo ROAST_HISTORY, .md e CSV coerentes, com a confiança.
- **Arquivos inválidos** (texto qualquer, vazio, `__import__`): recusados com o motivo, nada executado, A e B intactos. Cancelar a prévia preserva tudo. O rascunho com os dois .alog volta depois de recarregar.
- **Dupla no "Embaralhar sem olhar":** receita só na montagem; a ficha da Ana mostra só Esquerda/Direita; recarregar no passo 2 volta ao passo 2, com o relógio seguindo.
- **Triângulo de 6 tríades** (dedicado):
  - Sem escolher o plano, o "Travar" recusa.
  - Com o plano, 2 de 6 → "Inconclusivo · Limitada … até 59 % ainda poderiam distinguir", sem dizer que são iguais.
  - Semelhança com n = 6 mostra antes de travar: "≤ 0 acertos; chance 9 %; para 80 %, use n = 39".
- **Backup** com a sessão editada e 3 sessões malformadas:
  - Prévia: 3 entram, 2 ilegíveis, 1 importação .alog ilegível sai.
  - Depois de restaurar, o gás de B continua "editado", com a marca.
  - A sessão que perdeu o .alog de A abre ("Só B tem .alog importado").
- **Adoção registrada:** "Repetir este A/B" some.
- **Toques** (A/B sozinho, da montagem ao relatório): 27, sem contar o texto livre, o lembrete e o "Travar".

**Limites.**
- Tudo foi medido no emulador do app, não no tablet da bancada.
- A revisão independente cobriu só as regras.
- O tempo de bancada só se calibra com comparações reais (≥ 5 min).
- Não há aviso quando a preferência contradiz a direção do objetivo na ficha (ex.: objetivo "mais doçura", B preferido com doçura −2).

**Próxima oportunidade.** Uma A/B real na bancada com os .alog do dia, para medir o tempo, conferir a receita na montagem e a retomada no tablet. Seguem abertos: a fonte aumentada no celular real, a 2ª ficha mais fria na dupla, o limite de carga (3 °C) com o operador e o aviso de preferência contra o objetivo.

---

## 2026-12-06 · rodada 16 · v2.15 → v2.16 (`index.html`)

**Origem → entrega.** `index.html` v2.15 (md5 41ea1a49, igual ao publicado; arquivado como `versoes/index_v2-15_41ea1a49.html`) → `index.html` v2.16 (md5 no commit). Commit local; **não enviado**.

**Oportunidade da rodada 15 (confirmada).** Cenário 349 × 350, sozinho, preferência por B e aviso de carga não declarada, a 375×740. Na v2.15, "O que faço agora" era um parágrafo de ~15 linhas (570→978 px): conclusão, próxima batelada, "Para saber se…" e "Atenção: os .alog…". O "Criar próximo A/B" ficava em 992→1044, fora da primeira tela.

**Mudança aplicada.**
- `partesDecisao(D.decisao)` divide só na tela, em três partes:
  - **Ação:** as 2 primeiras frases e qualquer frase que fale do **controle**, para "A segue como controle" ficar antes do "Adotar B". Fica no `#rDecisao`.
  - **Complemento:** o resto, como "Para saber se a diferença é perceptível…", em `#rDecMais`, depois dos botões.
  - **Aviso do .alog:** "Atenção: …" e "Para isolar…", em `#rAtencao` (nota de atenção), também depois dos botões.

  Tudo continua visível no veredito. Resumo, .md, CSV e JSON seguem com `D.decisao` inteiro.
- No celular: a ação a 16 px e com menos margem, e o veredito com padding um pouco menor.

**Evidência (375×740, mesmo cenário).**
- Ação 567→679 px; "Criar próximo A/B" **685→737, visível** (antes 992→1044). O aviso fica logo abaixo dos botões, dentro do veredito.
- Semelhança demonstrada com aviso: "OCR 349 segue como controle até você decidir." continua antes dos botões de adoção (que ficam aos 802 px: a regra vale mais que caber).
- Triângulo sem .alog: ação sem partes extras.
- Tablet 768×1024: ação, botão e aviso sem rolar.
- Roteiro de 33 telas: 33/33 a 320×640 e a 768×1024. O resumo exportado mantém a decisão inteira. Console limpo.

**Limites.** A folga é pequena: decisões mais longas, telas menores que 740 px ou fonte do sistema aumentada podem empurrar o botão de novo para baixo. Medido no emulador.

**Próxima oportunidade.** Conferir no celular real com a fonte do sistema aumentada (acessibilidade do Android/iOS), que alarga todo o texto. Seguem abertos: a 2ª ficha mais fria na dupla e o limite de carga (3 °C) com o operador.

---

## 2026-12-06 · rodada 15 · v2.14 → v2.15 (`index.html`)

**Origem → entrega.** `index.html` v2.14 (md5 3a628fb0, igual ao publicado, feito por outra sessão; arquivado como `versoes/index_v2-14_3a628fb0.html`) → `index.html` v2.15 (md5 no commit). Commit local; **não enviado**.

**Base conferida.** As oportunidades da rodada 14 (instalação no celular real; paleta no Brew) dependem do aparelho ou são de outro projeto. Antes de escolher, o roteiro de 33 telas e janelas (scripts de auditoria da rodada 13) rodou na v2.14: 33/33 a 320×640. Um falso positivo (o `<g>` do escudo com `clip-path`) foi corrigido no auditor, que passou a medir o SVG inteiro.

**Problema reproduzido (v2.14, 375×740).** A regra "o relatório responde três perguntas na primeira tela" não valia no celular. "O que faço agora" começava aos 671 px (A/B) e aos 675 (triângulo real), com 0 a 2 linhas visíveis. A causa era "Quanto os dados sustentam": no A/B, cinco linhas de ressalvas empurravam a decisão. Também a preferência aparecia como "OCR 350 1 · OCR 349 0 · sem preferência 1" (B antes de A, números soltos) e a descrição repetia o código de B em cada diferença.

**Mudança aplicada.**
- `porqueHtml`: na confiança ficam à vista a 1ª frase (o dado que sustenta) e "Vale para estes avaliadores…". As demais ressalvas vão para "Limites desta leitura" (`details.conf-mais`, alvo de 52 px, aberto na impressão), e só quando passam de 80 caracteres; uma frase curta fica à vista. Resumo, .md, CSV e JSON continuam com o texto inteiro.
- Preferência em ordem A → B com o papel: "OCR 349 (A): 0 · OCR 350 (B): 1 · sem preferência: 1" (relatório, síntese e resumo ROAST_HISTORY).
- Descrição com B nomeado uma vez: "OCR 350: mais doçura (+1,5) · …".
- No celular (≤ 620 px): assinatura do topo, veredito e lista "O que percebi" com margens e corpo um pouco menores. A marca não mudou.

**Evidência (375×740).**
- A/B: decisão aos 671 → **540** px, com 7 linhas visíveis.
- Triângulo real (5/6, duas fichas): 675 → **622** px, 4 linhas visíveis.
- Demonstração (com a faixa de 64 px): 865 → 783 px, ainda fora da primeira tela.
- Tablet 768×1024: as três respostas e o "Criar próximo A/B" (até 783 px) sem rolar.
- Roteiro de 33 telas: 33/33 a 320×640 e a 768×1024. Console limpo.

**Limites.** O "Criar próximo A/B" segue abaixo da primeira tela no celular (835–865 px): a decisão escrita vem antes. Uma decisão longa (com a frase de atenção do .alog) ocupa 6 a 11 linhas.

**Próxima oportunidade.** No celular, a decisão longa do A/B com aviso do .alog (cenário 349 × 350) poderia separar a ação ("manter o controle / repetir B") do aviso, com o botão logo depois da ação. Seguem abertos: conferir no celular real e a 2ª ficha mais fria na dupla.

---

## 2026-11-19 · rodada 14 · v2.13 → v2.14 (`index.html`) · marca e ícones

**Origem → entrega.** `index.html` v2.13 (md5 9e46fec0, arquivado como `versoes/index_v2-13_9e46fec0.html`) → `index.html` v2.14 + `icon.svg`, `icon-32.png`, `apple-touch-icon.png`, `icon-192.png`, `icon-512.png`, `manifest.webmanifest`, `marca/gerar_icones.py`. Commit local; **não enviado**. Pedido do usuário: refinar a marca atual ("falta acabamento… sem simetria, sem design, gestalt"); escolheu a proposta A · Refinada entre três (prancha comparativa).

**Problema (v2.13).**
- Geometria: triângulo não equilátero (base 304, lados 312); xícara de cima invadia o traço em 4 px, as de baixo a 1 e 13 px da borda; conjunto das xícaras 11 px fora do centro do triângulo; xícara diferente no canto, sem eixo de simetria; cantos arredondados (rx 116) embutidos, que o iPhone arredonda de novo.
- Instalação: ícones e manifesto eram gerados no navegador a cada abertura (canvas → data URL; manifesto em `blob:`). `start_url: '.'` relativo a um `blob:` não resolve, e o Chrome no Android tende a não aceitar esse manifesto para instalar.

**Mudança aplicada.**
- Marca A: triângulo equilátero (R 170, traço 26, cantos redondos) com centroide em y = 256 + R/8 (centro óptico); xícaras num triângulo concêntrico, r 32,41, folga 16,2 px igual entre xícaras e até o traço; xícara cobre (a diferente) no topo, no eixo. Fundo inteiro (sem cantos) com luz radial suave no alto. Ponto mais distante a 194,6 px do centro (zona segura do maskable: 204,8).
- Favicon de 32 px com geometria própria (R 200, traço 34, folga = 0,9 r): na geometria A as xícaras creme se fundiam em 32 px. A marca da barra superior (30 px) usa essa mesma geometria, sem fundo.
- Arquivos reais em vez de gerados: `<link rel="manifest" href="manifest.webmanifest">`, `icon-32.png`, `apple-touch-icon.png` (180). O manifesto declara 192/512 (`any`), 512 (`maskable`) e o SVG. Saiu o código de canvas/blob; o botão Instalar segue igual.
- `marca/gerar_icones.py` recalcula a geometria, confere folgas e zona segura (assert) e rasteriza pelo Edge (Playwright).

**Evidência (depois).** Servido em `http://127.0.0.1:8765/?v=214a`: `ocr-build` v2.14; os 6 arquivos com 200 e tipo certo (`application/manifest+json`, `image/png`, `image/svg+xml`); PNGs com o tamanho declarado; `start_url` resolve para a raiz; marca da barra 30×30 com 3 xícaras; console limpo; `node --check` ok.

**Limites.** Não testado em aparelho: o ícone na tela inicial do iPhone/Android só aparece depois de publicar e reinstalar (quem já instalou precisa remover e adicionar de novo; o iOS guarda o ícone antigo).

**Segunda parte da rodada: paleta da marca (D1 · Marca plena).** O usuário entregou a pasta `Desktop/Original Coffee Roaster/Logo_Original` (logos, selo circular, embalagem, 13 fundos e 87 formas op-art) e escolheu a direção D1 entre duas (prancha de estudo).
- Paleta medida nos arquivos 01–03: petróleo `#104a53`, café `#5d3007`, cobre `#ba744d`, caramelo `#da9c5e`, pêssego `#fad9b8` (viram `--brand-*` no `:root`).
- UI: fundos derivados do petróleo (`--bg #0a1c20` … `--line-2 #2f5961`), ação principal em petróleo claro (`--em #5bb8bd`), A em pêssego (`#f2d2ae`), B em cobre (`#da9062`, clareado para o selo de B passar de 4,5:1). O verde-esmeralda saiu. Aviso âmbar e perigo não mudaram. Cores soltas trocadas: barra superior, véu das janelas, toast, glifo de "passe o aparelho", `theme-color`.
- Contraste (WCAG, antes → depois): ink/bg 16,5 → 15,4; muted/surface-2 6,2 → 6,3; faint/surface-3 4,7 → 4,6; texto da ação 8,5 → 7,9; B sobre surface-2 5,7 → 5,3; selo de B 5,1 → 4,8. Todos ≥ 4,5.
- Ícones: mesma geometria A, triângulo pêssego sobre petróleo com luz no alto, xícaras caramelo; a diferente é o "olho" do escudo (anel cobre, miolo café). Manifesto: `background_color #104a53`, `theme_color #0a1c20`.
- Escudo redesenhado em vetor (`escudo()`, medido pixel a pixel no 01.png: tudo concêntrico, traços de 9) e `assinatura()`: rodapé da tela inicial e topo do relatório (sai na impressão em preto).
- Fundo: atrás do título da tela inicial, triângulo com círculos concêntricos (linguagem op-art da marca), pêssego a 9 % (7 % abaixo de 420 px), recortado no `.hero`, escondido na impressão.

**Evidência (D1).** `node --check` ok. Sem nada além da borda a 320×640 (início, histórico, relatório de demonstração); a 375×812 e 768×1024 conferido por captura; console sem erros. Barras A × B do perfil em pêssego e cobre, legíveis. Chaves `triangulo_*` de teste apagadas.

**Próxima oportunidade.** Publicar e conferir a instalação no celular real (Android: prompt de instalação e recorte redondo; iPhone: ícone na tela de início) e as cores sob a luz da bancada. Depois, levar a mesma paleta e linguagem ao Brew (o ícone dele já é a gota do escudo, mas em verde-água fora da paleta).

---

## 2026-11-19 · rodada 13 · v2.12 → v2.13 (`index.html`)

**Origem → entrega.** `index.html` v2.12 (md5 f2793150, igual ao publicado; arquivado como `versoes/index_v2-12_f2793150.html`) → `index.html` v2.13 (md5 no commit). Commit local; **não enviado**. Pedido do usuário: "coisas fora da tela principal quando visto do celular".

**Auditoria (v2.12).** Roteiro de 32 telas e janelas (início, configuração em todas as variantes, prévia do .alog, "Por quê?", A/B em dupla do mapa ao relatório, léxico, triângulo, Histórico, restauração, demonstração, biblioteca, treino) a 360×740 e 320×640. Para cada uma: elementos além da borda, caixas com rolagem lateral e, nas janelas, a ação final dentro da caixa.
- Relatório, "Torra A × B": tabela de 560 px numa área de 294 (254 em 320). Δ e origem ficavam fora da tela.
- Relatório com triângulo, "Rodada a rodada": a página rolava para o lado (479/360 e 479/320).
- Janela do léxico: sem busca, listava o catálogo inteiro (20.461 px) e o "Fechar" ficava a 20.484 px. Com busca, os resultados vinham depois de três seletores e 11 famílias.
- Prévia do .alog a 320: a janela rolava para o lado (tabela Dado/Valor/Origem).
- O resto, incluindo ficha, escolha, triângulo e configuração, estava ok (efeito da v2.11).

**Mudança aplicada.**
- `table.t.empilha` (≤ 620 px): tabelas largas viram blocos rotulados por `data-label` (`.inline` deixa as células na mesma linha). Vence `table.t` e `table.torra-ab{min-width:560px}`, que vêm depois no CSS. Usada em Torra A × B, Rodada a rodada e prévia do .alog. No tablet seguem em colunas.
- Léxico (janela): busca e seletor de "Família" no topo; "Anotar em" e "Intensidade" lado a lado, com a Fase embaixo; resultados logo abaixo. Sem busca nem família, mostra "Digite um termo ou escolha uma família." A página Biblioteca não muda.
- Toda janela: `.box` com `max-height:88dvh` e a última fileira de botões fixa no rodapé da caixa, cobrindo margem e laterais.

**Evidência (depois).** O mesmo roteiro de 32 itens: **32/32 ok** em 320×640, 360×740, 375×667 e 768×1024.
- Léxico a 360: conteúdo de 830 px, "Fechar" visível; com a família Floral, o primeiro "Anotar" aparece aos 403 px. Anotar segue funcionando.
- Torra A × B a 320: 254/254 px, sem rolagem lateral.
- Console limpo.

**Limites.** Emulador, não aparelho: `dvh` e a área segura variam por navegador. A Torra A × B empilhada fica longa (~2.400 px), mas fica dentro de um bloco que abre e fecha.

**Próxima oportunidade.** Conferir no celular real (barra de endereço, teclado aberto na ficha). Seguem abertos: a 2ª ficha mais fria na dupla e o limite de carga (3 °C) com o operador.

---

## 2026-11-19 · rodada 12 · v2.11 → v2.12 (`index.html`)

**Origem → entrega.** `index.html` v2.11 (md5 816953b2, commit local, não publicado; arquivado como `versoes/index_v2-11_816953b2.html`) → `index.html` v2.12 (md5 no commit). Commit local; **não enviado**.

**Oportunidade da rodada 11** (celular real, teclado): depende do aparelho do usuário; segue aberta. Nesta rodada, inspeção por captura no celular (375×667) do passo 3, do léxico e do relatório.

**Problema reproduzido (v2.11).** A impressão livre não era aproveitada. No passo 3 a tela dizia "nenhum ainda" e pedia busca no léxico ou digitação. Para anotar "caramelo" (Esquerda) e "chocolate amargo" (Direita), já escritos, eram ~24 teclas, 2 toques no seletor de lado e 2 em "Anotar". O termo digitado entrava como livre mesmo existindo no catálogo. No celular, a janela do léxico mostra o resultado só depois de "Anotar em", "Fase", "Intensidade", busca e 11 famílias, e é preciso rolar.

**Mudança aplicada.**
- Passo 3: para cada lado, as palavras da impressão livre (`palavrasLivre`: separa por , ; . quebra de linha e " e "; deduplica sem acento; 2–40 letras; até 8) viram botões (`sugLivre`, `data-livresug`, alvos de 52 px). Um toque anota, outro desfaz.
- `termoLex`: correspondência **exata** sem acento com nome, original ou sinônimo do catálogo. Com correspondência, entra com o nome e a família do catálogo e o botão mostra "· léxico" ou "→ Nome do catálogo". Sem ela, entra como termo livre (`livre: true`), sem família. O formato do descritor não mudou.

**Evidência.**
- Antes: ~24 teclas + 4 toques para 2 descritores, ambos como livres. Depois: **2 toques, nada digitado**, "Caramelo" (Doce e caramelizado) e "Chocolate amargo" (Castanhas e cacau) do catálogo. O segundo toque desfaz.
- Casos de borda: "pé de moleque" → livre, sem família; "Floral/floral/FLORAL" → 1 botão; "x" e um texto de 50 letras ignorados; "seco" → "Secura no final" (sinônimo do catálogo, mostrado antes do toque). O estado marcado sobrevive ao recarregar.
- Relatório: "Descritores predominantes" A: Caramelo, pé de moleque · B: Chocolate amargo. Tablet: botões, janela do léxico e termo digitado funcionando juntos; ação visível; sem rolagem lateral (375 e 768).
- Observação: o CSV nunca trouxe descritores (a v2.11 também não); eles seguem no JSON e no relatório.

**Limites.** A separação por " e " pode dividir um termo composto ("pé de moleque e mel" vira dois, o que é correto; um nome com " e " no meio seria dividido). Não há correspondência aproximada, de propósito: "mel" não vira "Melaço".

**Próxima oportunidade.** No celular, a janela do léxico ainda põe a busca e os resultados abaixo de três seletores e 11 famílias. Cenário: passo 3 → "Buscar no léxico" → digitar → o resultado e o "Anotar" ficam fora da tela. Seguem abertos: o teclado no celular real e a 2ª ficha mais fria na dupla.

---

## 2026-11-19 · rodada 11 · v2.10 → v2.11 (`index.html`)

**Origem → entrega.** `index.html` v2.10 (md5 9c87f8fd, igual ao publicado; arquivado como `versoes/index_v2-10_9c87f8fd.html`) → `index.html` v2.11 (md5 no commit). Commit local; **não enviado**.

**Oportunidade da rodada 10** (2ª ficha mais fria na dupla): segue registrada, não foi a prioridade. Ao inspecionar as telas por captura, apareceu um problema maior: o app é usado no **celular** (link publicado), mas todas as medidas eram em 768×1024.

**Problema reproduzido (v2.10, 375×812).**
- Ficha: o botão de avançar ficava em 1.635 / 1.703 / 1.098 / 1.293 px nos passos 1–4, numa tela de 812. Cada eixo ocupava 415 px (Esquerda e Direita empilhadas, cada uma com cabeçalho, régua e dois botões de 52 px).
- Configuração com rolagem lateral: a página media 451 px, porque a tabela de planos (417 px) estourava o cartão (343).
- Régua "não avaliada" parada no 5: tocar sobre o marcador sem arrastar não dispara `input`, e o valor não era gravado.

**Mudança aplicada.**
- Posição da ficha em **uma linha**: [nome e valor | régua 0–10 | ✕ de 52 px]. **0 = "não percebido"** (antes, botão), **✕ = "não avaliado"** (antes, botão). Os estados gravados não mudam (`valor`/`nao_percebido`/`nao_avaliado`), então perfil, relatório e exportações seguem iguais.
- `pointerup` numa régua `.unset` grava o valor tocado.
- No celular (≤ 620 px): âncoras curtas (`ancoras()`, a descrição fica só no tablet), relógio e topo compactos.
- Botão de avançar da ficha e "Travar ficha e escolha" **fixos no rodapé** (`.acts-fixas`), com o contador "N posições sem marcar" (`faltaTxt`), que informa sem bloquear. "Voltar" fica no fluxo.
- Tabela de planos empilhada no celular (rótulos via `data-label`).

**Evidência.**
- 375×812: ação dos passos 1–4 a 742–802 px, visível em todos (antes 1.635/1.703/1.098/1.293). Configuração com largura 375 (antes 451).
- 375×667: passos 1–4 e escolha visíveis (657 px); no fim da rolagem o botão não cobre a última régua; triângulo (rodada, montagem com relógio, prova, confirmação) com ação visível.
- 768×1024: passos 1–2 a 713 px (a ficha também ficou mais curta), régua 205×52, ✕ 52; tabela de planos segue em colunas.
- Estados: 0 → `nao_percebido`, 6 → `valor 6`, ✕ → `nao_avaliado` (✕ desabilitado, "–"). Toque real no centro de uma régua parada no 5 gravou `valor 5` (sem o listener, o valor não muda e o `input` não dispara). O "antes" desse toque na v2.10 não foi reproduzido com clique real: a conversão de coordenadas do emulador não acertou o marcador.
- Biblioteca, treino, Histórico, demonstração, CSV/JSON/MD/Caderno ok. Console: só o bloqueio de vibração do navegador numa aba sem toque, que já acontecia antes.

**Limites.** Medido no emulador do navegador, não num celular real: barra de endereço, teclado e rolagem por toque precisam de conferência no seu aparelho. Arrastar até 0 grava "não percebido"; um arraste acidental até o começo grava isso.

**Próxima oportunidade.** Conferir no celular real a ficha e o rodapé fixo, principalmente com o teclado aberto na impressão livre e nos descritores (passo 3). Segue aberta a 2ª ficha mais fria na dupla.

---

## 2026-11-19 · rodada 10 · v2.9 → v2.10 (`index.html`)

**Origem → entrega.** `index.html` v2.9 (md5 e0696be8, igual ao publicado; arquivado como `versoes/index_v2-9_e0696be8.html`) → `index.html` v2.10 (md5 no commit). O pedido repetiu o da rodada 7. Esta rodada atacou o item ainda não atendido: "fluxo adequado para uma pessoa ou duas" perto dos 30 min. Commit local; **não enviado**.

**Problema reproduzido (v2.9, tablet).** Com Ana e Bruno, na comparação A/B, os dois só conseguiam provar no revezamento. Quem monta vê o mapa, então cada ficha pedia um par novo: 2 pares, 4 xícaras, 50 g, ~47 min estimados. O "embaralhar sem olhar", em que ninguém vê o mapa, recusava a dupla ("No modo sozinho, deixe só um avaliador.").

**Mudança aplicada.**
- O modo `solo` passa a se chamar **"Embaralhar sem olhar"** e aceita 2 ou mais avaliadores **só na comparação A/B**. Com triângulo, a dupla embaralhada é recusada com explicação. "Você" na dupla é recusado.
- Ao travar uma ficha no par embaralhado, se falta alguém (`faltamMesmoPar`: avaliadores sem ficha travada na sessão), a tela "aguarda" diz "Não vire nem mexa nas xícaras: Bruno prova a mesma esquerda e a mesma direita". A ação principal é "Bruno: começar a ficha" (`desc-mesmo-par`, mesmo par, mesmo relógio); há também "Ninguém mais vai provar: virar as xícaras" (`desc-virar`).
- "Qual fundo estava à esquerda?" agora resolve **todas** as fichas pendentes do par com uma resposta.
- A tabela de planos conta os avaliadores no modo embaralhado ("A/B · 2 fichas: 1 par, 2 xícaras, 33 g, 37 min").
- Textos do modo embaralhado corrigidos: "par novo" depois de virar, em vez de "fulano viu o mapa".

**Evidência (tablet 768×1024).**
- Antes: dupla só por revezamento (2 pares, 47 min); embaralhar recusava a dupla.
- Depois: dupla embaralhada aceita; tabela 1 par / 37 min. Ana: 25 toques até travar. Retomada correta na tela "aguarda", na impressão livre de Bruno (texto preservado) e em "Vire as xícaras". Um sorteio só. Uma resposta deu `BA` às duas fichas. Preferências mapeadas certo (Ana esquerda = OCR 502, Bruno direita = OCR 501). Relatório "2 fichas cegas (Ana, Bruno)", com tempo de bancada "1 par, 2 fichas". Nenhuma tela de prova com OCR.
- Vizinhos: sozinho com uma pessoa vira direto; revezamento sem a tela "aguarda"; "Ninguém mais vai provar" vira só a ficha de Ana; terceira pessoa (Carla) recebe par novo, e quem já tem ficha não é chamado de novo. Triângulo sozinho e em revezamento abrem a rodada 1. Botões novos de 60 e 52 px, sem rolar. Biblioteca, treino, Histórico, demonstração e Caderno ok; console limpo.

**Limites.** 37 min é estimativa e passa da meta de 30. O ganho vem de um par a menos e de ninguém precisar ver o mapa, mas as duas fichas seguem uma depois da outra num tablet só. Na bancada, a segunda pessoa prova enquanto a primeira preenche; o "Tempo de bancada" medido vai dizer o real. Provar sem comentar é instrução, não algo que o app garanta.

**Próxima oportunidade.** Com a dupla no mesmo par, a 2ª ficha começa mais tarde (minInicio maior) e pega a xícara mais fria. Avaliar se o relatório deve mostrar isso por ficha ou alternar quem começa. Seguem abertos: o limite da carga (3 °C) com o operador, calibrar `TEMPO` com medidas reais e a montagem cruzada.

---

## 2026-11-19 · rodada 9 · v2.8 → v2.9 (`index.html`)

**Origem → entrega.** `index.html` v2.8 (md5 df2bcaa2; arquivado como `versoes/index_v2-8_df2bcaa2.html`) → `index.html` v2.9 (md5 no commit). Commit local; **não enviado** ao GitHub.

**Oportunidades da rodada 8.** Comparar o tempo medido com a estimativa: segue aberta, porque depende de sessões reais da bancada, que não estão neste navegador. A montagem cruzada na dupla segue como ideia. Nesta rodada, a retomada (mapa, entrega, impressão livre digitada sem sair do campo) foi conferida e está sólida: sem mapa ao recarregar, sem ficha duplicada, texto preservado.

**Problema reproduzido (decisão).** Com os .alog importados, o relatório atribuía o resultado à mudança declarada mesmo quando os arquivos mostravam outra decisão de torra diferente. Cenário: A = OCR 349, B = OCR 350, "O que mudou" = "DROP mais tarde", preferência por B.
- v2.8: "Observação a favor de OCR 350… torrar OCR 350 de novo". "Como cheguei" registrava "não aplica — 1 decisão de torra", e "Manter" dizia "demais decisões iguais ao controle". Nada disso mencionava a carga (BT) 221 → 210 °C, visível só na linha "Torra A × B".
- Varredura dos 28 pares consecutivos reais (340→368): a carga difere ≥ 3 °C em 20 deles (até 17,5 °C). Gás e ar diferem em vários.

**Mudança aplicada.**
- `OCRAN.entradasDif(torra, mudanças)` separa as decisões de **entrada** que diferem (carga BT ≥ 3 °C, peso verde, valores de gás, passos de ar) dos resultados (1C, DROP, DTR, RoR). Os horários dos ajustes não contam, só os valores. Mostra só o passo diferente quando a sequência tem o mesmo tamanho. Se um dos arquivos só registrou a configuração inicial (`gasSemMudanca`, ex.: OCR 363), gás e ar não são comparados. Cada diferença sabe se aparece em "O que mudou" (palavras-chave `DECL`).
- Configuração: aviso "Os .alog mostram outra decisão de torra diferente…" com o botão "Acrescentar a 'O que mudou'" (52 px; o foco volta ao campo).
- `decide`: passo `nao-declarada`; a decisão ganha "Atenção: os .alog mostram também … fora de 'O que mudou' — o resultado vale para essas diferenças juntas… igualar ao controle". "Manter" lista os valores do **controle vigente** (A, ou B depois de adoção registrada). Declarar as diferenças aciona a regra já existente de isolar. O texto chega ao resumo ROAST_HISTORY, à nota .md e ao JSON.

**Evidência (tablet 768×1024, .alog reais).**
- Mesmo cenário, depois: aviso antes de travar; decisão com a frase de atenção; "Manter: carga (BT) como no controle: 221 °C"; passo `nao-declarada` "aplica". Nenhum dado de torra nas 6 telas de prova checadas.
- Ramo declarado (344 × 345, "corte de gás antes do DROP"): o botão acrescentou carga e ar e não repetiu o gás; o aviso sumiu; rascunho recuperado após recarregar; decisão "Isolar uma mudança…".
- Desfechos: diferença sem preferência e semelhança demonstrada com a frase. Adoção registrada mantém o controle B e "Manter" passa a usar os valores de B. Sem .alog, a decisão fica idêntica à da v2.8. 362 × 363: nada acusado.
- Exportações, Caderno, biblioteca, treino e demonstração ok; console sem erro novo.

**Próxima oportunidade.** A carga varia ≥ 3 °C em 20 de 28 pares reais: a maior parte dos A/B vai cair no aviso. Avaliar se o relatório deve mostrar a dispersão da carga entre as sessões (pista de que o pré-aquecimento não é repetível), e se 3 °C é o limite certo para o Atilla, com o operador. Seguem abertos: calibrar `TEMPO` com medidas reais e a montagem cruzada na dupla.

---

## 2026-11-19 · rodada 8 · v2.7 → v2.8 (`index.html`)

**Origem → entrega.** `index.html` v2.7 (md5 b73ad388; arquivado como `versoes/index_v2-7_b73ad388.html`) → `index.html` v2.8 (md5 no commit). O pedido repetiu o da rodada 7 (importação .alog, caminho A/B, relatório), que já estava entregue. A rodada atacou o que ficou em aberto lá: a meta de 30 min sem medida e o custo da dupla. Commit local; **não enviado** ao GitHub.

**Problema reproduzido.** (1) Os 30 min eram só estimativa (`TEMPO`). O app não media a bancada, e a sessão só A/B nem gravava a hora da revelação. Além disso, `desc.aguaEm` era apagada ao sortear um par novo. (2) A tabela de planos dizia "Comparação cega A/B · 25 min" também em dupla. Mas no revezamento a ficha do segundo avaliador pede um par novo e um relógio novo, o que dá ~47 min, sem aviso antes de começar nem na tela "Ficha travada".

**Mudança aplicada.**
- Tempo de bancada **medido**: `tempoBancada(s)` conta do plano travado (`criadaEm`) à revelação (`desc.reveladaEm`, novo, ou `tri.reveladoEm`), separando a parte até a água da parte da água à revelação (`desc.sorteios[].aguaEm`, novo, por par). Aparece no relatório (linha "Tempo de bancada", com a meta de 30 min: dentro ou X min acima), no resumo ROAST_HISTORY, no Histórico e no Caderno (coluna `min_bancada`). Sessão com mais de 2 h aparece como pausa longa e não conta como medida. Demonstração, sessões migradas e sessões antigas sem carimbos não mostram nada.
- Tabela de planos: com 2+ avaliadores mostra "A/B · 1 ficha" (25 min) e "A/B · k fichas". No revezamento, k pares e ~47 min; com preparador dedicado, o mesmo par e ~37 min. Abaixo da tabela, "Medido nas suas últimas comparações A/B" (até 5), para calibrar a estimativa com a bancada real.
- "Ficha travada": o custo da próxima ficha (mesmas xícaras ≈ +12 min; quem montou ou modo sozinho = par novo ≈ +22 min) e o tempo decorrido desde o plano travado.
- Dose exibida com as casas reais (8,25 g, antes 8,3).

**Evidência (navegador, tablet 768×1024).**
- .alog reais OCR 349/350 importados. A anotação longa de `beans` do 349 não virou nome. Rascunho recuperado após recarregar. Arquivo com `exec(...)` recusado sem alterar A/B.
- Tabela: solo 1 linha de 25 min. Revezamento Ana+Bruno: 1 ficha 25 min · 2 fichas 2 pares, 4 xícaras, 50 g, 47 min. Dedicado: 2 fichas, 1 par, 37 min.
- A/B solo completa: carimbos gravados (`sorteios[0].aguaEm`, `desc.reveladaEm`). Com carimbos ajustados a 31 min e água aos 6, o relatório mostra "31 min do plano travado à revelação (até a água 6 min · da água à revelação 25 min) · 1 par, 1 ficha · meta 30 min: 1 min acima". Resumo, Histórico, Caderno e "Medido…" coerentes (31 e 46 min); pausa de 3 h 10 rotulada e excluída.
- Dupla: "Ficha travada" com o custo da próxima ficha; modo sozinho com texto próprio. Backup → apagar → restaurar: carimbos e .alog preservados; sessão sem carimbos (formato v2.7) sem linha e sem erro. Biblioteca, treino, demonstração e exportações ok; console sem erro do app.

**Limites.** As medidas reais começam a existir quando o app for usado na bancada. Os números desta rodada são carimbos ajustados no teste, não cronometragem do usuário. O início conta a partir de "Travar plano e começar": se o plano for travado antes de moer, ou depois, a medida desloca.

**Próxima oportunidade.** Depois de 3 a 5 A/B reais, comparar "Medido" com `TEMPO` e ajustar a estimativa (ou usar a mediana medida na tabela). Se a dupla quiser duas fichas dentro de 30 min, avaliar a montagem cruzada: os dois pares montados ao mesmo tempo, cada um pelo outro, com um relógio só.

---

## 2026-11-19 · rodada 7 · v2.6 → v2.7 (`index.html`)

**Origem → entrega.** `index.html` v2.6 (md5 3bdd3036, igual ao publicado; arquivado como `versoes/index_v2-6_3bdd3036.html`) → `index.html` v2.7 (md5 no commit). Base: pedido do usuário e a proposta `docs/2026-11-19-importacao-alog-e-bancada.md` (outra sessão; mantida fora do commit). Commit local; **não enviado** ao GitHub.

**Problema.** (1) Os dados de torra eram digitados à mão, embora existam os `.alog` do Artisan. (2) O caminho padrão era o triângulo de 12 tríades e a semelhança subia o n sozinha para 39–44: dezenas de preparos para uma decisão de bancada de 30 min.

**Mudança aplicada.**
- `OCRALOG`: leitor próprio do literal Python do `.alog` (só dados; sem `eval`/`Function`; 6 MB, profundidade 40). Sugere OCR pelo nome do arquivo; café só com nome além do código; `title`/`beans` viram pistas, e anotações não viram nome. Extrai carga, TP, fim da secagem, 1C, DROP, total, desenvolvimento, DTR, RoR no 1C, pesos, perda (peso torrado 0 = ausente), cor e eventos de gás/ar com o texto e a unidade do Artisan. Cada valor tem origem: medido, marcado, Artisan, app, digitado. Avisos: lacunas, gás só com a configuração inicial (`gasSemMudanca`), conflitos de código.
- Configuração e relatório: importar A e B, prévia editável, "Aplicar". Arquivo inválido mostra o motivo e não altera nada. O rascunho da configuração sobrevive ao recarregar (`triangulo_ocr_v3_ui.draft`, só o resumo, sem curvas).
- Caminho padrão: "Comparação cega A/B (recomendado)", `mod: 'desc'`. O triângulo é confirmação, com planos curtos (6/9/12 levados ao múltiplo de k) e uma tabela de preparos, xícaras, café, tempo estimado e chance de detectar. A semelhança é opção avançada e não sobe mais o n. "Nova comparação" limita n a 12.
- Relatório: "O que percebi na xícara" (distinguir · descrição · preferência), "Quanto os dados sustentam" (tipo: Observação prática / Diferença detectada / Semelhança demonstrada / Inconclusivo / Sem conclusão) e "O que faço agora". Também tabela Torra A × B, diferenças notáveis e hipóteses com dados do `.alog` (associação, não causa). A próxima prova é proporcional (`proxAB`): A/B curta quando falta preferência ou o triângulo não concluiu; "Criar próximo A/B" herda o modo.
- Ajuda "Por quê?" começa pela A/B e pelo `.alog`.

**Evidência (navegador, tablet 768×1024; .alog reais de `Logs_OCR`).**
- OCR 344/345: valores da prévia iguais à leitura em Python (1C 10:00 · 205,5 °C; DROP 11:24 · 216,5 °C; DTR 12,3 %; 345: DTR 12,0 %, DROP 216,7 °C). O café ficou vazio (só OCR no nome). OCR 347: título "Torra OCR - Catuai Vermelho" vira pista; perda de 12,7 % (3,49 kg). OCR 348: `beans` com anotação longa marcada como anotação. OCR 363: aviso de gás só inicial. A partir de 31 arquivos, o parser deu o mesmo resultado que o `ast` do Python, sem conflito com o `computed` do Artisan.
- Recarregar com A/B importados restaura o rascunho. Arquivos `__import__`, `lambda`, HTML, vazio, `{}`, sem curva: recusados com o motivo, sem execução, A/B intactos. Um derivado sem DROP/1C mostra "ausente no arquivo", sem inventar.
- A/B sozinho: nenhuma pista de OCR da montagem até travar; retomada no passo 3 da ficha; ~33 toques do "Nova comparação" ao relatório. A/B em dupla: quem montou recebe posições novas; retomada no meio da ficha.
- Relatórios: A/B "Observação prática"; triângulo 5/6 "Diferença detectada" (p 0,018); 4/9 "Inconclusivo" (pd até 62 %, "não quer dizer iguais"). Backup (4 sessões, 83 KB) → apagar → restaurar: dados importados e eventos intactos. Exportações, Caderno, biblioteca, treino e demonstração sem erro.

**Limites.** Os tempos (25 min A/B; 6 tríades ≈ 1 h 27) são estimativa, não medida na bancada. Em dupla, a segunda ficha pede xícaras novas. "Peso verde 4/5 kg" pode ser a capacidade digitada.

**Próxima oportunidade.** Cronometrar uma A/B real na bancada e ajustar `TEMPO`. Avaliar se a dupla pode provar as mesmas xícaras quando há uma terceira pessoa montando, sem gastar o segundo par.

---

## 2026-11-19 · rodada 6 · v2.5 → v2.6 (`index.html`)

**Origem → entrega.** `index.html` v2.5 (md5 c7c661be, igual ao publicado; arquivado como `versoes/index_v2-5_c7c661be.html`) → `index.html` v2.6 (md5 3bdd3036). Commit local; **não enviado** ao GitHub (publicar só a pedido).

**Problema reproduzido** (oportunidade da rodada 5, e maior do que registrado). Depois de "Adotar B" numa semelhança demonstrada, `decide` ignorava `s.adocao`: o relatório seguia dizendo "A segue como controle até você decidir", oferecia "Adotar B" de novo, o controle da próxima batelada continuava A, e o **resumo ROAST_HISTORY registrava "Próxima prova: controle A"** com a decisão antiga — o histórico de torra contradizia a escolha feita.

**Mudança aplicada.** `decide` com adoção registrada: decisão "Você adotou B como controle em <data>, com base na semelhança demonstrada… O próximo A/B parte de B"; `proximo.controle` = controle adotado; `adotavel` falso (some o botão de adotar). No relatório, a proposta gravada (`s.proximo`) acompanha a adoção salvo troca manual (`controleEditado`). A linha separada "Você escolheu adotar…" saiu (a decisão já diz).

**Evidência (sessão semeada SIM_OK, 12/40, pd 30 %; tablet 768×1024).**
- Antes (v2.5), após adotar: decisão "SIM_OK segue como controle até você decidir"; botões "mantendo SIM_OK" + "Adotar SIM_OKb"; controle da próxima = SIM_OK; resumo "Próxima prova: controle SIM_OK".
- Depois (v2.6), após adotar: decisão "Você adotou SIM_OKb como controle em 19/11/2026…"; botão único "Criar próximo A/B" (abre com SIM_OKb); controle da próxima = SIM_OKb; resumo "Próxima prova: controle SIM_OKb" e decisão nova. Antes de adotar: igual à v2.5.
- Vizinhos: troca manual do controle depois de adotar (OCR_402) mantida; relatório de diferença inalterado; recarregar preserva adoção e próxima batelada; veredito ≤ 676 px; sem erros no console.

**Próxima oportunidade.** Mesma tela pós-adoção: "Quanto posso confiar?" diz "Indicativa: confirme antes de mudar a torra" (repetições em semelhança), mas a decisão "Você adotou B… O próximo A/B parte de B" não propõe a confirmação que a confiança pede. Cenário: semelhança demonstrada com 2 avaliadores → Adotar B. Avaliar se a próxima batelada, nesse caso, deve sugerir uma série de confirmação (outro avaliador ou nova sessão) em vez de um A/B qualquer a partir de B.

---

## 2026-11-19 · rodada 5 · v2.4 → v2.5 (`index.html`)

**Origem → entrega.** `index.html` v2.4 (md5 b1279ba3, igual ao publicado; arquivado como `versoes/index_v2-4_b1279ba3.html`) → `index.html` v2.5 (md5 c7c661be). Commit local; **não enviado** ao GitHub (publicar só a pedido).

**Problema reproduzido** (oportunidade da rodada 4, confirmada no código: `ultimaConfig` copiava os avaliadores e trocar de modo não limpava). Última sessão solo → Nova comparação → Revezamento → Ana e Bia → plano com provadores {Você, Ana, Bia}; a rodada 1 pedia "Prepara Ana · **Prova Você**" — uma pessoa que não existe.

**Mudança aplicada.** `NOME_SOLO = 'Você'` é só o nome provisório do modo sozinho: `ultimaConfig` não o repete (`semProvisorio`), trocar para revezamento/preparador dedicado o remove, e a validação recusa "Você" fora do modo sozinho com explicação. Nomes reais seguem sendo repetidos.

**Evidência (mesmo cenário semeado, v2.4 × v2.5).**
- Antes: avaliadores ao abrir [Você]; após trocar de modo [Você]; plano {Você, Ana, Bia}; rodada 1 "Prova Você".
- Depois: ao abrir []; após trocar []; plano {Ana, Bia}; rodada 1 "Prepara Bia · Prova Ana".
- Vizinhos: "Você" digitado à mão no revezamento → recusado, sessão não criada; solo seguido de solo sem cadastrar ninguém → sessão criada com [Você]; nome real no solo ("Pedro") → repetido, sobrevive à troca de modo, plano {Pedro, Ana}; sem erros no console.
- Armadilha de teste: o servidor local deixou o navegador usar a v2.4 em cache numa primeira tentativa (o teste invalidado foi refeito com `?v=` na URL).

**Próxima oportunidade.** Relatório de semelhança demonstrada depois de adotar B: a decisão continua dizendo "A segue como controle até você decidir" logo acima de "Você escolheu adotar B como controle em …" — duas frases que se contradizem na mesma tela. Cenário: semelhança demonstrada → "Adotar B e criar próximo A/B" → voltar ao relatório. Também observado: após publicar, o celular pode mostrar a versão anterior por alguns minutos (cache do GitHub Pages); vale um aviso de versão nova ou instrução de recarregar.

---

## 2026-11-19 · rodada 4 · v2.3 candidata → v2.4 definitiva (`index.html`)

**Pedido do usuário:** "Quero uma aplicação definitiva, não uma candidata." A partir desta rodada, `index.html` é a aplicação e as rodadas o editam direto (ver CLAUDE.md).

**Origem → entrega.** `triangulo_ocr_v2-3_candidata.html` v2.3 (md5 7e5af323, conferido; arquivado como `versoes/triangulo_ocr_v2-3_candidata_7e5af323.html`) → `index.html` **v2.4** (md5 b1279ba3). A estável anterior (v2.0, 98f2e34d) já estava em `versoes/index_v2-0_98f2e34d.html`. As quatro candidatas da raiz foram removidas depois de conferir cópia idêntica em `versoes/` (v2.0 aefefef7, v2.1 c7bf6007, v2.2 a899fd0e, v2.3 7e5af323). Nada publicado.

**Problema reproduzido** (oportunidade da rodada 3, confirmada). O relatório não respondia "Quanto posso confiar?": rótulos "Síntese | Decisão prática" em 8/8 cenários; diferença com 2 avaliadores, solo e com desvio abriam com a mesma manchete "Distinguimos as torras: 9 de 12 (p = 0,004)", com a ressalva escondida num aparte.

**Mudança aplicada.** `OCRAN.confianca(s)` (pura) → categoria escrita + porquê com o dado; veredito com três rótulos ("O que aconteceu" · "Quanto posso confiar?" · "O que faço agora"); confiança também no resumo ROAST_HISTORY, nota .md, CSV, JSON e Histórico. Sessões migradas da v1 recebem ressalva (a v1 não travava plano nem registrava desvios).

**Evidência (tablet 768×1024).**
- Antes (v2.3): 0/8 relatórios com resposta de confiança.
- Depois (v2.4): 9/9 com a categoria esperada — DIF_SIG sustentada · DIF_SOLO indicativa · DIF_DESV indicativa · DIF_INC sem conclusão · DIF_NULO limitada (até 41 %) · SIM_OK indicativa (repetições, ASTM) · SIM_INC sem conclusão · DESC_SO só observação · sessão migrada da v1 indicativa; veredito termina ≤ 764 px (primeira tela).
- Corrigido durante o teste: a sessão migrada saía "sustentada… sem desvio registrado" — falso para a v1.
- Regressões verificadas: migração com dados da v1 + 8 sessões v2 (10 sessões, chaves v1 byte a byte intactas, moagem preservada, link para concluir série da v1 em `versoes/triangulo_ocr_v1_b3214c3c.html`); sessão completa real no `index.html` (6 rodadas em revezamento, nenhum OCR na prova, 1 botão em todas as "Resposta registrada", ficha em 4 passos, escolha, revelar, relatório); exportações com confiança; sem erros no console.
- Pendente de bancada: leitura das categorias por você no tablet real.

**Próxima oportunidade.** "Nova comparação" herda avaliadores da última sessão; se ela foi solo, o chip "Você" (nome-placeholder do modo solo) continua ao trocar para revezamento e vira um avaliador real no plano. Cenário reproduzido nesta rodada: última sessão solo → Nova comparação → Revezamento → adicionar Ana e Bia → relatório "3 avaliadores (Você 2, Ana 2, Bia 2)". Risco: plano de rodadas com uma pessoa que não existe e repetições divididas por 3.

---

## 2026-11-18 · rodada 3 · v2.2 → v2.3 candidata

**Origem → entrega.** `triangulo_ocr_v2-2_candidata.html` v2.2 (md5 a899fd0e, conferido igual ao registrado; arquivado como `versoes/triangulo_ocr_v2-2_candidata_a899fd0e.html`) → `triangulo_ocr_v2-3_candidata.html` v2.3 candidata (md5 7e5af323). `index.html` (98f2e34d) intacto; nada publicado.

**Problema reproduzido** (oportunidade da rodada 2, confirmada). A ficha descritiva era uma tela única: no tablet 768×1024, 3.176 px de altura, 49 botões, "Seguir para a escolha" a 3.068 px → 2.104 px de rolagem com as xícaras esfriando.

**Mudança aplicada.** A fase `ficha` passa a ter 4 passos na ordem da prova (`PASSOS_FICHA`, salvo em `s.desc.etapa.passo`): acidez/doçura/corpo → finalização/complexidade/limpeza → descritores e ao esfriar → sinais. Cabeçalho "Ficha · passo k de 4" com o nome de quem preenche; "Próximo: …" como ação principal e "Voltar ao passo anterior" discreto. Valor do eixo subiu para a linha do rótulo (`.ap-h`) e o espaçamento dos eixos foi reduzido; alvos de toque continuam ≥ 52 px. Formato da ficha inalterado.

**Evidência (mesma ficha típica: 12 notas, 1 descritor, sinais "nenhum"; tablet 768×1024).**
- Antes (v2.2): 1 tela de 3.176 px; rolagem até "Seguir" 2.104 px; 17 toques.
- Depois (v2.3): 4 passos, botão de avançar a 885–1.017 px → rolagem 0 em todos, **com o relógio de cupping ligado** (sem relógio: 885–998 px); 20 toques (+3 "Próximo"); menor alvo 52 px; dados gravados idênticos (12 × 6, "caramelo", sinais "nenhum").
- Regressões verificadas: recarregar volta no passo salvo; "Voltar à ficha" da escolha cai no último passo; léxico abre no passo 3 e, ao fechar, mantém o passo e o termo; travar → revelar → relatório com notas, descritores, gráfico e tempo; modo solo (Esquerda/Direita, sem OCR, virar xícaras depois de travar) intacto; sem erros no console.
- Margem curta: com relógio, o botão dos passos 1–2 fica a 1.017 de 1.024 px. Sinais com vários itens marcados alongam o passo 4 (rolagem possível nesse caso). Não validado em bancada nem em tablet real.

**Próxima oportunidade.** Relatório: "Quanto posso confiar?" não tem resposta explícita. No relatório de demonstração (tablet), síntese a 310 px, decisão a 439 px e "Próxima batelada" a 853 px estão na primeira tela, mas a força da evidência está diluída numa linha técnica de 125 caracteres em "Distinguimos?" ("9 de 12 acertos · limiar 8 · p = 0,004 · 2 avaliadores (…) · pelo menos 21 %…"); nenhuma linha diz, em português direto, se a conclusão é sólida, exploratória (solo, desvios, repetições desiguais) ou sem conclusão. Cenário: depois de revelar, decidir a próxima batelada do Atilla lendo só a primeira tela. Cuidado: a resposta deve sair de regras transparentes já calculadas (série completa, `exploratory`, avaliadores distintos, limites de pd), sem inventar escala de confiança.

---

## 2026-11-18 · rodada 2 · v2.1 → v2.2 candidata

**Origem → entrega.** `triangulo_ocr_v2-1_candidata.html` v2.1 (md5 c7bf6007, conferido igual ao registrado; arquivado como `versoes/triangulo_ocr_v2-1_candidata_c7bf6007.html`) → `triangulo_ocr_v2-2_candidata.html` v2.2 candidata (md5 a899fd0e). `index.html` (98f2e34d) intacto; nada publicado.

**Problema reproduzido** (oportunidade da rodada 1, confirmada no código). Na tela "Resposta registrada", que é do provador, apareciam "Registrar desvio", "Invalidar a última rodada", "Interromper a série" e "Apagar sessão". Mais grave: a invalidação aceitava qualquer texto, inclusive "fiquei em dúvida, chutei", tirando a rodada da análise e repondo-a. Invalidar respostas incertas descarta justamente os palpites (acerto 1/3) e deixa o p-valor otimista.

**Mudança aplicada.**
- "Resposta registrada" sem controles de sessão (só a ação principal).
- Nas telas de quem prepara ("Quem faz o quê"/"Monte a rodada") e em "Rodadas concluídas", os controles ficam num `<details>` "Algo saiu do protocolo?", sempre fechado ao renderizar.
- Invalidar exige um motivo de protocolo (`INV_MOTIVOS`: pista vista, posição errada, erro de preparo, prova interrompida/contaminada, outro com descrição); aviso "Dúvida na resposta não é motivo"; "Outro" com texto de incerteza (`INCERTEZA`) é recusado com explicação. `motivo` continua texto, então relatório, CSV e sessões antigas não mudam.

**Evidência (mesmo roteiro, revezamento Ana/Bia, n = 6, viewport tablet 768×1024).**
- Antes (v2.1): 5 botões visíveis na "Resposta registrada"; "fiquei em dúvida, chutei" aceito → rodada invalidada, plano 6 → 7.
- Depois (v2.2): 1 botão na "Resposta registrada" (5 de 5 rodadas; também no modo solo); na tela de quem prepara, 1 botão visível e 4 recolhidos; sem motivo → "Escolha o que saiu do protocolo."; "Outro: fiquei em dúvida, chutei" → recusado, rodada segue válida (plano 6); "Provador viu o fundo" → invalidada, reposição para a mesma pessoa (plano 7), controles voltam a fechar.
- Regressões verificadas: recarregar no meio da série volta a "Quem faz o quê" com a invalidação preservada e sem OCR na tela; série completa com 6/6 válidas (reposição contou); relatório lista "rodada do plano 1 (Ana): Provador viu o fundo ou outra pista"; modal cabe no tablet sem rolar; sem erros no console.
- Limite que permanece: no revezamento, quem prepara a rodada seguinte é quem acabou de provar, então essa pessoa ainda alcança "Invalidar" — agora só com motivo de protocolo. Não validado em bancada.

**Próxima oportunidade.** Ficha descritiva no tablet (768×1024): a tela "Ficha descritiva" tem 3,1 alturas de tela (3.176 px), 49 botões, e "Seguir para a escolha" fica a 3.068 px do topo — o provador rola três telas com as duas xícaras esfriando. Cenário: Ana preenche os 6 eixos × 2 posições, depois descritores, "Ao esfriar" e sinais, sempre rolando. Ideia a avaliar: dividir em passos (eixos → descritores/ao esfriar → sinais) ou compactar os controles "Não percebido/Não avaliado", medindo rolagem e toques antes e depois.

---

## 2026-11-18 · rodada 1 · v2.0 → v2.1 candidata

**Origem → entrega.** `index.html` v2.0 (md5 98f2e34d, arquivado como `versoes/index_v2-0_98f2e34d.html`) → `triangulo_ocr_v2-1_candidata.html` v2.1 candidata (md5 c7bf6007). `index.html` não foi alterado e continua a versão estável; nada publicado.

**Problema reproduzido.** O relatório e o planejamento afirmavam mais do que os critérios travados sustentam:
1. Semelhança inconclusiva (40 rodadas, 18 acertos, pd 30 %) → "indício de diferença pequena a média". Os dados dão pd de 0 a 39 % (95 %): não há evidência de diferença.
2. Semelhança demonstrada (40, 12 acertos) → B promovido a controle automaticamente no próximo A/B.
3. Planejamento com n = 29 → "já permite dizer que é pequena (até 27 %)", contradizendo a faixa < 25 %; promessa "use n ≥ 28" falsa para 29 e 32 (dente de serra).
4. Ajuda e decisão citavam n de semelhança sem considerar o número de avaliadores ("cerca de 39"; com 2 avaliadores o n certo é 44).

**Mudança aplicada.**
- Núcleo: `nForSim(pd, β, alvo, k, desde)` e `nSmallPd(k, desde)` andam de k em k a partir de um n e só devolvem um n que cumpre de fato; `kAvaliadores`; `NMAX` no núcleo.
- `decide`: inconclusivo diz que nenhum critério foi atendido e mostra só a faixa de pd; semelhança demonstrada mantém A como controle e explica que adotar B é escolha pelo motivo da mudança; `proximo.adotavel`; n sugeridos exatos e múltiplos de k.
- Relatório: botões "Próximo A/B mantendo A" e "Adotar B e criar próximo A/B" (grava `s.adocao`, mostrado no relatório); n e plano da prova acompanham a regra atual salvo edição manual (`provaEditado`); desfaz o B herdado da v2.0 (`controleEditado` protege edição manual).
- Configuração: `alcanceNulo` decide pelo próprio n e sugere "use n = X"; validação e ajuda sem n fixo.

**Evidência (mesmas 3 sessões semeadas, mesma origem, viewport tablet 768×1024).**
- Antes (v2.0): SIM_18 "indício de diferença pequena a média"; SIM_12 próximo A/B com controle = SIM_12b; n = 29 "pequena (até 27 %)"; ajuda "cerca de 39".
- Depois (v2.1): SIM_18 "nem semelhança nem diferença… compatíveis com torras iguais e com até 39 %… n = 44"; SIM_12 controle = SIM_12, adoção só pelo botão e registrada; n = 29 → "só descarta acima de 27 %… use n = 30"; n = 28 → "pequena (até 24 %)".
- Node: varredura k ∈ {1,2,3}, n inicial 6–90, pd 20–35 %, alvo 80/90 % → 0 n sugeridos que não cumprem o prometido. Regra de semelhança segue batendo com Campden (n 42 → 16) e sensR (p 0,7071).
- Regressões verificadas: relatório de demonstração (diferença detectada) igual; rodada cega real com n = 6 sem OCR na tela de prova, 1 registro após clique duplo, sem placar no "Resposta registrada"; edição manual do plano persiste; sem erros no console.
- Pendente de bancada: nada estatístico; os textos novos não foram lidos por você no tablet real.

**Próxima oportunidade.** Tela "Resposta registrada" (modo dupla e solo, a cada rodada do triângulo): logo após responder, o provador cego vê "Registrar desvio", "Invalidar a última rodada" e "Interromper a série". Controles avançados ao alcance de quem provou, contra a regra de bancada (só a ação principal durante a prova). Cenário: Ana confirma a resposta e, com o tablet na mão, pode invalidar a própria rodada. Ideia: levar essas ações para a tela de quem prepara ("Quem faz o quê") ou atrás de um "Mais ações" com confirmação.

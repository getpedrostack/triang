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

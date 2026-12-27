// Conclusão gravada (v2.23): o que fica, o que acompanha os dados e o que só muda por escolha.
// uso: node testes/conclusao.js <index.html> <pasta dos .alog>
const { carrega, trecho, gerador } = require('./app.js');
const [, , arq, logs] = process.argv, app = carrega(arq), AN = app.OCRAN, G = gerador(app, logs), c = G.copia;
/* versões simuladas: só a redação muda · o corte da previsão muda · a regra da preferência muda · o "não percebido" fora da média, como até a v2.29 */
const redacao = carrega(arq, trecho("'Observação de bancada a favor de ' + B + ' para o objetivo.'", "'Nesta mesa, ' + B + ' serviu melhor ao objetivo.'")).OCRAN;
const corte = carrega(arq, trecho('CORTE_DELTA: 1,', 'CORTE_DELTA: 3,')).OCRAN;
const pref = carrega(arq, trecho("else if (pt.B > pt.A && pt.B > pt.nenhuma) { ramo = 'obs-B'", "else if (pt.B > pt.A + 1 && pt.B > pt.nenhuma) { ramo = 'obs-B'")).OCRAN;
const fora = carrega(arq, trecho("{ cell.vals.push(0); cell.naoPercebido++; }", "cell.naoPercebido++;")).OCRAN;
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra ? '\n        ' + extra : '')); } };
const base = [6, 5, 6, 5, 6, 5], maisDoce = [6, 7, 6, 5, 6, 5];
const nova = (extra, fichas) => { const s = app.OCR.newSession(Object.assign({ A: 'OCR 801', B: 'OCR 802', objetivo: 'Mais doçura', mudancas: ['DROP mais tarde'], avaliadores: ['Ana'], modo: 'solo', n: 6, tri: false, desc: true }, extra));
  s.status = 'revelada'; s.desc.revelada = true; s.desc.fichas = fichas || [G.ficha('Ana', ['A', 'B'], base, maisDoce, 'B')]; return s; };
const vale = (a, s) => a.conclusaoVigente(s), historia = (a, s) => { const h = a.historiaConclusao(s.conclusao); return h && Object.assign(h, { texto: h.titulo + '. ' + h.detalhe }); }, hist = s => historia(AN, s);

{ /* revelar grava o que a tela mostra, e reabrir não muda nada */
  const s = nova(), D = AN.decide(s); AN.gravarConclusao(s, 'v2.23', 'revelacao'); const V = vale(AN, s), foto = JSON.stringify(s);
  ok('grava um formato válido', AN.conclusaoOk(s.conclusao)); ok('vale a mesma decisão', V.D.decisao === D.decisao && !V.outra && V.c === s.conclusao);
  ok('mesma confiança', JSON.stringify(V.CF) === JSON.stringify(AN.confianca(s))); ok('sem história', !hist(s)); ok('até 4 KB', JSON.stringify(s.conclusao).length < 4096, JSON.stringify(s.conclusao).length + ' caracteres');
  const lido = c(s); AN.reverConclusao(lido, 'v9.9'); ok('reabrir (e em outra versão) não muda nada', JSON.stringify(lido) === foto); }
{ /* outra versão só com outra redação: vale o texto gravado, sem aviso */
  const s = nova(); AN.gravarConclusao(s, 'v2.23', 'revelacao'); redacao.reverConclusao(s, 'v9.9'); const V = vale(redacao, s);
  ok('a redação nova existe', /^Nesta mesa/.test(redacao.decide(s).decisao)); ok('redação: vale o texto gravado', /^Observação de bancada a favor de OCR 802/.test(V.D.decisao)); ok('redação: sem aviso', !V.outra); }
{ /* outra versão lê a previsão de outro jeito: avisa, mantém a gravada */
  const s = nova(); s.par.previsto = { docura: 'mais' }; AN.gravarConclusao(s, 'v2.23', 'revelacao'); corte.reverConclusao(s, 'v9.9'); const V = vale(corte, s);
  ok('corte: vale a gravada', /1 de 1 na direção prevista/.test(V.D.decisao)); ok('corte: avisa', V.outra && /0 de 1 na direção prevista/.test(V.outra.D.decisao));
  corte.usarRegraAtual(s, 'v9.9'); const H = historia(corte, s); ok('corte: trocar por escolha deixa a história', H && /^Conclusão revista em .*Você escolheu as regras da v9\.9\./.test(H.texto) && /0 de 1/.test(vale(corte, s).D.decisao) && !vale(corte, s).outra, H && H.texto); }
{ /* outra versão decide outra coisa: decisão, próxima batelada e confiança seguem a gravada até a pessoa trocar */
  const s = nova(); AN.gravarConclusao(s, 'v2.23', 'revelacao'); const em = s.conclusao.em; pref.reverConclusao(s, 'v9.9'); const V = vale(pref, s);
  ok('regra: vale a decisão gravada', /a favor de OCR 802/.test(V.D.decisao)); ok('regra: a próxima batelada também', V.D.proximo.variante === 'OCR 802'); ok('regra: mostra a outra', V.outra && /^Sem preferência clara/.test(V.outra.D.decisao) && V.outra.D.proximo.variante === '');
  ok('regra: nada foi trocado', s.conclusao.versao === 'v2.23' && s.conclusao.em === em);
  pref.usarRegraAtual(s, 'v9.9'); const W = vale(pref, s), H = historia(pref, s);
  ok('trocar por escolha aplica a desta versão', /^Sem preferência clara/.test(W.D.decisao) && !W.outra && s.conclusao.versao === 'v9.9'); ok('a da revelação fica guardada', s.conclusao.original.versao === 'v2.23' && !s.conclusao.original.original);
  ok('a história conta a escolha', H && /^Conclusão revista em .*Você escolheu as regras da v9\.9\. Na revelação, em .*com a v2\.23: Observação de bancada a favor de OCR 802/.test(H.texto), H && H.texto);
  pref.reverConclusao(s, 'v9.9'); ok('e não volta sozinha', s.conclusao.motivo === 'regras'); }
{ /* ficha acrescentada que não muda a conclusão */
  const s = nova({ avaliadores: ['Ana'], modo: 'revezamento' }); AN.gravarConclusao(s, 'v2.23', 'revelacao'); s.avaliadores.push('Bruno'); s.desc.fichas.push(G.ficha('Bruno', ['B', 'A'], base, maisDoce, 'B'));
  ok('ficha nova: antes de abrir, já vale a calculada', /OCR 802 \(B\) 2/.test(vale(AN, s).D.sintese)); AN.reverConclusao(s, 'v2.23'); const H = hist(s);
  ok('ficha nova, mesma conclusão: diz que se manteve', H && /^Dados novos em .*: a conclusão se manteve\. Ficha acrescentada depois da revelação\.$/.test(H.texto), H && H.texto); ok('a confiança passa a contar 2 fichas', /^2 ficha/.test(s.conclusao.confianca.porque)); }
{ /* fichas acrescentadas que viram a conclusão */
  const s = nova({ avaliadores: ['Ana'], modo: 'revezamento' }); AN.gravarConclusao(s, 'v2.23', 'revelacao'); s.desc.fichas.push(G.ficha('Bruno', ['B', 'A'], maisDoce, base, 'A')); AN.reverConclusao(s, 'v2.23'); const H = hist(s);
  ok('ficha nova que muda: revista, com a da revelação', H && /^Conclusão revista em .*Ficha acrescentada depois da revelação\. Na revelação, .*a favor de OCR 802/.test(H.texto) && /^Sem preferência/.test(vale(AN, s).D.decisao), H && H.texto);
  s.desc.fichas.push(G.ficha('Carla', ['A', 'B'], maisDoce, base, 'A')); AN.reverConclusao(s, 'v2.23'); const H2 = hist(s); ok('segunda ficha: conta as duas, guarda a primeira conclusão', /2 fichas acrescentadas/.test(H2.texto) && /a favor de OCR 802/.test(H2.texto) && /a favor de OCR 801: manter/.test(vale(AN, s).D.decisao), H2.texto); }
{ /* ficha sem lado não entra na análise nem na conclusão */
  const s = nova(); AN.gravarConclusao(s, 'v2.23', 'revelacao'); const foto = JSON.stringify(s.conclusao); s.desc.fichas.push(Object.assign(G.ficha('Davi', ['A', 'B'], base, base, 'A'), { ladoPendente: true, semLado: true })); AN.reverConclusao(s, 'v2.23'); ok('ficha sem lado: nada muda', JSON.stringify(s.conclusao) === foto); }
{ /* marcar e desmarcar o preparo */
  const s = nova(); AN.gravarConclusao(s, 'v2.23', 'revelacao'); const foto = JSON.stringify(s.conclusao); s.preparo.destoou = true; AN.reverConclusao(s, 'v2.23'); const H = hist(s);
  ok('preparo destoou: revista', H && /Preparo marcado como destoante/.test(H.texto) && /^Corrigir o preparo/.test(vale(AN, s).D.decisao), H && H.texto); s.preparo.destoou = false; AN.reverConclusao(s, 'v2.23'); ok('desmarcar volta à da revelação, sem história', JSON.stringify(s.conclusao) === foto && !hist(s)); }
{ /* .alog importado depois: o aviso acompanha, a decisão e a data ficam */
  const s = nova(); AN.gravarConclusao(s, 'v2.23', 'revelacao'); const em = s.conclusao.em -= 864e5; s.torra.A.importado = G.alog(349); s.torra.B.importado = G.alog(350); AN.reverConclusao(s, 'v2.24');
  ok('.alog depois: o aviso entra', /^Atenção: os \.alog/.test(s.conclusao.partes.atencao)); ok('.alog depois: sem história, mesma data e versão', !hist(s) && s.conclusao.em === em && s.conclusao.versao === 'v2.23' && !('original' in c(s.conclusao))); }
{ /* adoção registrada */
  const s = nova({ tri: true, desenho: 'semelhanca', n: 24, pdMax: 0.4, avaliadores: ['Ana', 'Bruno'], modo: 'revezamento' }); s.tri.plano = app.OCR.buildPlan({ n: 24, mode: 'revezamento', tasters: ['Ana', 'Bruno'] });
  s.tri.rodadas = s.tri.plano.map((p, i) => ({ taster: p.taster, acerto: i < 6, status: 'valida' })); AN.gravarConclusao(s, 'v2.23', 'revelacao'); ok('semelhança demonstrada', /^sim-ok/.test(s.conclusao.chave), s.conclusao.chave);
  s.adocao = { controle: 'OCR 802', em: Date.now() }; AN.reverConclusao(s, 'v2.23'); const H = hist(s); ok('adoção: revista e contada', H && /Adoção de OCR 802 registrada/.test(H.texto) && /^Você adotou OCR 802/.test(vale(AN, s).D.decisao), H && H.texto); }
{ /* dado novo numa versão com outra regra: diz as duas coisas */
  const s = nova({ avaliadores: ['Ana'], modo: 'revezamento' }); AN.gravarConclusao(s, 'v2.23', 'revelacao'); s.desc.fichas.push(G.ficha('Bruno', ['B', 'A'], base, base, 'nenhuma')); pref.reverConclusao(s, 'v9.9'); const H = historia(pref, s);
  ok('dado e regra novos: diz os dois', H && /Ficha acrescentada depois da revelação; refeita com as regras da v9\.9/.test(H.texto), H && H.texto); }
{ /* impressão de outro cálculo (versão que mudou o que é lido): compara só fichas, preparo e adoção */
  const s = nova({ avaliadores: ['Ana'], modo: 'revezamento' }); AN.gravarConclusao(s, 'v2.23', 'revelacao'); s.conclusao.entradas = 'e0:1:2'; ok('outra impressão, mesmos fatos: vale a gravada', vale(AN, s).c === s.conclusao);
  s.desc.fichas.push(G.ficha('Bruno', ['B', 'A'], base, maisDoce, 'B')); AN.reverConclusao(s, 'v2.23'); ok('outra impressão, ficha nova: refeita', s.conclusao.fatos.fichas === 2 && /^e1:/.test(s.conclusao.entradas)); }
{ /* sessão revelada antes da v2.23 e gravada malformada */
  const s = nova(); s.atualizadaEm = 5; AN.reverConclusao(s, 'v2.23'); ok('sem o campo: grava na abertura', s.conclusao.motivo === 'abertura' && s.atualizadaEm === 5);
  for (const ruim of [null, 1, 'x', [], {}, { versao: 'v1' }, Object.assign(c(s.conclusao), { partes: {} }), Object.assign(c(s.conclusao), { em: 'ontem' }), Object.assign(c(s.conclusao), { proximo: { manter: 'x' } }), Object.assign(c(s.conclusao), { fatos: null })]) {
    const x = c(s); x.conclusao = ruim; ok('malformada é recusada e não quebra: ' + JSON.stringify(ruim).slice(0, 40), !AN.conclusaoOk(ruim) && vale(AN, x).D.decisao && AN.confiancaVigente(x).nivel && !AN.historiaConclusao(ruim) && AN.conclusaoOk(AN.reverConclusao(x, 'v2.23'))); }
  const y = c(s); y.conclusao.original = { x: 1 }; ok('história malformada é ignorada', !AN.historiaConclusao(y.conclusao)); }
{ /* gravada até a v2.29, com o "não percebido" fora da média: continua valendo, e o aviso só aparece quando a decisão passa a dizer outra coisa */
  const antiga = (previsto, destoou) => { const s = nova(); s.desc.fichas[0].eixos[1].docura = { estado: 'nao_percebido', v: null }; if (previsto) s.par.previsto = previsto; s.preparo.destoou = !!destoou;
    fora.gravarConclusao(s, 'v2.29', 'revelacao'); AN.reverConclusao(s, 'v9.9'); return s; };   /* doçura 5 em A, não percebida em B */
  const s = antiga(), V = vale(AN, s); ok('0 na régua, sem previsão: vale a gravada, sem aviso', s.conclusao.versao === 'v2.29' && !V.outra && !hist(s));
  ok('e "Reobservar" acompanha a regra desta versão', /Reobservar: doçura \(OCR 802 −5\)/.test(V.D.proximo.criterio) && !/Reobservar/.test(s.conclusao.proximo.criterio), V.D.proximo.criterio);
  const p = antiga({ docura: 'menos' }, true); ok('previsto, com o preparo destoado: a previsão não entra na decisão, e não há aviso', !vale(AN, p).outra && !/Previsão/.test(AN.decide(p).decisao));
  const q = antiga({ docura: 'menos' }), Q = vale(AN, q); ok('previsto: vale a gravada, e o aviso traz o que ela não diz', !/Previsão/.test(Q.D.decisao) && Q.outra && /1 de 1 na direção prevista/.test(Q.outra.D.decisao), Q.D.decisao);
  const semDelta = t => t.replace(/\([+−±][\d,]+\)/g, '()');   /* a comparação é por código: o tamanho de um Δ citado na frase gravada continua o de então, sem aviso */
  let zeros = 0, avisos = 0, dif = 0, ex = '';
  for (let i = 0; i < 500; i++) { const s = G.sessao(), z = i % 3 > 0 && G.zeros(s); fora.gravarConclusao(s, 'v2.29', 'revelacao'); const g = JSON.stringify(s.conclusao.partes), W = vale(AN, s), D = AN.decide(s); if (z) zeros++; if (W.outra) avisos++;
    if (JSON.stringify(W.D.partes) !== g || W.D.chave !== D.chave || JSON.stringify(W.CF) !== JSON.stringify(AN.confianca(s)) || (W.outra ? W.D.decisao === D.decisao : semDelta(W.D.decisao) !== semDelta(D.decisao)) || (W.outra && !z)) { dif++; ex = ex || W.D.decisao + ' × ' + D.decisao; } }
  ok('500 sessões: vale a gravada, com o mesmo ramo, controle, próxima prova e confiança; o aviso aparece só se a decisão desta versão diz outra coisa', !dif && avisos > 0, dif + ' diferentes · ' + ex);
  console.log('gravadas com o "não percebido" fora da média: ' + zeros + ' com zeros, ' + avisos + ' com aviso; sem zeros, nenhuma'); }
{ /* o objetivo que já termina em ponto não ganha outro no critério */
  const crit = o => { const s = nova(); s.par.objetivo = o; return AN.decide(s).proximo.criterio; }; ok('o critério repete o objetivo com um ponto só', ['coado doce, sem amargor no fim.', 'coado doce, sem amargor no fim. ', 'coado doce, sem amargor no fim'].every(o => crit(o).startsWith('Na ficha cega: coado doce, sem amargor no fim. Preferência pelo objetivo registrada.')), crit('coado doce, sem amargor no fim.')); }
{ /* todos os ramos: gravar, passar pelo JSON e reabrir dá exatamente o que se calcula */
  const ramos = new Set(); let dif = 0, maior = 0;
  for (let i = 0; i < 1500; i++) { const s = G.sessao(), D = AN.decide(s), CF = AN.confianca(s); AN.gravarConclusao(s, 'v2.23', 'revelacao'); maior = Math.max(maior, JSON.stringify(s.conclusao).length); const l = c(s), foto = JSON.stringify(l); AN.reverConclusao(l, 'v9.9');
    const V = vale(AN, l); ramos.add(D.chave.split(' · ')[0]); if (JSON.stringify(l) !== foto || V.outra || V.D.decisao !== D.decisao || V.D.sintese !== D.sintese || JSON.stringify(V.CF) !== JSON.stringify(CF) || JSON.stringify(V.D.proximo) !== JSON.stringify(D.proximo) || AN.historiaConclusao(l.conclusao)) dif++; }
  ok('1500 sessões, ' + ramos.size + ' ramos: a gravada é a calculada', !dif && ramos.size >= 15, dif + ' diferentes'); console.log('ramos: ' + ramos.size + ' · maior conclusão gravada: ' + maior + ' caracteres'); }
{ /* manchete (v2.24): uma frase curta por decisão, e nenhum código ou número da ação se perde na divisão manchete + resto */
  const vistos = {}; let perdidos = 0, longa = '', ex = '';
  for (let i = 0; i < 1500; i++) { const s = G.sessao(), D = AN.decide(s), p = D.partes, r = D.chave.split(' · ')[0], junto = p.forte + ' ' + p.resto; vistos[r] = p.forte;
    if (p.forte.length > longa.length) longa = p.forte; if (!/[.!?]$/.test(p.forte)) ex = ex || 'sem ponto: ' + p.forte;
    const falta = (p.acao.match(/OCR \d+|\d+(?:[.,:/]\d+)*/g) || []).filter(x => !junto.includes(x)); if (falta.length) { perdidos++; ex = ex || falta.join(', ') + ' em «' + p.acao + '» × «' + junto + '»'; } }
  ok('manchete: nada se perde da decisão', !perdidos && !ex, ex); ok('manchete: até 80 caracteres', longa.length <= 80, longa.length + ': ' + longa); console.log('manchetes: ' + Object.keys(vistos).length + ' ramos · a mais longa tem ' + longa.length + ' caracteres'); }
console.log(falhas ? falhas + ' de ' + feitos + ' FALHARAM' : feitos + ' de ' + feitos + ' ok'); process.exit(falhas ? 1 : 0);

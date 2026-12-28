// A hipótese escrita antes da prova e o veredito dela (v2.36): o que se esperava em B contra o que a prova cega mostrou, somando as provas da mesma hipótese.
// O veredito é uma leitura à parte: não entra em decide nem em confianca. uso: node testes/hipotese.js <index.html> <pasta dos .alog>
const { carrega, gerador } = require('./app.js');
const app = carrega(process.argv[2]), C = app.OCR, AN = app.OCRAN, R = C.REGRAS, LOGS = process.argv[3];
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra != null ? '\n        ' + (typeof extra === 'string' ? extra : JSON.stringify(extra)) : '')); } };
const bloco = (nome, f) => { try { f(); } catch (e) { feitos++; falhas++; console.log('FALHA · ' + nome + ' quebrou: ' + e.message); } };
const copia = x => JSON.parse(JSON.stringify(x)), DIA = 864e5, T0 = Date.UTC(2026, 10, 2, 15);

/* uma comparação A/B revelada. o: { a, b: {eixo: nota}, sin: [[sinais de A], [sinais de B]] ou 'nenhum' | null, fica: [[…], […]], pal: [[…], […]], mud, espera, id, cod, dia, fichas } */
let nId = 0;
const H = (id, espera, o) => Object.assign({ id, em: T0 - DIA, txt: '', espera }, o);
function ab(o) {
  o = Object.assign({ mud: ['gás depois do 1C'], cod: ['OCR 801', 'OCR 802'], dia: 0, fichas: 1 }, o);
  const s = C.newSession({ A: o.cod[0], B: o.cod[1], objetivo: 'Melhor para coado V60', mudancas: o.mud, avaliadores: ['Ana'], modo: 'solo', tri: false }); s.id = 's' + nId++; s.criadaEm = s.atualizadaEm = T0 + o.dia * DIA;
  const val = v => v == null ? { estado: 'nao_avaliado', v: null } : v === 0 ? { estado: 'nao_percebido', v: null } : { estado: 'valor', v }, L = i => o.sin === undefined ? { estado: 'nenhum', itens: [] } : o.sin === null ? { estado: 'nao_avaliado', itens: [] } :
    o.sin[i] === null ? { estado: 'nao_avaliado', itens: [] } : o.sin[i].length ? { estado: 'registrado', itens: o.sin[i].map(x => Array.isArray(x) ? { sinal: x[0], intensidade: x[1], fase: '' } : { sinal: x, intensidade: '', fase: '' }) } : { estado: 'nenhum', itens: [] };
  s.desc.fichas = Array.from({ length: o.fichas }, (_, i) => { const troca = i % 2, p = troca ? [1, 0] : [0, 1], lado = x => ({ [p[0]]: x(0), [p[1]]: x(1) });
    return Object.assign({ avaliador: 'Ana' + (i || ''), alocacao: troca ? ['B', 'A'] : ['A', 'B'], travada: true, cega: true, livre: { 0: '', 1: '' }, preferencia: { escolha: o.pref == null ? null : String(p[o.pref]) },
      eixos: lado(j => Object.fromEntries(C.AXES.map(a => [a.k, val(((j ? o.b : o.a) || {})[a.k])]))), sinais: lado(L), descritores: [0, 1].flatMap(j => ((o.pal || [])[j] || []).map(x => Object.assign({ pos: p[j], termo: x[0], familia: '', fase: 'sabor', intensidade: '', origem: 'livre' }, x[1]))) },
      o.fica ? { retrogosto: Object.fromEntries([0, 1].filter(j => o.fica[j]).map(j => [p[j], { fica: o.fica[j] }])) } : {}); });
  s.desc.revelada = true; s.status = 'revelada'; s.preparo.destoou = !!o.destoou; if (o.espera) s.par.hipotese = H(o.id || 'h1', o.espera, o.hip); return s; }
/* uma prova em pares revelada: 9 pares, com tantos acertos na direção pedida */
function pares(o) {
  const s = C.newSession({ A: (o.cod || [])[0] || 'OCR 801', B: (o.cod || [])[1] || 'OCR 802', objetivo: 'x', mudancas: o.mud || ['gás depois do 1C'], avaliadores: ['Ana'], modo: 'solo', pares: 9, alvo: o.alvo }), quer = o.alvo.dir === 'menos' ? 'A' : 'B'; s.id = 's' + nId++; s.criadaEm = T0 + (o.dia || 0) * DIA; let k = 0;
  s.dir.mesas = C.montaMesas({ n: 9, mode: 'solo', tasters: ['Ana'] }); s.dir.mesas.forEach((m, i) => { m.ini = s.criadaEm + i * DIA; m.fim = m.ini + 1; if (k < (o.feitos || 9)) m.resp = [0, 1, 2].map(j => { const letra = k++ < o.acertos ? quer : quer === 'A' ? 'B' : 'A'; return { pos: C.ladoDe(m, j).indexOf(letra), letra, t: m.ini, min: 9, fora: false }; }); });
  s.dir.revelado = true; s.dir.interrompida = k < 9; s.status = k < 9 ? 'interrompida' : 'revelada'; if (o.espera) s.par.hipotese = H(o.id || 'h1', o.espera); return s; }
const v = (...l) => (AN.hipotese(l[l.length - 1], l) || {}).v, le = (...l) => AN.hipotese(l[l.length - 1], l), item = (h, k) => h.itens.find(i => i.k === k), st = (h, k) => item(h, k).st;
const DOCE = { docura: 'mais' }, sobe = d => ({ a: { docura: 5 }, b: { docura: 5 + d }, espera: DOCE });

bloco('o que se espera', () => {
  ok('oito coisas: os seis eixos, amargor e secura', C.ESPERA.map(x => x.k).join() === 'acidez,docura,corpo,finalizacao,complexidade,limpeza,amargor,secura', C.ESPERA.map(x => x.k));
  ok('só o que se conhece, nas três direções', JSON.stringify(C.limpaEspera({ docura: 'mais', amargor: 'menos', corpo: 'igual', sal: 'mais', acidez: 'muito', secura: 1 })) === '{"docura":"mais","corpo":"igual","amargor":"menos"}', C.limpaEspera({ docura: 'mais', amargor: 'menos', corpo: 'igual', sal: 'mais', acidez: 'muito' }));
  ok('sem nada marcado, não há hipótese', [null, undefined, {}, [], 'x', { docura: '' }].every(x => C.limpaEspera(x) === null));
});
bloco('de onde vem a hipótese da sessão', () => {
  const s = ab(sobe(2)), so = ab({ a: {}, b: {} }); so.par.previsto = { corpo: 'menos' }; const nada = ab({ a: {}, b: {} });
  ok('a que foi escrita', AN.hipoteseDe(s).id === 'h1' && AN.hipoteseDe(s).espera.docura === 'mais');
  ok('sessão de antes da v2.36: a previsão vale como hipótese, com a sessão por nome', (h => h && h.id === so.id && h.espera.corpo === 'menos' && h.em === so.criadaEm)(AN.hipoteseDe(so)), AN.hipoteseDe(so));
  ok('prova em pares sem hipótese escrita: a pergunta e a direção são a hipótese', (h => h && h.espera.amargor === 'menos')(AN.hipoteseDe(pares({ alvo: { eixo: 'amargor', dir: 'menos' }, acertos: 5 }))));
  ok('preferência e atributo escrito à mão não são expectativa que se confira', [{ eixo: 'outro', dir: 'mais', prefere: 'geral' }, { eixo: 'outro', dir: 'mais', termo: 'caramelo' }].every(a => AN.hipoteseDe(pares({ alvo: a, acertos: 5 })) === null));
  ok('sem previsão, nada', AN.hipoteseDe(nada) === null && AN.hipotese(nada, [nada]) === null);
  const ruim = ab({ a: {}, b: {} }); ruim.par.hipotese = { id: 3, espera: 'x' }; ruim.par.previsto = { docura: 'mais' }; ok('hipótese ilegível não derruba nada: vale a previsão', AN.hipoteseDe(ruim).id === ruim.id);
});
bloco('uma prova só', () => {
  ok('veio o que se esperava: falta repetir, nunca sustentada', v(ab(sobe(3))) === 'repetir', le(ab(sobe(3))));
  ok('saiu o contrário: contradita', v(ab(sobe(-2))) === 'contradita');
  ok('abaixo de 1 ponto: não apareceu, inconclusiva', v(ab({ a: { docura: 5 }, b: { docura: 5 }, espera: DOCE })) === 'inconclusiva' && st(le(ab({ a: { docura: 5 }, b: { docura: 5 }, espera: DOCE })), 'docura') === 'nada');
  ok('sem as duas notas: inconclusiva, e diz o que faltou avaliar', (h => h.v === 'inconclusiva' && st(h, 'docura') === 'sem' && /doçura/.test(h.porque))(le(ab({ a: { docura: 5 }, b: {}, espera: DOCE }))), le(ab({ a: { docura: 5 }, b: {}, espera: DOCE })));
  const dois = { docura: 'mais', corpo: 'mais' };
  /* sustentar, inteira ou em parte, pede repetição: numa prova só, a parte que veio pode ser sorte */
  ok('uma veio e a outra não: falta repetir, e diz qual não veio', (h => h.v === 'repetir' && /[Nn]ão apareceu .*corpo/.test(h.porque))(le(ab({ a: { docura: 5, corpo: 5 }, b: { docura: 7, corpo: 5 }, espera: dois }))));
  ok('uma veio e a outra foi ao contrário: falta repetir, e diz qual', (h => h.v === 'repetir' && /contrário em corpo/.test(h.porque))(le(ab({ a: { docura: 5, corpo: 5 }, b: { docura: 7, corpo: 3 }, espera: dois }))));
  ok('nenhuma veio e uma foi ao contrário: contradita', v(ab({ a: { docura: 5, corpo: 5 }, b: { docura: 5, corpo: 3 }, espera: dois })) === 'contradita');
  /* a sorte sozinha muda uma nota em 1 ponto ou mais na maior parte das provas (62 a 82 %, simulado): uma prova não nega um "igual" */
  ok('veio, e o que devia ficar igual mudou: não nega numa prova só, e é dito', (h => h.v === 'repetir' && st(h, 'acidez') === 'oscila' && /acidez/i.test(h.cuidado))(le(ab({ a: { docura: 5, acidez: 6 }, b: { docura: 7, acidez: 3 }, espera: { docura: 'mais', acidez: 'igual' } }))), le(ab({ a: { docura: 5, acidez: 6 }, b: { docura: 7, acidez: 3 }, espera: { docura: 'mais', acidez: 'igual' } })));
  ok('veio, e o resto ficou: falta repetir', (h => h.v === 'repetir' && st(h, 'acidez') === 'manteve')(le(ab({ a: { docura: 5, acidez: 6 }, b: { docura: 7, acidez: 6 }, espera: { docura: 'mais', acidez: 'igual' } }))));
  ok('uma veio e a outra ficou sem nota: falta repetir, e diz qual faltou', (h => h.v === 'repetir' && /corpo/.test(h.porque + h.proximo))(le(ab({ a: { docura: 5 }, b: { docura: 7 }, espera: dois }))), le(ab({ a: { docura: 5 }, b: { docura: 7 }, espera: dois })));
  ok('só se esperava igual, e ficou: inconclusiva, porque notas parecidas não provam igualdade', (h => h.v === 'inconclusiva' && /[Ss]emelhança/.test(h.proximo))(le(ab({ a: { docura: 5 }, b: { docura: 5 }, espera: { docura: 'igual' } }))), le(ab({ a: { docura: 5 }, b: { docura: 5 }, espera: { docura: 'igual' } })));
  ok('só se esperava igual, e mudou numa prova: falta repetir, porque a sorte faz isso quase sempre', (h => h.v === 'repetir' && /maior parte/.test(h.porque))(le(ab({ a: { docura: 5 }, b: { docura: 2 }, espera: { docura: 'igual' } }))), le(ab({ a: { docura: 5 }, b: { docura: 2 }, espera: { docura: 'igual' } })));
  ok('o 0 da régua é nota: não percebido em B conta', v(ab({ a: { docura: 4 }, b: { docura: 0 }, espera: { docura: 'menos' } })) === 'repetir');
  ok('duas fichas: vale a média', v(ab(Object.assign({ fichas: 2 }, sobe(2)))) === 'repetir');
});
bloco('amargor e secura, que não têm régua', () => {
  const M = { amargor: 'menos' }, S = { secura: 'menos' }, x = (o, e) => le(ab(Object.assign({ espera: e || M }, o)));
  ok('marcado só em A: diminuiu', (h => st(h, 'amargor') === 'favor' && h.v === 'repetir')(x({ sin: [['amargor áspero'], []] })), x({ sin: [['amargor áspero'], []] }));
  ok('marcado só em B: aumentou', st(x({ sin: [[], ['amargor áspero']] }), 'amargor') === 'contra');
  ok('nas duas, mais forte em A: diminuiu', st(x({ sin: [[['amargor áspero', 'forte']], [['amargor áspero', 'leve']]] }), 'amargor') === 'favor');
  ok('nas duas, sem dizer quanto: não apareceu diferença', st(x({ sin: [['amargor áspero'], ['amargor áspero']] }), 'amargor') === 'nada');
  ok('em nenhuma: não havia o que diminuir, e isso é dito', (h => st(h, 'amargor') === 'sem' && h.v === 'inconclusiva' && /nenhuma das duas/i.test(h.porque))(x({})), x({}));
  ok('em nenhuma, esperando igual: ficou', st(x({}, { amargor: 'igual' }), 'amargor') === 'manteve');
  ok('sinais não avaliados: sem dado', st(x({ sin: null }), 'amargor') === 'sem' && st(x({ sin: [['amargor áspero'], null] }), 'amargor') === 'sem');
  ok('o retrogosto também diz', st(x({ sin: null, fica: [['amargor', 'doçura'], ['doçura']] }), 'amargor') === 'favor' && st(x({ sin: null, fica: [['secura'], ['doçura']] }, S), 'secura') === 'favor');
  ok('a palavra anotada também: Amargo, Adstringência', st(x({ pal: [[['Amargo', {}]], []] }), 'amargor') === 'favor' && st(x({ pal: [[['Adstringência', {}]], []] }, S), 'secura') === 'favor');
  ok('o sinal escrito à mão também', st(x({ sin: [['bem amargo no fim'], []] }), 'amargor') === 'favor' && st(x({ sin: [['boca seca'], []] }, S), 'secura') === 'favor');
  ok('em dúvida não conta; chocolate amargo e ameixa seca são sabores, não amargor nem secura', st(x({ pal: [[['Amargo', { certeza: 'dúvida' }], ['Chocolate amargo', {}]], []] }), 'amargor') === 'sem' && st(x({ pal: [[['Ameixa seca', {}]], []] }, S), 'secura') === 'sem');
  ok('o mesmo escrito de outro jeito, fora da biblioteca, também é sabor', ['chocolate bem amargo', 'cacau amargo', 'chocolate 70% amargo'].every(t => st(x({ pal: [[[t, {}]], []] }), 'amargor') === 'sem'));
  ok('duas fichas que se dividem: sem direção', (s => { const f = s.desc.fichas, troca = f[1].sinais; f[1].sinais = { 0: troca[1], 1: troca[0] }; return st(le(s), 'amargor'); })(ab({ fichas: 2, sin: [['amargor áspero'], []], espera: M })) === 'nada');
});
bloco('somando provas da mesma hipótese', () => {
  const B2 = { cod: ['OCR 801', 'OCR 803'] }, p = (d, o, i) => ab(Object.assign(sobe(d), { dia: i || 0 }, o)), l3 = [p(2), p(3, {}, 7), p(2, B2, 14)];
  ok('três a favor, em duas bateladas de B, com uma mudança só: sustentada', (h => h.v === 'sustentada' && h.n === 3 && h.lotes === 2 && st(h, 'docura') === 'firme')(le(...l3)), le(...l3));
  ok('duas não bastam', v(l3[0], l3[2]) === 'repetir');
  ok('duas a favor, já em duas bateladas de B: falta uma prova, e não outra torra', (h => h.v === 'repetir' && h.lotes === 2 && /^Falta 1 prova a favor\. /.test(h.proximo) && !/torrada de novo/.test(h.proximo) && h.torrar === false)(le(p(2), p(2, { cod: ['OCR 801', 'OCR 803'] }, 7))), le(p(2), p(2, { cod: ['OCR 801', 'OCR 803'] }, 7)));
  { const deA = (...a) => le(...a.map((c, i) => p(2, { cod: [c, 'OCR 80' + (2 + i)] }, 7 * i))), AVISO = /O controle foi sempre a mesma batelada/; ok('B em mais de uma batelada contra a mesma A: o cuidado diz; com A também torrada de novo, não', AVISO.test(deA('OCR 801', 'OCR 801', 'OCR 801').cuidado) && !AVISO.test(deA('OCR 801', 'OCR 811', 'OCR 821').cuidado) && !AVISO.test(le(p(2), p(2, {}, 7)).cuidado), [deA('OCR 801', 'OCR 801', 'OCR 801').cuidado, deA('OCR 801', 'OCR 811', 'OCR 821').cuidado]); }
  ok('três na mesma batelada: falta outra batelada, e o próximo passo é torrar de novo', (h => h.v === 'repetir' && st(h, 'docura') === 'firme' && /[Tt]orr/.test(h.proximo))(le(p(2), p(2, {}, 7), p(2, {}, 14))), le(p(2), p(2, {}, 7), p(2, {}, 14)));
  ok('uma prova sem diferença no meio pede mais: 3 de 4 não basta, 4 de 5 sim', v(p(2), p(0, {}, 1), p(2, B2, 2), p(2, {}, 3)) === 'repetir' && v(p(2), p(0, {}, 1), p(2, B2, 2), p(2, {}, 3), p(2, {}, 4)) === 'sustentada');
  ok('uma contra impede "sustentada", por mais que se repita', v(p(2), p(-2, {}, 1), ...[2, 3, 4, 5, 6, 7].map(i => p(2, i % 2 ? B2 : {}, i))) === 'repetir');
  ok('uma a favor e uma contra: inconclusiva, e diz que discordam', (h => h.v === 'inconclusiva' && /discord/.test(h.porque))(le(p(2), p(-2, {}, 1))), le(p(2), p(-2, {}, 1)));
  ok('a ordem em que as sessões estão guardadas não muda nada', JSON.stringify(AN.hipotese(l3[0], l3)) === JSON.stringify(AN.hipotese(l3[0], l3.slice().reverse())));
  ok('o relatório de qualquer uma das provas lê o mesmo veredito', l3.every(s => AN.hipotese(s, l3).v === 'sustentada'));
  const outra = p(-3, { id: 'h2' }, 20), aberta = p(-3, {}, 21), demo = p(-3, {}, 22), semLado = p(-3, {}, 23); aberta.status = 'descritiva'; aberta.desc.revelada = false; demo.demo = true; semLado.desc.fichas[0].ladoPendente = true;
  ok('outra hipótese, sessão não revelada, demonstração e ficha sem lado não contam', (h => h.v === 'sustentada' && h.n === 3)(AN.hipotese(l3[0], l3.concat(outra, aberta, demo, semLado))), AN.hipotese(l3[0], l3.concat(outra, aberta, demo, semLado)));
  ok('a demonstração lê a própria hipótese, e mais nada', (h => h && h.n === 1)(AN.hipotese(demo, l3.concat(demo))));
  const mal = p(-3, { destoou: true }, 24), h = AN.hipotese(l3[0], l3.concat(mal)); ok('preparo que destoou sai da conta, e a prova aparece como fora', h.v === 'sustentada' && h.n === 3 && h.provas.length === 4 && /preparo/.test(h.provas[3].fora), h.provas);
  ok('só com provas fora da conta: inconclusiva', (x => x.v === 'inconclusiva' && /preparo/.test(x.porque))(le(mal)), le(mal));
  const q = (d, i, o, e) => ab(Object.assign({ a: { docura: 5, corpo: 5 }, b: { docura: 7, corpo: 5 + d }, espera: e || { docura: 'mais', corpo: 'igual' }, dia: i }, o));
  ok('o que devia ficar igual e foi para os dois lados não mudou', (h => h.v === 'sustentada' && st(h, 'corpo') === 'manteve')(le(q(1, 0), q(-1, 1), q(0, 2, B2))), le(q(1, 0), q(-1, 1), q(0, 2, B2)));
  ok('mudou em 2 de 3 para o mesmo lado: ainda pode ser sorte, mas o relatório avisa', (h => h.v === 'sustentada' && st(h, 'corpo') === 'oscila' && /corpo/i.test(h.cuidado) && /2 de 3/.test(h.cuidado))(le(q(-1, 0), q(-2, 1), q(0, 2, B2))), le(q(-1, 0), q(-2, 1), q(0, 2, B2)));
  ok('mudou nas 3 para o mesmo lado: só uma parte se sustenta', (h => h.v === 'parcial' && st(h, 'corpo') === 'mudou' && /corpo/.test(h.porque))(le(q(-1, 0), q(-2, 1), q(-1, 2, B2))), le(q(-1, 0), q(-2, 1), q(-1, 2, B2)));
  ok('só se esperava igual, e mudou nas 3 para o mesmo lado: contradita', v(...[0, 1, 2].map(i => q(-2, i, {}, { corpo: 'igual' }))) === 'contradita');
  const DCi = { docura: 'mais', corpo: 'mais' }; ok('o que veio se repetiu e o resto não: parte', v(q(0, 0, {}, DCi), q(0, 1, {}, DCi), q(0, 2, B2, DCi)) === 'parcial' && v(q(-2, 0, {}, DCi), q(-2, 1, {}, DCi), q(-2, 2, B2, DCi)) === 'parcial');
  ok('o mesmo em duas provas ainda não', v(q(0, 0, {}, DCi), q(0, 1, B2, DCi)) === 'repetir'); ok('o que veio se repetiu, e o resto nunca foi avaliado: parte, e diz o que avaliar', (h => h.v === 'parcial' && /corpo/.test(h.proximo))(le(...[0, 1, 2].map(i => ab(Object.assign({}, sobe(2), { espera: DCi, dia: i, a: { docura: 5 }, b: { docura: 7 } }, i > 1 ? B2 : {}))))));
});
bloco('bateladas', () => {
  const com = (cod, data, i) => { const s = ab(Object.assign(sobe(2), { cod: ['OCR 801', cod], dia: i })); if (data) s.torra.B.importado = { arquivo: 'x', data, unidade: '°C', campos: {}, eventos: [], avisos: [] }; return s; };
  ok('o mesmo código, com e sem .alog, é a mesma batelada', le(com('OCR 802', '2026-11-01 10:00', 0), com('OCR 802', '', 1), com('OCR 802', '2026-11-01 10:00', 2)).lotes === 1);
  ok('o mesmo código com datas de torra diferentes são duas', le(com('OCR 802', '2026-11-01 10:00', 0), com('OCR 802', '2026-11-08 10:00', 8)).lotes === 2);
  ok('códigos diferentes são duas; caixa e espaço não contam', le(com('OCR 802', '', 0), com('OCR 803', '', 1)).lotes === 2 && le(com('OCR 802', '', 0), com('ocr  802 ', '', 1)).lotes === 1);
});
bloco('de onde veio o efeito', () => {
  const tres = (mud, mexe) => { const l = [0, 1, 2].map(i => ab(Object.assign(sobe(2), { mud, dia: i, cod: ['OCR 801', i === 2 ? 'OCR 803' : 'OCR 802'] }))); if (mexe) l.forEach(mexe); return le(...l); };
  ok('duas mudanças: o efeito se repete, mas não se sabe de qual', (h => h.v === 'parcial' && !h.isolada && /2 coisas/.test(h.porque))(tres(['gás depois do 1C', 'carga mais fria'])), tres(['gás depois do 1C', 'carga mais fria']));
  ok('mudança não escrita: também não', (h => h.v === 'parcial' && !h.isolada && /não .*escrit/.test(h.porque))(tres([])), tres([]));
  const imp = (carga, kg) => ({ arquivo: 'x.alog', data: '', unidade: '°C', campos: { carga: { v: carga, o: 'medido', u: '°C' }, pesoVerde: { v: kg, o: 'registro', u: 'kg' } }, eventos: [], avisos: [] });
  const poe = (a, b) => s => { s.torra.A.importado = imp(...a); s.torra.B.importado = imp(...b); };
  ok('os arquivos da torra mostram outra decisão diferente: diz qual', (h => h.v === 'parcial' && !h.isolada && /carga/.test(h.porque))(tres(['gás depois do 1C'], poe([200, 4], [208, 4]))), tres(['gás depois do 1C'], poe([200, 4], [208, 4])));
  ok('iguais no resto: isolada', (h => h.v === 'sustentada' && h.isolada)(tres(['gás depois do 1C'], poe([200, 4], [201, 4]))));
  ok('já na primeira prova o relatório avisa', (h => h.v === 'repetir' && /2 coisas/.test(h.cuidado))(le(ab(Object.assign(sobe(2), { mud: ['gás', 'carga'] })))), le(ab(Object.assign(sobe(2), { mud: ['gás', 'carga'] }))));
});
bloco('prova em pares', () => {
  const D = { eixo: 'docura', dir: 'mais' }, f = (d, o) => ab(Object.assign(sobe(d), o)), B2 = { cod: ['OCR 801', 'OCR 803'], dia: 30 };
  ok('confirmada: firme, mas numa batelada só', (h => h.v === 'repetir' && st(h, 'docura') === 'firme' && /[Tt]orr/.test(h.proximo))(le(f(2), pares({ alvo: D, acertos: 9, espera: DOCE, dia: 7 }))), le(f(2), pares({ alvo: D, acertos: 9, espera: DOCE, dia: 7 })));
  ok('confirmada, e a batelada nova também veio: sustentada', v(f(2), pares({ alvo: D, acertos: 9, espera: DOCE, dia: 7 }), f(2, B2)) === 'sustentada');
  ok('contrária: contradita, mesmo com a ficha da mesma batelada a favor', v(f(2), pares({ alvo: D, acertos: 0, espera: DOCE, dia: 7 })) === 'contradita');
  ok('não confirmada: vale mais que a ficha da mesma batelada, e a hipótese fica inconclusiva', (h => h.v === 'inconclusiva' && st(h, 'docura') === 'nada')(le(f(2), pares({ alvo: D, acertos: 6, espera: DOCE, dia: 7 }))), le(f(2), pares({ alvo: D, acertos: 6, espera: DOCE, dia: 7 })));
  ok('interrompida não diz nada: continua valendo a ficha', v(f(2), pares({ alvo: D, acertos: 6, feitos: 6, espera: DOCE, dia: 7 })) === 'repetir');
  ok('os pares só respondem pelo que perguntaram', (h => st(h, 'docura') === 'firme' && st(h, 'corpo') === 'sem' && h.v === 'repetir')(le(pares({ alvo: D, acertos: 9, espera: { docura: 'mais', corpo: 'mais' } }))), le(pares({ alvo: D, acertos: 9, espera: { docura: 'mais', corpo: 'mais' } })));
  ok('menos amargor, confirmado em pares', st(le(pares({ alvo: { eixo: 'amargor', dir: 'menos' }, acertos: 9, espera: { amargor: 'menos' } })), 'amargor') === 'firme');
  /* confirmar em pares: o que se previu vem antes do que mais mudou, que pode ter mudado por sorte */
  const c = (e, o) => { const s = ab(Object.assign({ a: { docura: 5, corpo: 4 }, b: { docura: 6, corpo: 7 }, pref: 1 }, o)); if (e) s.par.hipotese = H('h1', e); return JSON.stringify(AN.paraPares(s)); };
  ok('sem hipótese, o que mais mudou; com ela, o que se esperava e veio', c() === '{"eixo":"corpo","dir":"mais"}' && c(DOCE) === '{"eixo":"docura","dir":"mais"}', [c(), c(DOCE)]);
  ok('amargor esperado e visto também se confirma em pares', c({ amargor: 'menos' }, { sin: [['amargor áspero'], []] }) === '{"eixo":"amargor","dir":"menos"}', c({ amargor: 'menos' }, { sin: [['amargor áspero'], []] }));
  ok('o que se esperava e não veio não é o que se confirma', c({ acidez: 'mais' }) === '{"eixo":"corpo","dir":"mais"}', c({ acidez: 'mais' }));
});
bloco('semelhança demonstrada no triângulo', () => {
  const s = ab({ a: { docura: 5 }, b: { docura: 5 }, espera: { docura: 'igual' } }); s.modulos.tri = true; Object.assign(s.tri, { nPlanejado: 42, desenho: 'semelhanca', pdMax: 0.3, revelado: true, plano: C.buildPlan({ n: 42, mode: 'solo', tasters: ['Ana'] }) });
  s.tri.rodadas = s.tri.plano.map((p, i) => { const o = C.oddOf(p.order), acerto = i < 14; return { planoIdx: i, taster: p.taster, order: p.order, impar: o.pos, escolha: acerto ? o.pos : (o.pos + 1) % 3, acerto, status: 'valida', t: 1 }; });
  ok('quem esperava igual e demonstrou semelhança tem a hipótese sustentada', C.triStats(s).sim.similar && v(s) === 'sustentada', le(s));
});
bloco('quando foi escrita', () => {
  const s = (data, em) => { const x = ab(Object.assign(sobe(2), { hip: { em } })); if (data) x.torra.B.importado = { arquivo: 'x', data, unidade: '°C', campos: {}, eventos: [], avisos: [] }; return le(x).antes; }, torra = new Date(2026, 9, 20, 10, 30).getTime();
  ok('antes da torra de B', s('2026-10-20 10:30', torra - 36e5) === 'torra'); ok('depois da torra e antes da prova', s('2026-10-20 10:30', torra + 36e5) === 'prova'); ok('sem a data da torra, só se sabe que foi antes da prova', s('', torra - 36e5) === 'prova');
});
bloco('todas as hipóteses, para o Histórico', () => {
  const a = ab(Object.assign(sobe(2), { dia: 0 })), b = ab(Object.assign(sobe(2), { dia: 9 })), c = ab({ a: { corpo: 5 }, b: { corpo: 3 }, espera: { corpo: 'mais' }, id: 'h2', dia: 5, mud: ['carga mais fria'] }), d = ab({ a: {}, b: {} }), e = ab(Object.assign(sobe(2), { id: 'h3' })); e.demo = true;
  const l = AN.hipoteses([a, c, d, b, e]); ok('uma linha por hipótese, a da prova mais nova primeiro, sem demonstração', l.map(h => h.id).join() === 'h1,h2' && l[0].n === 2 && l[1].v === 'contradita', l.map(h => [h.id, h.n, h.v]));
  ok('cada uma diz a mudança que testou', l[0].mud.join() === 'gás depois do 1C' && l[1].mud.join() === 'carga mais fria', l.map(h => h.mud)); ok('sem hipótese, lista vazia', AN.hipoteses([d]).length === 0 && AN.hipoteses([]).length === 0);
  /* o mesmo nome com outra expectativa (um arquivo mexido, dois aparelhos) são duas: nenhuma some da lista */
  { const e2 = JSON.parse(JSON.stringify(a)); e2.id = 'outra'; e2.criadaEm += 864e5; e2.par.hipotese.espera = { acidez: 'menos' }; const l2 = AN.hipoteses([a, e2]); ok('mesmo nome, outra expectativa: as duas na lista', l2.length === 2 && new Set(l2.map(h => h.diz)).size === 2, l2.map(h => [h.id, h.diz])); }
  /* o custo cresce com as sessões, não com o quadrado delas: conta quantas vezes a hipótese de cada sessão é lida, que não depende do computador */
  { let lidas = 0; const n = 80, l3 = Array.from({ length: n }, (_, i) => { const s = ab(Object.assign(sobe(2), { id: 'n' + i, dia: i })), h = s.par.hipotese; Object.defineProperty(s.par, 'hipotese', { get() { lidas++; return h; }, enumerable: true }); return s; });
    const q = AN.hipoteses(l3).length, lista = lidas; lidas = 0; l3.forEach(s => AN.hipotese(s, l3)); ok('com ' + n + ' sessões, cada hipótese é lida poucas vezes', q === n && lista <= 8 * n, [q, lista, lidas]); }
  /* nem relê a biblioteca a cada palavra anotada: conta quantos textos são postos sem acento, na segunda vez */
  { const s = ab({ a: { docura: 5 }, b: { docura: 7 }, espera: { docura: 'mais', amargor: 'menos', secura: 'menos' }, pal: [[['Amargo'], ['noz-moscada'], ['mel']], [['boca seca'], ['rapadura'], ['cacau']]] }); AN.hipotese(s, [s]); let n = 0; const T = AN.hipotese.constructor("return ''.__proto__")(), era = T.normalize;   /* o texto do app mora noutro contexto */
    T.normalize = function (f) { n++; return era.call(this, f); }; try { AN.hipotese(s, [s]); } finally { T.normalize = era; } ok('seis palavras anotadas pedem poucas dezenas de comparações', n > 0 && n < 100, n); }
});
bloco('o que vem de um arquivo', () => {
  /* uma data fora do que existe derrubava a exportação da sessão (toISOString) */
  { const da = em => AN.limpaHipotese({ id: 'x', em, txt: '', espera: DOCE }); ok('uma data que não existe não vale', [1e300, 8.64e15 + 1, -1e20, NaN, Infinity, '2026', null].every(em => da(em) === null) && da(T0) && da(0), [1e300, 8.64e15 + 1, -1e20].map(em => !!da(em))); }
  const l = AN.limpaHipotese, boa = { id: 'h1', em: 5, txt: 'porque sim', espera: { docura: 'mais' } };
  ok('a boa entra como está', JSON.stringify(l(copia(boa))) === JSON.stringify(boa)); ok('sem id, sem hora ou sem expectativa que se leia, sai', [null, 3, [], {}, { id: '', em: 5, espera: boa.espera }, { id: 'h', em: 'x', espera: boa.espera }, { id: 'h', em: 5, espera: { x: 'mais' } }].every(x => l(x) === null));
  ok('o que sobra é limpo', JSON.stringify(l({ id: 'h1', em: 5, txt: 7, espera: { docura: 'mais', x: 'y' }, outro: 1 })) === '{"id":"h1","em":5,"txt":"","espera":{"docura":"mais"}}', l({ id: 'h1', em: 5, txt: 7, espera: { docura: 'mais', x: 'y' }, outro: 1 })); ok('texto sem fim é cortado', l(Object.assign(copia(boa), { txt: 'a'.repeat(5000) })).txt.length <= 600);
});
bloco('a expectativa em palavras', () => {
  const t = AN.esperaTxt; ok('uma, duas e três direções', t({ docura: 'mais' }) === 'mais doçura' && t({ docura: 'mais', amargor: 'menos' }) === 'mais doçura e menos amargor' && t({ docura: 'mais', finalizacao: 'mais', amargor: 'menos', corpo: 'igual' }) === 'mais doçura e finalização, menos amargor e corpo igual', [t({ docura: 'mais', amargor: 'menos' }), t({ docura: 'mais', finalizacao: 'mais', amargor: 'menos', corpo: 'igual' })]);
  ok('várias iguais', t({ docura: 'igual', corpo: 'igual' }) === 'doçura e corpo iguais', t({ docura: 'igual', corpo: 'igual' }));
});
/* a sorte: sem efeito nenhum, quantas vezes a hipótese chega a "sustentada" olhando a cada prova; e com um efeito claro, se ela consegue chegar. Uma ficha por prova, notas inteiras,
   erro de 1 ponto, metade dele comum à xícara: SIMULAÇÃO, com a própria função do app */
bloco('a sorte não sustenta uma hipótese', () => {
  let sem = 4321; const r = () => (sem = (sem * 1103515245 + 12345) % 2147483648) / 2147483648, g = () => Math.sqrt(-2 * Math.log(r() || 1e-9)) * Math.cos(2 * Math.PI * r());
  const chega = (efeito, erro, max, vezes) => { let k = 0; for (let i = 0; i < vezes; i++) { const l = []; for (let j = 0; j < max; j++) { const n = d => Math.max(0, Math.min(10, Math.round(5.5 + d + (g() + g()) * erro / Math.SQRT2)));
    l.push(ab({ a: { docura: n(0) }, b: { docura: n(efeito) }, espera: DOCE, dia: j, cod: ['OCR 801', j % 2 ? 'OCR 803' : 'OCR 802'] })); if (AN.hipotese(l[0], l).v === 'sustentada') { k++; break; } } } return k / vezes; };
  const azar = [0.7, 1, 1.5].map(e => chega(0, e, 8, 700)), clara = chega(3, 1, 5, 200); ok('sem efeito, no máximo 1 em 10 em até oito provas', azar.every(x => x <= 0.115), azar); ok('com um efeito de 3 pontos, quase sempre em até cinco provas', clara >= 0.85, clara); if (process.argv.includes('-v')) console.log('sorte (erro 0,7 · 1 · 1,5):', azar, '· efeito claro:', clara);
});
bloco('nada disso decide', () => {
  if (!LOGS) return ok('passe a pasta dos .alog', false); const G = gerador(app, LOGS, 36); let difs = 0, textos = []; const porId = {}, todas = [];
  for (let i = 0; i < 240; i++) { const s = i % 4 ? G.sessao() : G.pares(); if (i % 3) { G.zeros(s); G.guia(s); } s.id = 'g' + i; s.criadaEm = T0 + i * DIA; const antes = JSON.stringify([AN.decide(s), AN.confianca(s)]), nua = copia(s); AN.gravarConclusao(nua, 'x', 'revelacao');
    s.par.hipotese = H('g' + (i % 40), (e => i % 5 ? e : Object.assign({ amargor: 'menos', secura: 'menos' }, e))({ docura: 'mais', acidez: ['igual', 'menos', 'mais'][i % 3] })); const depois = JSON.stringify([AN.decide(s), AN.confianca(s)]), com = copia(s); AN.gravarConclusao(com, 'x', 'revelacao'); com.conclusao.em = nua.conclusao.em;
    if (antes !== depois || JSON.stringify(nua.conclusao) !== JSON.stringify(com.conclusao)) difs++; s.par.B.ocr += i % 80 > 39 ? 'b' : ''; todas.push(s); }
  ok('decisão, confiança e conclusão gravada iguais com e sem hipótese', difs === 0, difs);
  todas.forEach(s => { const h = AN.hipotese(s, todas); textos.push(h.titulo, h.porque, h.proximo, h.cuidado || '.'); porId[h.v] = (porId[h.v] || 0) + 1; h.provas.forEach(p => Object.values(p.itens).forEach(x => textos.push(x.txt))); });
  ok('os vereditos aparecem nas sessões geradas', porId.contradita && porId.inconclusiva && porId.repetir && (porId.parcial || porId.sustentada), porId);
  const ruins = [...new Set(textos)].filter(t => typeof t !== 'string' || !t || /undefined|null|NaN|\[object|  | ,| \.(?!alog)|\.\.|,,|\bcausad|comprovad|\bprova que\b/.test(t)); ok('textos inteiros, sem prometer causa nem prova', ruins.length === 0, ruins.slice(0, 4));
  const DE_NOVO = /a variante torrada de novo|Torre a variante de novo com a mesma mudança/, hs = todas.map(s => AN.hipotese(s, todas)), pede = hs.filter(h => DE_NOVO.test(h.proximo)), outra = hs.filter(h => /Torre a variante de novo mudando uma coisa só/.test(h.proximo));
  ok('quando o próximo passo é torrar B de novo com a mesma mudança, a conta o diz também em dado; torrar mudando outra coisa não é isso', pede.length > 20 && outra.length > 0 && hs.every(h => h.torrar === DE_NOVO.test(h.proximo)), [pede.length, outra.length]);
  ok('todo texto do veredito diz para quem vale ou o que falta', todas.every(s => { const h = AN.hipotese(s, todas); return h.porque.length > 20 && h.proximo.length > 15; }));
});
bloco('sessão antiga, só com a previsão', () => {
  if (!LOGS) return ok('passe a pasta dos .alog', false); const G = gerador(app, LOGS, 91); let com = 0, vieram = 0; const dif = [];
  for (let i = 0; i < 400; i++) { const s = G.sessao(); if (i % 2) G.zeros(s); delete s.par.hipotese; if (!s.par.previsto || !(s.desc && s.desc.revelada)) continue; const P = AN.previsao(s).filter(x => x.st !== 'sem-dado'), h = AN.hipotese(s, []), I = h ? Object.values(h.provas[0].itens).filter(x => x.st !== 'sem') : [], ve = I.filter(x => x.st === 'favor' || x.st === 'manteve').length, q = P.filter(x => x.st === 'confirma').length;
    com++; vieram += q; if (P.length !== I.length || q !== ve) dif.push([P.map(x => x.k + x.st), I.map(x => x.st)]); }
  ok('a conta de cada sessão é a que a previsão já mostrava', com > 60 && vieram > 60 && !dif.length, [com, vieram, dif.length, dif[0]]);
});
console.log(falhas ? falhas + ' de ' + feitos + ' falharam' : 'hipotese: ' + feitos + ' conferências, 0 falhas'); process.exit(falhas ? 1 : 0);

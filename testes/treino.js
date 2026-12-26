/* Treino que pergunta (v2.34): o que se pergunta tem resposta única e não a entrega; a volta espaçada, contra uma conta refeita aqui; o que o app sugere e por quê; o que entra pelo backup.
   uso: node testes/treino.js index.html */
const { carrega } = require('./app.js'), app = carrega(process.argv[2] || 'index.html'), LX = app.OCRLEX, AN = app.OCRAN, C = app.OCR;
let n = 0; const falhas = [];
function ok(nome, passou, viu) { n++; if (!passou) falhas.push(nome + (viu === undefined ? '' : '\n        veio: ' + JSON.stringify(viu).slice(0, 420))); }
function bloco(nome, f) { try { f(); } catch (e) { n++; falhas.push(nome + ' parou: ' + e.message.slice(0, 160)); } }
const DIA = 864e5, H0 = new Date(2027, 0, 4, 10, 0).getTime(), em = (d, h) => H0 + d * DIA + (h || 0) * 36e5, sem = s => String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
/* sorteio com semente: o mesmo teste dá a mesma rodada */
const sorte = s => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
const T = LX.treino || {}, M = T.MISSOES || [], roda = (id, t, era) => { const q = T.missao(id).itens.map(i => i.nome); return { t, id, quis: q, era: era ? era.map(i => q[i]) : q }; };

bloco('os exercícios', () => {
  ok('há exercício para cada confusão que o pedido cita', ['Adstring', 'Amarg', 'Caramelo', 'Vinhoso'].every(x => M.some(m => m.itens.some(i => (i.termo || i.nome).startsWith(x)))), M.map(m => m.titulo));
  ok('três referências em cada um, com nomes diferentes', M.length >= 8 && M.every(m => m.itens.length === 3 && new Set(m.itens.map(i => sem(i.nome))).size === 3), M.map(m => m.itens.length));
  ok('todo item tem um termo da biblioteca, o que preparar e o que observar', M.every(m => m.itens.every(i => LX.termo(i.termo || i.nome) && i.ref && i.como)), M.map(m => m.itens.filter(i => !LX.termo(i.termo || i.nome) || !i.ref || !i.como).map(i => i.nome)));
  /* a referência que não se põe na boca manda no exercício inteiro */
  ok('basta uma ser só de cheirar para todas se cheirarem', M.every(m => (m.uso === 'cheirar') === m.itens.some(i => i.uso === 'cheirar')) && M.some(m => m.uso === 'provar') && M.some(m => m.uso === 'cheirar'), M.map(m => m.uso));
  ok('códigos únicos, e nenhum é "palavras"', new Set(M.map(m => m.id)).size === M.length && !M.some(m => m.id === 'palavras'));
  const p = T.missao('par:Caramelo|Mel'); ok('o par que ficou em dúvida vira exercício de dois', p && p.itens.length === 2 && p.itens[0].nome === 'Caramelo' && p.itens[1].nome === 'Mel' && p.titulo === 'Caramelo × mel', p);
  ok('a ordem dos nomes não cria outro exercício', T.missao('par:Mel|Caramelo').id === 'par:Caramelo|Mel' && T.idPar('Rapadura', 'Açúcar mascavo') === T.idPar('Açúcar mascavo', 'Rapadura'));
  ok('par com nome que não existe não vira nada', T.missao('par:Caramelo|Xis') === null && T.missao('nada') === null && T.missao('par:Caramelo|Caramelo') === null);
});

/* a mesma volta, contada de outro jeito: dia a dia, com o calendário na mão */
function minhaVolta(rs) { const E = [1, 3, 7, 21, 60], dias = {}; rs.slice().sort((a, b) => a.t - b.t).forEach(r => { const d = new Date(r.t), k = Math.round(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / DIA); if (!(k in dias)) dias[k] = r.quis.every((x, i) => x === r.era[i]); });
  let nv = 0, le = 0, ant = null, volta = null; Object.keys(dias).map(Number).sort((a, b) => a - b).forEach(d => { if (!dias[d]) { nv = 0; le = 0; volta = d + 1; } else { if (ant != null) le = Math.max(le, d - ant); if (!nv) nv = 1; else if (d - ant >= E[nv - 1]) nv = Math.min(5, nv + 1); volta = d + E[nv - 1]; } ant = d; });
  return { nivel: nv, lembrou: le, volta }; }
const diaN = t => { const d = new Date(t); return Math.round(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / DIA); };

bloco('a volta espaçada', () => {
  const id = M[0].id, a = l => T.andamento(l, id, em(0)), dd = x => x.volta - diaN(H0);
  ok('sem nada feito, não há volta', a([]).n === 0 && a([]).volta == null && a([]).vence === false, a([]));
  let x = a([roda(id, em(0))]); ok('tudo certo: volta amanhã', dd(x) === 1 && x.nivel === 1 && x.lembrou === 0 && x.certos === 3 && x.total === 3, x);
  x = a([roda(id, em(0)), roda(id, em(1)), roda(id, em(4)), roda(id, em(11)), roda(id, em(32))]); ok('certo a cada volta: 1, 3, 7, 21 e 60 dias', dd(x) === 32 + 60 && x.nivel === 5 && x.lembrou === 21, x);
  x = a([roda(id, em(0)), roda(id, em(1)), roda(id, em(4)), roda(id, em(5), [1, 0, 2])]); ok('um erro traz de volta no dia seguinte', dd(x) === 6 && x.nivel === 0 && x.lembrou === 0, x);
  x = a([roda(id, em(0)), roda(id, em(1)), roda(id, em(2))]); ok('certo antes da hora não sobe: o intervalo não foi testado', x.nivel === 2 && dd(x) === 5 && x.lembrou === 1, x);
  x = a([roda(id, em(0), [1, 0, 2]), roda(id, em(0, 1)), roda(id, em(0, 2))]); ok('no mesmo dia, só a primeira mede a memória', x.nivel === 0 && dd(x) === 1 && x.n === 3 && x.certos === 7 && x.total === 9, x);
  ok('a ordem em que foram gravadas não muda nada', JSON.stringify(a([roda(id, em(4)), roda(id, em(0)), roda(id, em(1))])) === JSON.stringify(a([roda(id, em(0)), roda(id, em(1)), roda(id, em(4))])));
  x = T.andamento([roda(id, em(0)), roda(M[1].id, em(0), [1, 0, 2])], id, em(0)); ok('um exercício não conta no outro', x.n === 1 && x.certos === 3, x);
  ok('vence no dia da volta, a qualquer hora', T.andamento([roda(id, em(0))], id, em(0, 13)).vence === false && T.andamento([roda(id, em(0))], id, em(1, -9)).vence === true);
  const r = sorte(7); let ruim = null; for (let k = 0; k < 400 && !ruim; k++) { const l = []; let d = 0; for (let j = 0; j < 1 + r() * 9; j++) { d += Math.floor(r() * 9); l.push(roda(id, em(d, Math.floor(r() * 10)), r() < 0.3 ? [1, 0, 2] : null)); } const v = T.andamento(l, id, em(0)), w = minhaVolta(l); if (v.nivel !== w.nivel || v.lembrou !== w.lembrou || v.volta !== w.volta) ruim = [v, w]; }
  ok('400 histórias sorteadas: a mesma conta refeita à parte', !ruim, ruim);
});

bloco('acaso e trocas', () => {
  const id = M[0].id, q = M[0].itens.map(i => i.nome), x = T.andamento([roda(id, em(0), [1, 0, 2]), roda(id, em(1), [1, 2, 0]), roda(id, em(2))], id, em(2));
  /* em 3 copos embaralhados, um acerta por sorte, em média: conferido contando as 6 ordens */
  const perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]], media = perms.reduce((s, p) => s + p.filter((v, i) => v === i).length, 0) / 6;
  ok('por sorte, um copo certo por rodada de três', media === 1 && x.sorte === 3 * media, [media, x.sorte]);
  const p2 = T.andamento([{ t: em(0), id: 'par:Caramelo|Mel', quis: ['Caramelo', 'Mel'], era: ['Mel', 'Caramelo'] }], 'par:Caramelo|Mel', em(0)); ok('com dois copos, também um', p2.sorte === 1 && p2.certos === 0 && p2.total === 2, p2);
  ok('conta o que foi trocado com o quê, sem ordem, do mais repetido ao menos', x.trocas[0] && [x.trocas[0].a, x.trocas[0].b].sort().join() === [q[0], q[1]].sort().join() && x.trocas[0].n === 2, x.trocas);
});

/* uma palavra do nome (ou de um sinônimo) dentro da pergunta já é a resposta, mesmo com outro fim: "milho cozido" e "cozida", "cereal cru" e "crua" */
const LIGA = new Set(['com', 'sem', 'dos', 'das', 'que', 'uma']), miolo = s => sem(s).split(' ').filter(w => w.length > 2 && !LIGA.has(w)), mesma = (a, b) => { const m = Math.min(a.length, b.length, 4); return a.slice(0, m) === b.slice(0, m); };
const diz = (t, txt) => [t.nome].concat(t.sinonimos || []).some(z => miolo(z).some(w => miolo(txt).some(v => mesma(w, v))));
bloco('as perguntas de palavras', () => {
  let pares = 0, entrega = [], dubia = [], feia = [];
  for (let k = 0; k < 300; k++) T.perguntas([], [], em(0), sorte(k)).forEach(p => { pares++; const c = LX.termo(p.certa), o = LX.termo(p.outra);
    if (!c || !o || p.ops.length !== 2 || !p.ops.includes(p.certa) || !p.ops.includes(p.outra)) dubia.push(p);
    /* a característica é da certa, e não da outra: conferido na biblioteca */
    const s = LX.separa(p.certa, p.outra).find(z => z[0] === p.q); if (!s || s[1] !== p.dica || s[2] === p.dica) dubia.push(p);
    if (diz(c, p.q + ' ' + p.dica) || diz(o, p.q + ' ' + p.dica)) entrega.push([p.certa, p.outra, p.q, p.dica]);
    if (!p.porque || !/[.!?]$/.test(p.porque)) feia.push(p); });
  ok('toda pergunta tem uma resposta só, tirada da biblioteca', pares >= 1800 && !dubia.length, [pares, dubia[0]]);
  ok('nenhuma traz o nome ou o sinônimo na própria pergunta', !entrega.length, entrega.slice(0, 5));
  ok('toda resposta vem com o que separa as duas', !feia.length, feia[0]);
  const r = T.perguntas([], [], em(0), sorte(3)); ok('seis por rodada, sem repetir o par', r.length === 6 && new Set(r.map(p => [p.certa, p.outra].sort().join())).size === 6, r);
  ok('começa variado: no máximo duas da mesma família', Object.values(r.reduce((m, p) => { const f = LX.termo(p.certa).familia; m[f] = (m[f] || 0) + 1; return m; }, {})).every(v => v <= 2));
  let esq = 0, tot = 0; for (let k = 0; k < 400; k++) T.perguntas([], [], em(0), sorte(k)).forEach(p => { tot++; if (p.ops[0] === p.certa) esq++; }); ok('a certa cai dos dois lados por igual', Math.abs(esq / tot - 0.5) < 0.04, esq / tot);
  const todas = new Set(); for (let k = 0; k < 600; k++) T.perguntas([], [], em(0), sorte(k)).forEach(p => todas.add([p.certa, p.outra].sort().join('|'))); const possiveis = LX.PARES.filter(p => { const t = [LX.termo(p[0]), LX.termo(p[1])]; return LX.separa(p[0], p[1]).some(q => !t.some(x => diz(x, q.join(' ')))); }).map(p => p.slice(0, 2).sort().join('|'));
  ok('todos os pares que têm o que perguntar aparecem', todas.size === possiveis.length && possiveis.length >= 40, [todas.size, possiveis.length, possiveis.filter(k => !todas.has(k))]);
});

bloco('a volta das palavras', () => {
  const vistos = new Set(); for (let s = 0; s < 600; s++) T.perguntas([], [], em(0), sorte(s)).forEach(y => vistos.add([y.certa, y.outra].sort().join('|'))); const p = LX.PARES.filter(x => vistos.has([x[0], x[1]].sort().join('|'))), k = x => [x[0], x[1]].sort().join('|'), pega = (reg, d, s) => T.perguntas(reg, [], em(d), sorte(s)).map(x => [x.certa, x.outra].sort().join('|'));
  const reg = [{ t: em(0), id: 'palavras', r: [[p[0][0], p[0][1], 0], [p[1][0], p[1][1], 1], [p[2][1], p[2][0], 1]] }];
  let sempre = true, hoje = false; for (let s = 0; s < 60; s++) { const am = pega(reg, 1, s); if (!am.slice(0, 3).includes(k(p[0])) || !am.includes(k(p[1])) || !am.includes(k(p[2]))) sempre = false; if (pega(reg, 0, s).some(x => [0, 1, 2].some(i => k(p[i]) === x))) hoje = true; }
  ok('a que errou volta no dia seguinte, e as certas também, na primeira vez', sempre); ok('no mesmo dia, não repete o que já perguntou', !hoje);
  const reg2 = reg.concat([{ t: em(1), id: 'palavras', r: [[p[1][0], p[1][1], 1]] }]); let cedo = 0; for (let s = 0; s < 60; s++) if (pega(reg2, 2, s).includes(k(p[1]))) cedo++; ok('certa em dois dias: só volta depois de três', cedo === 0 && [...Array(20).keys()].every(s => pega(reg2, 4, s).includes(k(p[1]))), cedo);
  const x = T.palavras(reg2, em(4)); ok('certas, total e o que daria por sorte (metade)', x.certos === 3 && x.total === 4 && x.sorte === 2 && x.n === 2, x);
  const tudo = [{ t: em(0), id: 'palavras', r: p.map(y => [y[0], y[1], 1]) }]; ok('quem já respondeu todas hoje ainda recebe seis', T.perguntas(tudo, [], em(0), sorte(1)).length === 6);
});

bloco('o que o app sugere', () => {
  const s = (reg, duv, t) => T.proxima(reg, duv || [], t), a = M[0].id, b = M[1].id;
  let x = s([], [], em(0)); ok('no começo, o primeiro da lista', x.id === a && x.por === 'comeco', x);
  x = s([roda(a, em(0))], [], em(0, 1)); ok('feito um hoje, basta: diz qual é a próxima volta', x.id === null && x.por === 'feito' && x.volta === diaN(H0) + 1 && x.qual === a, x);
  x = s([roda(a, em(0))], [], em(1)); ok('venceu: é ele', x.id === a && x.por === 'volta', x);
  x = s([roda(a, em(0)), roda(b, em(0), [0, 2, 1])], [], em(1)); ok('o que saiu errado vem antes do que saiu certo', x.id === b && x.por === 'errou', x);
  x = s([roda(a, em(0)), roda(a, em(1))], [], em(2)); ok('nada venceu: um que ainda não foi feito', x.id === b && x.por === 'comeco', x);
  const d = [{ nome: 'Caramelo', com: 'Mel', t: em(1), par: 'OCR 369 × OCR 370' }]; x = s([roda(a, em(0)), roda(a, em(1))], d, em(2)); ok('dúvida de uma prova real vem antes do que é novo', x.por === 'duvida' && T.missao(x.id).itens.some(i => (i.termo || i.nome) === 'Caramelo') && T.missao(x.id).itens.some(i => (i.termo || i.nome) === 'Mel') && x.de.par === 'OCR 369 × OCR 370', x);
  const y = s([roda(x.id, em(2))], d, em(2, 1)); ok('dúvida já treinada depois da prova não insiste', y.id === null && y.por === 'feito', y);
  x = s([], [{ nome: 'Rapadura', com: 'Açúcar mascavo', t: em(-1), par: 'X' }], em(0)); ok('par que nenhum exercício tem vira um só dele', x.por === 'duvida' && x.id === T.idPar('Rapadura', 'Açúcar mascavo') && T.missao(x.id).itens.length === 2, x);
  x = s([], [{ nome: 'Jasmim', t: em(-1), par: 'X' }], em(0)); ok('dúvida sem dizer com o quê: contra o vizinho mais parecido', x.por === 'duvida' && /Jasmim/.test(x.id) && T.missao(x.id).itens.length === 2, x);
  x = s([], [{ nome: 'uma fruta que não sei', t: em(-1), par: 'X' }], em(0)); ok('dúvida fora da biblioteca não vira exercício', x.por === 'comeco', x);
  x = s([{ t: em(0), id: 'par:Caramelo|Mel', quis: ['Caramelo', 'Mel'], era: ['Mel', 'Caramelo'] }], [], em(1)); ok('o par feito uma vez também volta', x.id === 'par:Caramelo|Mel' && x.por === 'errou', x);
});

bloco('as dúvidas vêm das provas de verdade', () => {
  const f = (av, ds, o) => Object.assign({ avaliador: av, alocacao: ['A', 'B'], livre: {}, eixos: { 0: {}, 1: {} }, descritores: ds, esfriar: {}, sinais: { 0: { estado: 'nenhum', itens: [] }, 1: { estado: 'nenhum', itens: [] } }, preferencia: {}, travada: true, travadaEm: em(0), criadaEm: em(0) }, o || {});
  const s = (id, fs, o) => Object.assign(C.newSession({ A: id + 'a', B: id + 'b', avaliadores: ['P'], modo: 'revezamento', n: 6 }), { id, status: 'revelada', criadaEm: em(0), desc: { fichas: fs, reveladaEm: em(0) } }, o || {});
  const du = (t, o) => Object.assign({ pos: 0, familia: 'Doce e caramelo', termo: t, certeza: 'dúvida' }, o || {}), en = { pos: 0, familia: 'Doce e caramelo', termo: 'entre Caramelo e Mel', entre: ['Caramelo', 'Mel'] };
  const l = AN.duvidas([s('um', [f('P', [du('Rapadura'), en, du('Baunilha', { certeza: 'certa' })])]), s('dois', [f('P', [du('Jasmim')])], { criadaEm: em(3) })]);
  ok('o que ficou em dúvida e o que ficou entre duas, da mais nova à mais antiga', l.length === 3 && l[0].nome === 'Jasmim' && l.some(x => x.nome === 'Caramelo' && x.com === 'Mel') && l.some(x => x.nome === 'Rapadura' && !x.com) && !l.some(x => x.nome === 'Baunilha'), l);
  ok('diz de que prova veio', l[0].par === 'doisa × doisb', l[0]);
  const fora = AN.duvidas([s('demo', [f('P', [en])], { demo: true }), s('aberta', [f('P', [en])], { status: 'descritiva' }), s('solta', [f('P', [en], { travada: false })]), s('pend', [f('P', [en], { ladoPendente: true })])]);
  ok('demonstração, sessão não revelada e ficha aberta ficam fora', fora.length === 0, fora);
});

bloco('as famílias que já apareceram', () => {
  const f = ds => ({ avaliador: 'P', alocacao: ['A', 'B'], descritores: ds, travada: true, criadaEm: em(0) }), s = (id, fs, o) => Object.assign(C.newSession({ A: id, B: 'b', avaliadores: ['P'], modo: 'revezamento', n: 6 }), { id, status: 'revelada', desc: { fichas: fs } }, o || {}), d = (t, o) => ({ pos: 0, termo: t, familia: 'Frutado', origem: o });
  const l = AN.repertorio([s('1', [f([d('Mel', 'livre'), d('Caramelo', 'guia'), d('Limão', 'lista')])]), s('2', [f([d('Mel', 'guia'), d('Laranja')])]), s('3', [f([d('Mel', 'livre')])], { demo: true })]), x = k => l.find(y => y.familia === k);
  ok('conta provas, e não notas', x('Doce e caramelo').n === 2 && x('Frutado').n === 2, l.filter(y => y.n)); ok('com as próprias palavras, separado do que veio com ajuda; sessão antiga, sem o campo, é da pessoa', x('Doce e caramelo').suas === 1 && x('Frutado').suas === 1); ok('todas as famílias, também as que nunca apareceram', l.length === LX.FAMILIAS.length && x('Tostado').n === 0);
});

bloco('o que entra pelo backup', () => {
  const id = M[0].id, bom = [roda(id, em(0)), { t: em(1), id: 'palavras', r: [['Mel', 'Caramelo', 1]] }];
  ok('o que é bom passa inteiro', JSON.stringify(T.limpa(bom)) === JSON.stringify(bom), T.limpa(bom));
  const q = M[0].itens.map(i => i.nome), ruins = [null, 3, 'x', [], {}, { t: 'ontem', id, quis: q, era: q }, { t: em(0), id, quis: q, era: q.slice(0, 2) }, { t: em(0), id, quis: q, era: [q[0], q[0], q[1]] }, { t: em(0), id, quis: q, era: [q[0], q[1], '<img src=x>'] }, { t: em(0), id: 7, quis: q, era: q }, { t: em(0), id: 'palavras', r: 'x' }, { t: em(0), id: 'palavras', r: [['Mel', 'Caramelo', 'sim']] }, { t: em(0), id: 'palavras', r: [] }, { t: em(0), id: 'palavras', r: [['Mel']] }, { t: -5, id, quis: q, era: q }, { t: 1e16, id, quis: q, era: q }, { t: String(em(0)), id, quis: q, era: q }, { t: em(0), id, quis: [q[0], q[0], q[1]], era: [q[0], q[1], q[0]] }, { t: em(0), id: 'x'.repeat(200), quis: q, era: q }];
  ok('o malformado sai, um a um', ruins.every(x => T.limpa([x]).length === 0), ruins.map(x => T.limpa([x]).length)); ok('o que não é lista vira lista vazia', [null, undefined, {}, 'x', 5].every(x => Array.isArray(T.limpa(x)) && !T.limpa(x).length));
  const meia = { t: em(1), id: 'palavras', r: [['Mel', 'Caramelo', 1]] }, cheia = { t: em(1), id: 'palavras', r: [['Mel', 'Caramelo', 1], ['Jasmim', 'Rosa', 0]] }; ok('da mesma rodada, fica a que tem mais respostas', [[meia, cheia], [cheia, meia]].every(([a, b]) => T.junta([a], [b]).length === 1 && T.junta([a], [b])[0].r.length === 2));
  const j = T.junta([bom[0]], [bom[0], bom[1]]); ok('juntar não repete nem perde', j.length === 2 && j[0].t < j[1].t, j); ok('juntar não mexe no que recebeu', bom.length === 2);
});

bloco('nada do treino decide a prova', () => { const src = ['decide', 'confianca', 'gravarConclusao', 'descricao'].map(k => String(AN[k])).join(''); ok('decisão, confiança e descrição não leem o treino', !/treino/i.test(src)); });

falhas.forEach(f => console.log('FALHA   ' + f)); console.log((n - falhas.length) + ' de ' + n + ' ok'); process.exit(falhas.length ? 1 : 0);

/* node testes/guiada.js index.html
   A prova guiada pelo relógio (desde a v2.37): em que etapa se está a cada minuto, quando a primeira prova abre, o que muda sem imersão, e os textos da prova, do pó ao frio, na ficha.
   Tudo sai da hora em que a água começou a cair. A tela (testes/guiada.py) só mostra o que estas contas dizem. */
const fs = require('fs'), { carrega } = require('./app.js'), arq = process.argv[2] || 'index.html', app = carrega(arq), C = app.OCR, AN = app.OCRAN;
let ruins = 0; const ok = (nome, cond, extra) => { if (!cond) ruins++; console.log((cond ? 'ok     ' : 'FALHA  ') + nome + (cond ? '' : ' · ' + JSON.stringify(extra === undefined ? '' : extra).slice(0, 500))); };
if (!C.etapaDe) { ok('o núcleo sabe em que etapa da prova se está (C.etapaDe)', false, 'função ausente: ' + arq); process.exit(1); }
const T0 = Date.UTC(2026, 11, 27, 13), ms = (m, s, k) => T0 + (m * 60 + s) * 1000 + (k || 0), em = (m, s, k, x) => C.etapaDe(Object.assign({ aguaEm: T0, inf: 4, imersao: true }, x), ms(m, s, k));

/* ---------- os minutos pedidos ---------- */
const quer = [[0, 0, 0, 'infusao'], [3, 59, 0, 'infusao'], [3, 59, 999, 'infusao'], [4, 0, 0, 'quebra'], [4, 59, 999, 'quebra'], [5, 0, 0, 'aroma'], [5, 30, 0, 'aroma'], [7, 59, 0, 'aroma'], [7, 59, 999, 'aroma'], [8, 0, 0, 'prova'], [8, 1, 0, 'prova'], [12, 0, 0, 'prova'], [45, 0, 0, 'prova']];
ok('cada minuto na etapa certa', quer.every(([m, s, k, e]) => em(m, s, k).k === e), quer.map(([m, s, k, e]) => [m + ':' + s + '.' + k, em(m, s, k).k, e]).filter(x => x[1] !== x[2]));
ok('a primeira prova só abre aos 8:00, nunca antes', Array.from({ length: 480 }, (_, s) => em(0, s, 999)).every(e => e.k !== 'prova') && em(8, 0).k === 'prova');
ok('sem água, a etapa é o pó, e não há contagem', (e => e.k === 'po' && e.falta == null && e.paraProvar == null)(C.etapaDe({ aguaEm: null, inf: 4, imersao: true }, T0)));
/* ---------- contagem ---------- */
ok('quanto falta para a crosta e para provar', em(0, 48).falta === 192 && em(0, 48).paraProvar === 432 && em(5, 32).falta === 148 && em(5, 32).paraProvar === 148, [em(0, 48), em(5, 32)]);
ok('enquanto está fechada, a contagem nunca mostra zero', Array.from({ length: 4800 }, (_, i) => C.etapaDe({ aguaEm: T0, inf: 4, imersao: true }, T0 + i * 100)).every(e => e.paraProvar >= 1 && e.falta >= 1) && em(8, 0).paraProvar == null);
ok('relógio do aparelho adiantado e corrigido: não abre a prova nem conta mais do que a espera', (e => e.k === 'infusao' && e.falta === 240 && e.paraProvar === 480)(C.etapaDe({ aguaEm: T0 + 6e5, inf: 4, imersao: true }, T0)));
/* ---------- só a hora guardada conta ---------- */
{ const um = JSON.stringify(em(6, 10)); for (let i = 0; i < 50; i++) em(i % 12, i); ok('a etapa não depende do que a tela mostrou antes: tela apagada ou app fechado não a atrasam', JSON.stringify(em(6, 10)) === um); }
ok('quem já provou, liberou a prova ou segue sem relógio está na primeira prova', em(2, 0, 0, { provou: true }).k === 'prova' && C.etapaDe({ aguaEm: null, inf: 4, imersao: true, provou: true }, T0).k === 'prova');
/* ---------- outra infusão ---------- */
const inf = i => [i * 60 - 1, i * 60, i * 60 + 59, i * 60 + 60].map(s => em(0, s, 0, { inf: i }).k).join(' ');
ok('infusão de 3 e de 5 min: a crosta muda de hora, a prova não', inf(3) === 'infusao quebra quebra aroma' && inf(5) === 'infusao quebra quebra aroma' && em(7, 59, 0, { inf: 5 }).k === 'aroma' && em(8, 0, 0, { inf: 3 }).k === 'prova', [inf(3), inf(5)]);
/* ---------- método ---------- */
const sim = ['', null, 'Cupping SCA (imersão)', 'cupping', 'Imersão', 'xícara de prova', 'Xicara', 'Prova brasileira', 'colher'], nao = ['V60', 'Hario V60 02', 'Kalita', 'Espresso', 'Coado no filtro', 'Prensa francesa', 'Aeropress', 'Batch brew'];
ok('cupping por imersão tem crosta e espera; coado, espresso e prensa, não', sim.every(m => C.imersao(m)) && nao.every(m => !C.imersao(m)), [sim.filter(m => !C.imersao(m)), nao.filter(m => C.imersao(m))]);
ok('sem imersão não há pó, crosta nem hora marcada: cheirar e provar quando der', [null, T0].every(a => { const e = C.etapaDe({ aguaEm: a, inf: 4, imersao: false }, ms(2, 0)); return e.k === 'aroma' && e.falta == null && e.paraProvar == null; }));
/* ---------- a linha de etapas ---------- */
const nomes = C.ETAPAS.map(e => e[1]); ok('as etapas, na ordem pedida', nomes.join(' > ') === 'Fragrância > Infusão > Quebra > Aroma > Primeira prova > Reavaliação > Conclusão', nomes);
ok('toda etapa que a conta devolve está na linha', quer.concat([[0, 0, 0, 'po']]).every(q => C.ETAPAS.some(e => e[0] === q[3])));

/* ---------- os textos da ficha, do pó ao frio ---------- */
const f0 = () => ({ avaliador: 'X', livre: { 0: 'mel', 1: 'limão' }, esfriar: { 0: 'mais doce', 1: '' }, aromas: { 0: { seco: 'nozes', crosta: 'cacau', quebra: 'flor', nariz: 'baunilha' }, 1: { seco: 'grama' } }, fria: { 0: 'igual', 1: 'azeda' } });
const ks = (AN.TEXTOS || []).map(t => t[0]).join(' '); ok('um lugar só diz quais são os textos da prova, e em que ordem', ks === 'seco crosta quebra cafe livre nariz esfriar fria', ks);
ok('cada texto sai do lugar dele, e o que não existe sai vazio', AN.TEXTOS && AN.TEXTOS.map(t => AN.textoDe(f0(), 0, t[0])).join('|') === 'nozes|cacau|flor||mel|baunilha|mais doce|igual' && AN.TEXTOS.map(t => AN.textoDe(f0(), 1, t[0])).join('|') === 'grama||||limão|||azeda');
ok('sessão antiga, sem os campos novos, é lida igual', AN.TEXTOS && AN.TEXTOS.map(t => AN.textoDe({ livre: { 0: 'mel', 1: '' }, esfriar: { 0: '', 1: 'b' } }, 0, t[0])).join('|') === '||||mel|||');
/* ---------- arquivo restaurado ---------- */
{ const f = f0(); ok('ficha boa volta igual', AN.limpaFicha(f) === false && JSON.stringify(f) === JSON.stringify(f0()), f); }
const estraga = [['aromas', 'texto', undefined], ['aromas', { 0: { seco: 5, outro: 'x', crosta: 'ok' }, 1: null }, { 0: { crosta: 'ok' } }], ['aromas', [1, 2], undefined], ['fria', 'x', undefined], ['fria', { 0: 7, 1: 'azeda' }, { 0: '', 1: 'azeda' }], ['provaEm', 'ontem', undefined], ['liberada', -3, undefined], ['liberada', 5.2, 5.2], ['minMorna', 'x', undefined], ['minFria', 24.5, 24.5], ['semImpressao', [0, 7, 'a', 1, 1], [0, 1]], ['semImpressao', 'x', undefined]];
estraga.forEach(([k, v, fica]) => { const f = f0(); f[k] = JSON.parse(JSON.stringify(v)); const mudou = AN.limpaFicha(f), igual = JSON.stringify(f[k]) === JSON.stringify(fica); ok('restaurar ' + k + ' = ' + JSON.stringify(v) + ' fica ' + JSON.stringify(fica), igual && mudou === (JSON.stringify(v) !== JSON.stringify(fica)), [f[k], mudou]); });
{ const f = Object.assign(f0(), { aromas: { 0: { seco: 'x'.repeat(5000) } } }); AN.limpaFicha(f); ok('texto comprido não se corta', f.aromas[0].seco.length === 5000); }
/* ---------- o que o relatório e as exportações leem ---------- */
if (!AN.momentos || !AN.tempos || !AN.dizTempos) ok('a análise lê os momentos e os minutos da prova (AN.momentos, AN.tempos, AN.dizTempos)', false, [!!AN.momentos, !!AN.tempos, !!AN.dizTempos]);
else {
  const g = (al, x) => Object.assign(f0(), { alocacao: al, criadaEm: 5, travada: true }, x), rs = f => AN.momentos(f).map(m => [m.k, m.A, m.B].join(':')).join(' | '), sem = { livre: { 0: '', 1: '' }, esfriar: { 0: '', 1: '' }, aromas: undefined, fria: undefined };
  ok('cada momento vai para a torra que estava naquele lado', rs(g(['A', 'B'])) === 'seco:nozes:grama | crosta:cacau: | quebra:flor: | livre:mel:limão | nariz:baunilha: | esfriar:mais doce: | fria:igual:azeda', rs(g(['A', 'B'])));
  ok('com os lados trocados, tudo troca junto', AN.momentos(g(['B', 'A'])).every((m, i) => { const o = AN.momentos(g(['A', 'B']))[i]; return m.k === o.k && m.A === o.B && m.B === o.A; }));
  ok('momento em que ninguém escreveu não aparece', AN.momentos(g(['A', 'B'], sem)).length === 0 && AN.momentos(g(['A', 'B'], { aromas: undefined, fria: undefined })).map(m => m.k).join() === 'livre,esfriar');
  ok('"nada me veio" é resposta, e fica do lado certo', (m => m.length === 1 && m[0].k === 'livre' && m[0].nada.join() === 'A')(AN.momentos(g(['B', 'A'], Object.assign({}, sem, { semImpressao: [1] })))) && !AN.momentos(g(['A', 'B'])).some(m => m.nada));
  ok('sem saber que torra estava em cada xícara, só a posição: nenhuma letra', AN.momentos(g(null)).every(m => !('A' in m) && !('B' in m) && m.pos.length === 2) && AN.momentos(g(null))[0].pos.join() === 'nozes,grama');
  const S = (f, x) => Object.assign({ desc: { sorteios: [{ t: 1, acerto: 90 }, { t: 9 }], fichas: [f] } }, x), dz = (f, x) => AN.dizTempos(AN.tempos(S(f, x), f)), hora = Object.assign({ provaEm: 9, minInicio: 8.4, minFim: 21.5 });
  ok('primeiro gole, morna, quase fria e fim, em minutos da água', dz(g(['A', 'B'], Object.assign({}, hora, { minMorna: 15, minFria: 33.2, criadaEm: 10 }))) === 'primeira prova aos 8,4 min, morna aos 15, quase fria aos 33,2 e ficha travada aos 21,5', dz(g(['A', 'B'], Object.assign({}, hora, { minMorna: 15, minFria: 33.2, criadaEm: 10 }))));
  ok('relógio acertado à mão aparece, com quanto', /relógio acertado à mão em \+1:30/.test(dz(g(['A', 'B'], hora))), dz(g(['A', 'B'], hora)));
  ok('prova aberta antes da hora fica registrada', (t => /primeira prova aos 5,6 min \(antes dos 8\)/.test(t) && /aberta à mão aos 5,5/.test(t))(dz(g(['A', 'B'], { provaEm: 9, minInicio: 5.6, liberada: 5.5, minFim: 20, criadaEm: 10 }))), dz(g(['A', 'B'], { provaEm: 9, minInicio: 5.6, liberada: 5.5, minFim: 20, criadaEm: 10 })));
  ok('até a v2.36 só se sabia quando a tela abriu: não se diz que alguém provou naquela hora', (t => /tela aberta aos 5,1/.test(t) && !/prova aos/.test(t))(dz(g(['A', 'B'], { minInicio: 5.1, minFim: 15, criadaEm: 10 }))), dz(g(['A', 'B'], { minInicio: 5.1, minFim: 15, criadaEm: 10 })));
  ok('sem relógio, diz isso', dz(g(['A', 'B'], { provaEm: 9, minInicio: null, minFim: null, criadaEm: 10 }), { semRelogio: true }) === 'sem relógio' && dz(g(['A', 'B'], { minInicio: null, minFim: null, criadaEm: 10 })) === '');
  /* a outra explicação "preparo": só o gole antes da hora pede atenção; a tela que abriu cedo, não */
  const base = { modulos: { tri: false, desc: true }, par: { A: { ocr: '1' }, B: { ocr: '2' } }, preparo: {}, torra: { A: {}, B: {} }, tri: { rodadas: [] } }, prep = fs => AN.alternativas(Object.assign({}, base, { desc: { revelada: true, fichas: fs, sorteios: [] } })).find(x => x.k === 'preparo');
  const eixos = { 0: {}, 1: {} }; C.AXES.forEach(a => { eixos[0][a.k] = { estado: 'nao_avaliado' }; eixos[1][a.k] = { estado: 'nao_avaliado' }; }); const fx = x => Object.assign(g(['A', 'B'], { eixos, descritores: [], sinais: { 0: { estado: 'nenhum', itens: [] }, 1: { estado: 'nenhum', itens: [] } }, preferencia: { escolha: null } }), x);
  const cedo = prep([fx({ provaEm: 9, minInicio: 5.6 })]), velha = prep([fx({ minInicio: 5.1 })]), certa = prep([fx({ provaEm: 9, minInicio: 8.4 })]);
  ok('provar antes dos 8 min pede atenção', cedo.atencao && /primeira prova aos 5,6 min/.test(cedo.estado), cedo); ok('sessão antiga: tela aberta cedo não vira desvio', !velha.atencao && /tela/.test(velha.estado) && !/começ/.test(velha.estado), velha); ok('na hora certa, nada a dizer', !certa.atencao && /primeira prova aos 8,4 min/.test(certa.estado), certa);
}
/* ---------- nada disso decide ---------- */
{ const src = fs.readFileSync(arq, 'utf8'), corpo = n => { const i = src.indexOf('  function ' + n + '('); return i < 0 ? '' : src.slice(i, src.indexOf('\n  }', i)); }, alvo = ['decide', 'confianca', 'entradasConclusao'].map(n => [n, corpo(n)]);
  ok('decide, confianca e a impressão da conclusão não leem aroma, minuto nem etapa', alvo.every(([, t]) => t.length > 200 && !/aromas|\.fria|provaEm|liberada|semRelogio|semImpressao|minMorna|minFria|etapaDe|momentos|tempos\(|textoDe\(|TEXTOS/.test(t)), alvo.map(([n, t]) => [n, t.length])); }
console.log(ruins ? ruins + ' FALHA(S)' : 'TUDO OK'); process.exit(ruins ? 1 : 0);

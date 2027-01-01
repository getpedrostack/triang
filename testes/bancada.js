/* node testes/bancada.js index.html LOGS
   Onde foi o tempo da bancada (desde a v2.38): do plano travado à revelação, etapa por etapa, com as horas que a sessão guarda. A soma das etapas é sempre o total; a hora que falta junta duas etapas,
   e nunca vira um palpite; a pausa que a pessoa registra sai da etapa dela; e nada disso muda a decisão. A tela e as exportações, testes/bancada.py confere. */
const { carrega, gerador } = require('./app.js'), arq = process.argv[2] || 'index.html', logs = process.argv[3], app = carrega(arq), C = app.OCR, AN = app.OCRAN;
let ruins = 0; const ok = (nome, cond, extra) => { if (!cond) ruins++; console.log((cond ? 'ok     ' : 'FALHA  ') + nome + (cond ? '' : ' · ' + JSON.stringify(extra === undefined ? '' : extra).slice(0, 700))); };
const falta = ['bancada', 'inteiros', 'partes', 'ganho', 'tipica', 'limpaPausa'].filter(k => typeof AN[k] !== 'function');
if (falta.length) { ok('a análise sabe onde foi o tempo da bancada', false, 'funções ausentes em ' + arq + ': ' + falta.join(', ')); process.exit(1); }

const T0 = Date.UTC(2026, 11, 31, 13), H = m => m == null ? undefined : T0 + Math.round(m * 6e4), r2 = v => Math.round(v * 100) / 100;
/* ficha: [criada, gole, travada]; par: [sorteio, água]. Tudo em minutos do plano travado */
const fic = ([c, g, t], x) => Object.assign({ avaliador: 'X', criadaEm: H(c), travada: t != null, alocacao: ['A', 'B'] }, g == null ? {} : { provaEm: H(g) }, t == null ? {} : { travadaEm: H(t) }, x);
const ses = (pares, fichas, fim, x) => Object.assign({ id: 's', origem: 'v3', criadaEm: T0, status: 'revelada', modulos: { tri: false, desc: true }, tri: { rodadas: [] }, preparo: {},
  desc: { sorteios: pares.map(([t, a]) => Object.assign({ t: H(t), alocacao: ['A', 'B'] }, a == null ? {} : { aguaEm: H(a) })), aguaEm: pares.length ? H(pares[pares.length - 1][1]) || null : null, fichas: fichas.map(f => Array.isArray(f) ? fic(f) : f), revelada: true, reveladaEm: H(fim) } }, x);
const diz = b => b && b.etapas && b.etapas.map(e => e.k + ' ' + r2(e.min)).join(' | '), fx = b => b && b.etapas && b.etapas.map(e => e.faixas.map(([a, z]) => r2(a) + '-' + r2(z)).join(',')).join(' | '), soma = b => b.etapas.reduce((t, e) => t + e.min, 0);

/* ---------- a prova do dia a dia ---------- */
const um = ses([[.5, 7]], [[.6, 15.5, 25]], 26), b1 = AN.bancada(um);
ok('uma ficha com relógio: montagem, espera, prova e revelação, cada uma no seu lugar', diz(b1) === 'montar 7 | esperar 8.5 | provar 9.5 | revelar 1' && fx(b1) === '0-7 | 7-15.5 | 15.5-25 | 25-26', [diz(b1), fx(b1)]);
ok('o total é o tempo do plano travado à revelação, e as etapas somam o total', r2(b1.total) === 26 && r2(soma(b1)) === 26 && b1.decorrido === b1.total && !b1.pausa && b1.valida === true, b1);
ok('cada etapa tem o nome de bancada', b1.etapas.map(e => e.nome).join() === 'montagem,espera,prova e notas,revelação', b1.etapas.map(e => e.nome));
/* ---------- a hora que falta não se inventa ---------- */
const j = (p, f, fim, x) => diz(AN.bancada(ses(p, f, fim, x)));
ok('até a v2.36 não se guardava o primeiro gole: espera e prova ficam juntas', j([[.5, 7]], [[.6, null, 25]], 26) === 'montar 7 | esperar+provar 18 | revelar 1', j([[.5, 7]], [[.6, null, 25]], 26));
ok('sem relógio: até a primeira prova é uma etapa só', j([[.5, null]], [[.6, 15.5, 25]], 26, { semRelogio: true }) === 'montar+esperar 15.5 | provar 9.5 | revelar 1', j([[.5, null]], [[.6, 15.5, 25]], 26));
ok('sem relógio e sem o gole: só o que se sabe', j([[.5, null]], [[.6, null, 25]], 26) === 'montar+esperar+provar 25 | revelar 1', j([[.5, null]], [[.6, null, 25]], 26));
ok('água com hora anterior ao plano não vira tempo negativo', j([[.5, -3]], [[.6, 15.5, 25]], 26) === 'montar+esperar 15.5 | provar 9.5 | revelar 1', j([[.5, -3]], [[.6, 15.5, 25]], 26));
ok('gole com hora anterior à água também não', j([[.5, 7]], [[.6, 6, 25]], 26) === 'montar 7 | esperar+provar 18 | revelar 1', j([[.5, 7]], [[.6, 6, 25]], 26));
ok('sessão sem sorteio guardado (as primeiras da v2): vale a hora do par', (s => { s.desc.aguaEm = H(7); return diz(AN.bancada(s)) === 'montar 7 | esperar+provar 18 | revelar 1'; })(ses([], [[.6, null, 25]], 26)));
/* ---------- mais de uma ficha ---------- */
const dupla = AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25], [25.5, 27, 35]], 37));
ok('duas fichas no mesmo par: a segunda não monta de novo, e a passagem é espera', diz(dupla) === 'montar 7 | esperar 10.5 | provar 17.5 | revelar 2' && fx(dupla) === '0-7 | 7-15.5,25-27 | 15.5-25,27-35 | 35-37' && dupla.pares === 1 && dupla.fichas === 2, [diz(dupla), fx(dupla), dupla.pares, dupla.fichas]);
const rev = AN.bancada(ses([[.5, 7], [25.5, 30]], [[.6, 15.5, 25], [25.6, 39, 48]], 49));
ok('par novo para a segunda pessoa: outra montagem e outra espera', diz(rev) === 'montar 12 | esperar 17.5 | provar 18.5 | revelar 1' && fx(rev) === '0-7,25-30 | 7-15.5,30-39 | 15.5-25,39-48 | 48-49' && rev.pares === 2, [diz(rev), fx(rev)]);
ok('segunda ficha antiga no mesmo par: da trava da primeira à dela é prova', j([[.5, 7]], [[.6, null, 25], [25.5, null, 35]], 37) === 'montar 7 | esperar+provar 18 | provar 10 | revelar 2', j([[.5, 7]], [[.6, null, 25], [25.5, null, 35]], 37));
ok('ficha não travada e ficha acrescentada depois de revelar não contam', j([[.5, 7]], [[.6, 15.5, 25], [25.5, 26, null], [30, 31, 40]], 28) === 'montar 7 | esperar 8.5 | provar 9.5 | revelar 3', j([[.5, 7]], [[.6, 15.5, 25], [25.5, 26, null], [30, 31, 40]], 28));
ok('a ficha que ninguém soube identificar também levou tempo', (s => { Object.assign(s.desc.fichas[0], { alocacao: null, ladoPendente: true, semLado: true }); const b = AN.bancada(s); return diz(b) === diz(b1) && b.fichas === 0; })(ses([[.5, 7]], [[.6, 15.5, 25]], 26)));

/* ---------- milhares de mesas ao acaso, contra outra conta: em que etapa se estava num instante qualquer ---------- */
let sem = 38; const r = () => (sem = (sem * 1103515245 + 12345) % 2147483648) / 2147483648;
function mesa() {
  const pares = [], fichas = []; let t = r() * 2; const n = 1 + Math.floor(r() * 3);
  for (let i = 0; i < n; i++) {
    if (!i || r() < .4) { t += .1 + r() * 3; const so = t; t += r() * 9; pares.push([so, r() < .85 ? t : null]); }
    const c = t; t += r() < .8 ? 7.9 + r() * 4 : r() * 2; const g = r() < .7 ? t : null; t += 1 + r() * 14; fichas.push([Math.max(c - .05, pares[pares.length - 1][0]), g, t]);
  }
  return { pares, fichas, fim: t + r() * 4 };
}
/* a mesma regra dita de outro jeito: para um instante, a ficha que ainda ia ser travada, e o que dela já tinha acontecido */
function etapaEm(M, x) {
  const i = M.fichas.findIndex(f => f[2] >= x); if (i < 0) return 'revelar';
  const par = f => M.pares.filter(p => p[0] <= f[0]).length, f = M.fichas[i], novo = !i || par(M.fichas[i - 1]) !== par(f), agua = novo ? M.pares[par(f) - 1][1] : null, g = f[1];
  if (novo && agua != null) return x <= agua ? 'montar' : g == null ? 'esperar+provar' : x <= g ? 'esperar' : 'provar';
  if (g != null) return x <= g ? (novo ? 'montar+esperar' : 'esperar') : 'provar'; return novo ? 'montar+esperar+provar' : 'provar';
}
{ const ruim = []; let pontos = 0;
  for (let i = 0; i < 4000; i++) { const M = mesa(), b = AN.bancada(ses(M.pares, M.fichas, M.fim)); if (!b || !b.etapas) { ruim.push(M); continue; }
    if (Math.abs(soma(b) - b.total) > 1e-6 || Math.abs(b.total - Math.round(M.fim * 6e4) / 6e4) > 1e-6 || b.etapas.some(e => !(e.min > 0) || Math.abs(e.faixas.reduce((t, [a, z]) => t + z - a, 0) - e.min) > 1e-6)) ruim.push(['soma', M, diz(b)]);
    for (let q = 0; q < 12; q++) { const x = r() * M.fim, quer = etapaEm(M, x), eh = b.etapas.filter(e => e.faixas.some(([a, z]) => x > a + 1e-4 && x < z - 1e-4)).map(e => e.k), beira = b.etapas.some(e => e.faixas.some(([a, z]) => Math.abs(x - a) < 2e-4 || Math.abs(x - z) < 2e-4)); pontos++; if (!beira && eh.join() !== quer) ruim.push([x, quer, eh, M]); } }
  ok('4.000 mesas ao acaso: cada instante está na etapa certa, em uma só, e as etapas somam o total', !ruim.length && pontos === 48000, [ruim.length, ruim[0]]); }

/* ---------- a pausa que a pessoa registra ---------- */
const com = (min, onde, x) => AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25]], 26, Object.assign({ pausa: { min, onde } }, x)));
{ const p = com(3, 'montar'); ok('a pausa sai da etapa dela e do total; o decorrido continua guardado', diz(p) === 'montar 4 | esperar 8.5 | provar 9.5 | revelar 1' && fx(p) === '0-4 | 4-12.5 | 12.5-22 | 22-23' && r2(p.total) === 23 && r2(p.decorrido) === 26 && p.pausa === 3 && p.pausaEm === 'montar', [diz(p), fx(p), p]); }
ok('pausa na prova: só ela encolhe', diz(com(5, 'provar')) === 'montar 7 | esperar 8.5 | provar 4.5 | revelar 1', diz(com(5, 'provar')));
{ const p = com(50, 'montar'); ok('pausa maior que a etapa desconta só o que a etapa durou', diz(p) === 'esperar 8.5 | provar 9.5 | revelar 1' && r2(p.pausa) === 7 && r2(p.total) === 19, [diz(p), p]); }
{ const p = AN.bancada(ses([[.5, 7]], [[.6, null, 25]], 26, { pausa: { min: 4, onde: 'provar' } })); ok('sem a hora do gole, a pausa sai da etapa que junta as duas', diz(p) === 'montar 7 | esperar+provar 14 | revelar 1' && p.pausa === 4, [diz(p), p]); }
{ const p = AN.bancada(ses([[.5, 7], [25.5, 30]], [[.6, 15.5, 25], [25.6, 39, 48]], 49, { pausa: { min: 6, onde: 'montar' } })); ok('com duas montagens, a pausa sai da mais demorada', fx(p) === '0-1,19-24 | 1-9.5,24-33 | 9.5-19,33-42 | 42-43', fx(p));
  const q = AN.bancada(ses([[.5, 7], [25.5, 37]], [[.6, 15.5, 25], [25.6, 46, 55]], 56, { pausa: { min: 6, onde: 'montar' } })); ok('também quando é a segunda, e o que veio antes dela fica onde estava', fx(q) === '0-7,25-31 | 7-15.5,31-40 | 15.5-25,40-49 | 49-50', fx(q)); }
ok('a sessão revelada horas depois volta a valer quando se diz que houve pausa', (() => { const s = x => ses([[.5, 7]], [[.6, 15.5, 25]], 205, x), a = AN.bancada(s()), b = AN.bancada(s({ pausa: { min: 178, onde: 'revelar' } })); return a.valida === false && b.valida === true && r2(b.total) === 27 && r2(b.decorrido) === 205; })());
ok('pausa ilegível não desconta nada', [null, 5, [], {}, { min: 5 }, { min: 'x', onde: 'montar' }, { min: -2, onde: 'montar' }, { min: 0, onde: 'montar' }, { min: 5, onde: 'almoco' }, { min: NaN, onde: 'montar' }, { min: 1e9, onde: 'montar' }].every(p => AN.limpaPausa(p) === null && diz(AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25]], 26, { pausa: p }))) === diz(b1)));
ok('pausa boa volta igual, só com o que é dela', JSON.stringify(AN.limpaPausa({ min: 12, onde: 'esperar', outro: 1 })) === '{"min":12,"onde":"esperar"}');

/* ---------- o que não é uma comparação A/B terminada ---------- */
ok('demonstração, sessão da v1 e sessão não revelada não têm tempo de bancada', AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25]], 26, { demo: true })) === null && AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25]], 26, { origem: 'v1' })) === null && AN.bancada(ses([[.5, 7]], [[.6, 15.5, 25]], null)) === null && AN.bancada(null) === null);
/* o triângulo e os pares: o total de antes, pela conta de antes, refeita aqui */
function antiga(s) {
  if (!s || s.origem !== 'v3' || s.demo) return null; const vale = m => m.ini && m.fim > m.ini && m.fim - m.ini <= 72e5;
  if (s.dir) { const M = s.dir.revelado || s.status === 'interrompida' ? s.dir.mesas.filter(vale) : [], G = M.filter(m => m.aguaEm), med = (l, f) => l.reduce((t, m) => t + f(m), 0) / l.length / 60000;
    return M.length ? { total: med(M, m => m.fim - m.ini), preparo: G.length ? med(G, m => m.aguaEm - m.ini) : null, prova: G.length ? med(G, m => m.fim - m.aguaEm) : null, mesas: M.length, pares: 0, fichas: 0, triades: 0, valida: true } : null; }
  const ini = s.criadaEm, fim = s.desc.reveladaEm || (s.modulos.tri ? s.tri.reveladoEm : null); if (!ini || !fim || fim <= ini) return null;
  const aguas = (s.desc.sorteios || []).map(x => x.aguaEm).concat([s.desc.aguaEm]).filter(x => x && x >= ini && x <= fim), agua = aguas.length ? Math.min(...aguas) : null, total = (fim - ini) / 60000;
  return { total, preparo: agua ? (agua - ini) / 60000 : null, prova: agua ? (fim - agua) / 60000 : null, pares: Math.max((s.desc.sorteios || []).length, s.desc.alocacao ? 1 : 0), fichas: s.desc.fichas.filter(C.REGRAS.fichaValida).length, triades: s.modulos.tri ? (s.tri.rodadas || []).length : 0, valida: total <= 120 };
}
if (!logs) console.log('sem a pasta dos .alog: as sessões geradas não foram conferidas');
else {
  const G = gerador(app, logs, 38), nova = () => { const s = G.sessao(); G.guia(s); G.guiada(s); return s; }, t0 = Date.UTC(2026, 10, 1, 12), so = b => b && JSON.stringify(['total', 'preparo', 'prova', 'pares', 'fichas', 'triades', 'mesas', 'valida'].map(k => b[k] == null ? null : typeof b[k] === 'number' ? Math.round(b[k] * 1e6) / 1e6 : b[k])), nao = { total: [], pares: [], tri: [] }; let n = 0, np = 0, nt = 0, nf = 0, nsem = 0;
  for (let i = 0; i < 600; i++) { const s = nova(); s.criadaEm = t0; const fim = t0 + (12 + i * 7 % 160) * 6e4; if (s.modulos.tri) s.tri.reveladoEm = fim; s.desc.reveladaEm = fim; const a = antiga(s), b = AN.bancada(s); n++; if (so(a) !== so(b)) nao.total.push([a, b]); if (s.modulos.tri) { nt++; s.desc.fichas.forEach((f, k) => { f.travada = true; f.criadaEm = t0 + (k + 1) * 6e4; f.travadaEm = f.criadaEm + 6e4; }); const c = AN.bancada(s); if (s.desc.fichas.length) nf++; if (b && b.etapas || c && c.etapas) nao.tri.push(c.etapas); } }
  for (let i = 0; i < 400; i++) { const s = G.pares(), a = antiga(s), b = AN.bancada(s); np++; if (so(a) !== so(b)) nao.total.push([a, b]); if (b && b.etapas && (Math.abs(soma(b) - b.total) > 1e-6 || b.etapas.map(e => e.k).join() !== 'montar,esperar+provar')) nao.pares.push([diz(b), b.total]); if (b && !b.etapas && s.dir.mesas.filter(m => m.fim && m.ini).every(m => m.aguaEm)) nao.pares.push('faltou');
    /* uma mesa sem a hora da água: a média das outras não fala por ela */
    if (b && b.etapas && b.mesas > 1) { const m = s.dir.mesas.find(m => m.ini && m.fim > m.ini && m.fim - m.ini <= 72e5); delete m.aguaEm; const c = AN.bancada(s); nsem++; if (!c || c.etapas !== null || Math.abs(c.total - b.total) > 1e-9) nao.pares.push(['sem água', c && diz(c)]); } }
  ok('sem pausa, o total e o resto são os da versão anterior, em ' + (n + np) + ' sessões geradas', !nao.total.length, [nao.total.length, nao.total[0]]);
  ok('nos pares, por mesa: a montagem e o que vem depois da água, que somam o total; se falta a hora da água numa mesa, só o total (' + nsem + ' séries)', nsem > 50 && !nao.pares.length, [nsem, nao.pares.length, nao.pares[0]]);
  ok('com triângulo não há etapas, nem com as horas da ficha: a série atravessa dias (' + nt + ' sessões, ' + nf + ' com ficha)', nt > 100 && nf > 50 && !nao.tri.length, [nt, nf, nao.tri[0]]);
  /* ---------- nada disso decide ---------- */
  const dif = []; let q = 0;
  for (let i = 0; i < 500; i++) { const s = i % 4 ? nova() : G.pares(), o = JSON.parse(JSON.stringify(s)); o.pausa = { min: 5, onde: 'montar' }; o.desc.fichas.forEach(f => { f.telas = [[0, T0], [2, T0 + 9e4]]; }); const v = x => { const y = JSON.parse(JSON.stringify(x)); AN.gravarConclusao(y, 'vX', 'revelacao'); return JSON.stringify([AN.decide(x), AN.confianca(x), y.conclusao.entradas]); }; q++; if (v(s) !== v(o)) dif.push(i); }
  ok('a pausa e as telas não mudam decisão, confiança nem a conclusão gravada (' + q + ' sessões)', !dif.length, dif.length);
}

/* ---------- minutos inteiros que somam o que se mostra ---------- */
ok('26 min viram 7 + 8 + 10 + 1, e nunca 7 + 9 + 10 + 1', AN.inteiros([7, 8.5, 9.5, 1], 26).reduce((a, b) => a + b, 0) === 26, AN.inteiros([7, 8.5, 9.5, 1], 26));
{ const ruim = []; for (let i = 0; i < 5000; i++) { const l = Array.from({ length: 1 + Math.floor(r() * 5) }, () => r() * 20), t = l.reduce((a, b) => a + b, 0), n = AN.inteiros(l, t); if (n.reduce((a, b) => a + b, 0) !== Math.round(t) || n.some((v, k) => Math.abs(v - l[k]) >= 1 || !Number.isInteger(v))) ruim.push([l, n]); } ok('5.000 listas ao acaso: inteiros, a menos de 1 min do valor, e a soma é a do total arredondado', !ruim.length, ruim[0]); }

/* ---------- dentro da prova: quanto se ficou em cada tela da ficha ---------- */
const P = (telas, x) => AN.partes(fic([.6, 15, 25], Object.assign({ telas: telas.map(([k, m]) => [k, H(m)]) }, x))), dp = l => l && l.map(([n, m]) => n + ' ' + r2(m)).join(' | ');
ok('do primeiro gole à trava, tela por tela', dp(P([[0, 17], [1, 19], [2, 20], [3, 23], [4, 24]])) === 'primeira impressão 2 | notas 3 | descritores 3 | sinais 1 | escolha 1', dp(P([[0, 17], [1, 19], [2, 20], [3, 23], [4, 24]])));
ok('voltar a uma tela soma nela', dp(P([[0, 17], [1, 18], [2, 19], [3, 20], [4, 21], [2, 22], [3, 24], [4, 24.5]])) === 'primeira impressão 2 | notas 2 | descritores 3 | sinais 1.5 | escolha 1.5', dp(P([[0, 17], [1, 18], [2, 19], [3, 20], [4, 21], [2, 22], [3, 24], [4, 24.5]])));
ok('sem o registro das telas desde a primeira, ou com horas fora de ordem, não há partes', [P([]), P([[0, 17], [1, 16]]), P([[0, 14], [1, 19]]), P([[0, 17], [1, 26]]), P([[2, 17], [3, 19]]), AN.partes(fic([.6, 15, 25])), AN.partes(fic([.6, null, 25], { telas: [[0, H(17)]] })), AN.partes(fic([.6, 15, null], { telas: [[0, H(17)]] }))].every(x => x === null));
{ const f = fic([.6, 15, 25], { telas: [[0, H(17)], [1, H(19)]] }), a = JSON.stringify(f); ok('restaurar: telas boas voltam iguais', AN.limpaFicha(f) === false && JSON.stringify(f) === a, f); }
[['x', undefined], [[1, 2], undefined], [[[0, 'x']], undefined], [[[7, 5]], undefined], [[[0, -5]], undefined], [Array.from({ length: 300 }, () => [0, 5]), undefined]].forEach(([v, fica]) => { const f = fic([.6, 15, 25], { telas: v }); ok('restaurar telas = ' + JSON.stringify(v).slice(0, 40) + ' sai', AN.limpaFicha(f) === true && f.telas === fica, f.telas); });

/* ---------- onde ainda dá para ganhar tempo ---------- */
const g = (agua, gole, trava, fim, x) => AN.ganho(AN.bancada(ses([[.5, agua]], [[.6, gole, trava]], fim, x)));
ok('dentro da meta, nada a sugerir', C.REGRAS.META_MIN === 30 && g(7, 15.5, 25, 26) === '' && g(12, 20.2, 29, 30) === '', [g(7, 15.5, 25, 26), g(12, 20.2, 29, 30)]);
ok('passou por causa da montagem: fala dela, com os minutos', /^A montagem levou 16 min\./.test(g(16, 24.2, 34, 35)) && /chaleira/.test(g(16, 24.2, 34, 35)), g(16, 24.2, 34, 35));
ok('passou porque a primeira prova demorou: diz quanto depois da hora', /^A primeira prova veio 7 min depois da hora\./.test(g(6, 21, 31, 32)), g(6, 21, 31, 32));
ok('passou na revelação: diz isso', /^Da ficha travada à revelação passaram 12 min\./.test(g(6, 14.2, 24, 36)), g(6, 14.2, 24, 36));
ok('passou na prova: não manda encurtar, porque é esfriando que o café mostra o resto', (t => /prova/.test(t) && /não/.test(t) && !/chaleira/.test(t))(g(5, 13.2, 38, 39)), g(5, 13.2, 38, 39));
ok('em nenhum caso a sugestão é provar mais rápido', (() => { for (let i = 0; i < 3000; i++) { const a = 2 + r() * 18, b = a + 7.5 + r() * 9, c = b + 3 + r() * 30, t = g(a, b, c, c + r() * 9); if (/r[áa]pid|apress|corr[ae] |menos tempo prov/i.test(t)) return false; } return true; })());
ok('pares e triângulo: sem sugestão', AN.ganho({ total: 50, etapas: null }) === '' && AN.ganho(null) === '');
ok('com a pausa descontada, o que passou da meta pode não ter passado', g(16, 24.2, 34, 35, { pausa: { min: 9, onde: 'montar' } }) === '', g(16, 24.2, 34, 35, { pausa: { min: 9, onde: 'montar' } }));

/* ---------- o costume de quem prova ---------- */
{ const L = [[7, 15.5, 25, 26], [9, 17.5, 30, 31], [12, 21, 30, 32]].map(([a, b, c, d]) => AN.bancada(ses([[.5, a]], [[.6, b, c]], d))), velha = AN.bancada(ses([[.5, 5]], [[.6, null, 20]], 21)), t = AN.tipica(L.concat(velha));
  ok('a mediana de cada etapa, só com as provas que têm as quatro', t && t.n === 3 && diz(t) === 'montar 9 | esperar 8.5 | provar 9.5 | revelar 1', t && [t.n, diz(t)]);
  ok('e cada etapa começa onde a anterior acaba', fx(t) === '0-9 | 9-17.5 | 17.5-27 | 27-28' && r2(t.total) === 28, fx(t));
  ok('sem nenhuma prova com as quatro etapas, não há costume a mostrar', AN.tipica([velha, null]) === null && AN.tipica([]) === null); }

console.log('\n' + (ruins ? ruins + ' falha(s)' : 'tudo certo')); process.exit(ruins ? 1 : 0);

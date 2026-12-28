// O 1º crack na mesma régua, o registro do painel de torra e o RoR em volta do 1º crack (v2.34). O Artisan marca o 1º crack sozinho quando a BT passa de uma temperatura (phases[2]);
// quem ouve e toca marca outra hora. Comparar uma marca com a outra inventa diferença de desenvolvimento, de DTR e de RoR. Aqui, a conta refeita à parte, sobre a curva do arquivo.
// uso: node testes/regua.js <index.html> <pasta dos .alog> [index.html da v2.33]
const { carrega, comLetras } = require('./app.js'), fs = require('fs'), path = require('path');
const [, , arq, LOGS, velho] = process.argv, app = carrega(arq), AL = app.OCRALOG, AN = app.OCRAN, C = app.OCR, copia = x => JSON.parse(JSON.stringify(x));
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra != null ? '\n        ' + (typeof extra === 'string' ? extra : JSON.stringify(extra)).slice(0, 600) : '')); } };
const bloco = (nome, f) => { try { f(); } catch (e) { feitos++; falhas++; console.log('FALHA · ' + nome + ' quebrou: ' + e.message); } };
const perto = (a, b, tol) => typeof a === 'number' && typeof b === 'number' && Math.abs(a - b) <= tol, recusa = f => { try { f(); return ''; } catch (e) { return e.alog ? e.message : 'ERRO SEM AVISO: ' + e.message; } };

/* ---------- a conta à parte ---------- */
const TXT = Object.fromEntries(fs.readdirSync(LOGS).filter(f => /^OCR \d+\.alog$/.test(f)).map(f => [f.match(/\d+/)[0], fs.readFileSync(path.join(LOGS, f), 'utf8')])), NS = Object.keys(TXT);
const le = (n, a = AL, t = TXT[n]) => copia(a.lerAlog(t, 'OCR ' + n + '.alog')), bruto = n => AL.parsePy(TXT[n]);
const med3 = (v, i) => [v[i - 1], v[i], v[i + 1]].filter(x => x != null).sort((a, b) => a - b)[1];
/* inclinação da reta de mínimos quadrados em 30 s, pela fórmula das somas (o app pode usar outra) */
function inclina(t, b, x, fim) { let n = 0, st = 0, sb = 0, stt = 0, stb = 0; t.forEach((u, i) => { if (Math.abs(u - x) > 15 || u > fim) return; const y = med3(b, i), z = u - x; n++; st += z; sb += y; stt += z * z; stb += z * y; }); return 60 * (n * stb - st * sb) / (n * stt - st * st); }
function conta(d) {
  const [c, , f, , , , dr] = d.timeindex, t = d.timex.map(x => x - d.timex[c]), b = d.temp2, e = d.temp1; let v = c; for (let i = c; i < f; i++) if (b[i] > 0 && b[i] < b[v]) v = i;
  let p = v; while (b[p] < d.phases[2]) p++;
  const calor = ate => { const l = []; let i = v; while (b[i] < 198) i++; for (; i <= ate; i++) l.push(e[i] - b[i]); return l.reduce((x, y) => x + y, 0) / l.length; };
  return { t, b, e, f, dr, p, desvio: f - p, tm: t[f], tp: t[p], td: t[dr], rorM: inclina(t, b, t[f], t[dr]), rorP: inclina(t, b, t[p], t[dr]), calorM: calor(f), calorP: calor(p) };
}
const sessao = (IA, IB, mud) => { const s = C.newSession({ A: IA.id.ocr, B: IB.id.ocr }); s.torra.A.importado = IA; s.torra.B.importado = IB; s.par.mudancas = mud || []; return s; };
const dif = (IA, IB) => AN.difsTorra(sessao(IA, IB)), item = (D, k) => D.itens.find(i => i.k === k) || {}, fora = (D, k) => D.fora.some(f => f.k === k);

/* ---------- a marca e a passagem ---------- */
const PASTA = path.join(LOGS, 'registros_painel'), MD = { 371: 'OCR_371_25-12-2026-1.md', 372: 'OCR_372_25-12-2026-1.md', 370: 'torra_B_2026-12-07.md', 369: 'torra_A_2026-12-07.md', 368: 'torra_2026-11-12-3.md', 367: 'torra_2026-11-12-1.md', 366: 'torra_2026-10-24-2.md', 365: 'torra_2026-10-24-1.md', 364: 'torra_2026-10-21.md', 363: 'torra_2026-10-04-1.md', 362: 'torra_2026-10-04.md' };
bloco('cada arquivo diz que tipo de marca tem', () => {
  const erros = [], tipos = {}; NS.forEach(n => { const k = conta(bruto(n)), I = le(n), V = I.curva; if (!V) return erros.push(n + ' sem curva'); tipos[n] = V.auto;
    if (V.auto !== (Math.abs(k.desvio) <= 1)) erros.push(n + ' auto ' + V.auto + ', desvio ' + k.desvio); if (V.em !== 205) erros.push(n + ' em ' + V.em);
    if (!perto(V.marca.t, k.tm, 0.06) || !perto(V.passa.t, k.tp, 0.06)) erros.push(n + ' tempo ' + JSON.stringify([V.marca.t, k.tm, V.passa.t, k.tp]));
    if (!perto(V.marca.ror, k.rorM, 0.15) || !perto(V.passa.ror, k.rorP, 0.15)) erros.push(n + ' ror ' + JSON.stringify([V.marca.ror, k.rorM, V.passa.ror, k.rorP]));
    if (!perto(V.marca.calor, k.calorM, 0.15) || !perto(V.passa.calor, k.calorP, 0.15)) erros.push(n + ' calor ' + JSON.stringify([V.marca.calor, k.calorM, V.passa.calor, k.calorP])); });
  ok('tempo, RoR e calor nos dois pontos, nos ' + NS.length + ' arquivos', !erros.length, erros.slice(0, 4)); ok('só a 371 foi marcada à mão', NS.filter(n => !tipos[n]).join() === '371', NS.filter(n => !tipos[n]));
});
bloco('a curva guardada', () => {
  const erros = []; let maior = 0; NS.forEach(n => { const k = conta(bruto(n)), V = le(n).curva; maior = Math.max(maior, JSON.stringify(V).length);
    if (V.de > k.tp - 60 || V.de < k.tp - 130) erros.push(n + ' começa em ' + V.de); const ult = V.de + (V.ror.length - 1) * V.passo; if (ult > k.td - 15 || ult < k.td - 15 - 2 * V.passo) erros.push(n + ' acaba em ' + ult + ', DROP ' + k.td);
    V.ror.forEach((r, i) => { const x = inclina(k.t, k.b, V.de + i * V.passo, k.td); if (!perto(r, x, 0.25)) erros.push(n + ' aos ' + (V.de + i * V.passo) + ': ' + r + ' × ' + x); });
    if (!perto(V.fim.calor, k.e[k.dr] - k.b[k.dr], 0.06)) erros.push(n + ' calor no DROP ' + V.fim.calor); });
  ok('é o RoR do arquivo, de antes do 1º crack ao DROP', !erros.length, erros.slice(0, 5)); ok('pesa menos de 500 letras por torra', maior < 500, maior);
});

/* ---------- a comparação ---------- */
bloco('o que volta de um backup', () => {
  const I = le(371), J = AL.juntaPainel(le(371), AL.lerPainel(fs.readFileSync(path.join(PASTA, MD[371]), 'utf8'), MD[371])), com = f => { const x = copia(I); f(x); return x; };
  ok('o que o app gravou passa: só o .alog, com o registro, e o de antes da v2.34, sem curva', AL.curvaOk(I) && AL.curvaOk(copia(J)) && AL.curvaOk(com(x => { delete x.curva; })) && NS.every(n => AL.curvaOk(le(n))), NS.filter(n => !AL.curvaOk(le(n))));
  const ruins = { 'curva que é texto': x => { x.curva = 'x'; }, 'curva que é lista': x => { x.curva = []; }, 'sem o RoR': x => { delete x.curva.ror; }, 'RoR com texto': x => { x.curva.ror[3] = '<img src=x>'; }, 'RoR sem fim': x => { x.curva.ror = Array(5000).fill(1); }, 'passo zero': x => { x.curva.passo = 0; }, 'começo que é texto': x => { x.curva.de = '10'; },
    'sem a marca': x => { x.curva.marca = null; }, 'marca sem hora': x => { x.curva.marca = { bt: 200 }; }, 'passagem que é texto': x => { x.curva.passa = 'x'; }, 'sem o fim': x => { delete x.curva.fim; }, 'temperatura que é texto': x => { x.curva.em = '205'; }, 'sem o DROP': x => { delete x.campos.drop; }, 'DROP sem hora': x => { x.campos.drop = { v: 'x' }; }, 'sem o 1º crack': x => { delete x.campos.fc; },
    'registro sem arquivo': x => { x.painel = {}; }, 'registro que é texto': x => { x.painel = 'x'; }, 'calor que é objeto': x => { x.curva.fim.calor = {}; } };
  const passou = Object.keys(ruins).filter(k => { try { return AL.curvaOk(com(ruins[k])); } catch (e) { return true; } }); ok('o estragado se conhece, um a um (' + Object.keys(ruins).length + ')', !passou.length, passou);
});
bloco('371 × 372, uma marcada à mão e a outra não', () => {
  const a = conta(bruto(371)), b = conta(bruto(372)), D = dif(le(371), le(372)), dev = (b.td - b.tp) - (a.td - a.tp), dtr = 100 * ((b.td - b.tp) / b.td - (a.td - a.tp) / a.td);
  ok('mede as duas ao passar de 205 °C', D.regua && D.regua.tipo === 'passa' && /205/.test(D.regua.txt), D.regua);
  ok('desenvolvimento', perto(item(D, 'dev').d, dev, 0.2) && Math.abs(dev) < 35, [item(D, 'dev'), dev]); ok('DTR', perto(item(D, 'dtr').d, dtr, 0.2) && dtr < 4, [item(D, 'dtr'), dtr]);
  ok('RoR no 1º crack', perto(item(D, 'rorFc').d, b.rorP - a.rorP, 0.2) && !item(D, 'rorFc').notavel, item(D, 'rorFc')); ok('1º crack', perto(item(D, 'fc').d, b.tp - a.tp, 0.2), item(D, 'fc'));
  ok('Maillard', perto(item(D, 'maillard').d, (b.tp - le(372).campos.amarelo.v.t) - (a.tp - le(371).campos.amarelo.v.t), 0.2), item(D, 'maillard'));
  const s = sessao(le(371), le(372)), calor = AN.alternativas(s).find(x => x.k === 'calor'); ok('calor medido no mesmo trecho das duas, dos 198 aos 205 °C', calor && /dos 198 aos 205 °C/.test(calor.estado) && calor.estado.includes(String(a.calorP.toFixed(1)).replace('.', ',')) && calor.estado.includes(String(b.calorP.toFixed(1)).replace('.', ',')) && calor.atencao === (Math.abs(b.calorP - a.calorP) >= 5), [calor, a.calorP, b.calorP]);
  ok('o rótulo do RoR não diz que é do Artisan', !/Artisan/.test(item(D, 'rorFc').rot), item(D, 'rorFc').rot);
});
bloco('duas marcadas à mão', () => {
  const mao = (n, x) => { const d = bruto(n); return AL.resumir(Object.assign(d, { timeindex: d.timeindex.map((v, i) => i === 2 ? v + x : v) }), 'OCR ' + n + '.alog'); }, A = copia(mao(371, 0)), B = copia(mao(372, 9)), D = dif(A, B);
  ok('cada uma na hora ouvida', D.regua.tipo === 'ouvido' && item(D, 'fc').a === 626 && item(D, 'fc').b === B.campos.fc.v.t && item(D, 'dev').d === Math.round((B.campos.dev.v - A.campos.dev.v) * 10) / 10, [D.regua, item(D, 'fc'), item(D, 'dev')]);
  ok('RoR pela mesma conta nas duas', item(D, 'rorFc').a === A.curva.marca.ror && item(D, 'rorFc').b === B.curva.marca.ror, item(D, 'rorFc'));
});
bloco('temperaturas de marca diferentes', () => {
  const d = bruto(370), k = conta(Object.assign({}, d, { phases: [150, 154, 200, 216] })), I = AL.resumir(Object.assign(d, { phases: [150, 154, 200, 216], timeindex: d.timeindex.map((v, i) => i === 2 ? k.p : v) }), 'OCR 370.alog');
  const D = dif(copia(le(369)), copia(I)); ok('não se comparam', I.curva.auto && I.curva.em === 200 && D.regua.tipo === 'fora' && ['fc', 'dev', 'dtr', 'maillard', 'rorFc', 'rorMai', 'rorDev'].every(x => fora(D, x) && item(D, x).k == null), [D.regua, D.fora]);
  ok('o que não depende do 1º crack continua', item(D, 'total').k === 'total' && item(D, 'seca').k === 'seca' && item(D, 'drop').k === 'drop');
});
if (velho) bloco('entre arquivos de marca automática, nada muda', () => {
  const L37 = comLetras(velho), sessao = (a, b) => { const s = C.newSession({ A: 'OCR 801', B: 'OCR 802' }); s.torra.A.importado = a; s.torra.B.importado = b; return s; }, v = carrega(velho), AV = v.OCRAN, autos = NS.filter(n => n !== '371'), novo = Object.fromEntries(autos.map(n => [n, le(n)])), ant = Object.fromEntries(autos.map(n => [n, le(n, v.OCRALOG)])), erros = []; let pares = 0;
  autos.forEach(x => autos.forEach(y => { if (x === y) return; pares++; const D = L37(AN.difsTorra(sessao(novo[x], novo[y]))), V = L37(AV.difsTorra(sessao(ant[x], ant[y]))), igual = V.itens.every(i => JSON.stringify(item(D, i.k)) === JSON.stringify(i)) && JSON.stringify(V.gasPosFc) === JSON.stringify(D.gasPosFc) && JSON.stringify(V.fora) === JSON.stringify(D.fora);
    if (!igual) erros.push(x + ' × ' + y + ': ' + JSON.stringify(V.itens.filter(i => JSON.stringify(item(D, i.k)) !== JSON.stringify(i)).map(i => [i, item(D, i.k)]))); const s = sessao(novo[x], novo[y]), z = sessao(ant[x], ant[y]), cal = (A, q) => JSON.stringify(L37(A.alternativas(q).filter(a => a.k === 'calor'))); if (cal(AN, s) !== cal(AV, z)) erros.push(x + ' × ' + y + ' calor'); if (JSON.stringify(L37(AN.entradasDif(s.torra, []))) !== JSON.stringify(L37(AV.entradasDif(z.torra, [])))) erros.push(x + ' × ' + y + ' entradas'); }));
  ok(pares + ' pares com os mesmos números da v2.33', !erros.length, erros.slice(0, 3));
  /* sessão importada antes da v2.34: não diz que tipo de marca é */
  const A = le(371, v.OCRALOG), B = le(372, v.OCRALOG), D = dif(A, B); ok('importação antiga com marcas diferentes: fora, e diz o que fazer', D.regua.tipo === 'fora' && fora(D, 'dev') && fora(D, 'dtr') && fora(D, 'rorFc') && /de novo/.test(D.regua.txt), [D.regua, D.itens.map(i => i.k)]);
  const al = AN.alternativas(sessao(A, B)).find(x => x.k === 'calor'); ok('nem acusa calor', !al || !al.atencao, al);
  const E = dif(le(369, v.OCRALOG), le(370, v.OCRALOG)), F = AV.difsTorra(sessao(le(369, v.OCRALOG), le(370, v.OCRALOG))); ok('importação antiga de marcas iguais: a mesma leitura', JSON.stringify(E.itens) === JSON.stringify(F.itens) && JSON.stringify(E.fora) === JSON.stringify(F.fora), [E.itens, F.itens]);
  const G = dif(le(369, v.OCRALOG), le(370)); ok('uma importação antiga e uma nova, as duas automáticas: comparam', G.regua.tipo === 'marca' && item(G, 'dev').k === 'dev', G.regua);
  const H = dif(le(371), le(372, v.OCRALOG)); ok('uma antiga e uma nova de marcas diferentes: fora', H.regua.tipo === 'fora', H.regua);
});

/* ---------- a volta do RoR ---------- */
bloco('queda e volta do RoR', () => {
  const erros = []; NS.forEach(n => { const k = conta(bruto(n)), I = le(n), q = AN.repique(I, I.curva.passa.t), l = []; for (let x = k.tp; x <= k.td - 15; x += 2) l.push([x - k.tp, inclina(k.t, k.b, x, k.td)]); let m = 0; l.forEach(([, a], i) => l.slice(i + 1).forEach(([, b]) => { m = Math.max(m, b - a); }));
    if (!perto(q.volta, m, 0.35)) erros.push(n + ': app ' + JSON.stringify(q) + ' × ' + m.toFixed(2)); }); ok('a maior volta depois do 1º crack, nos ' + NS.length + ' arquivos', !erros.length, erros.slice(0, 5));
  const q = AN.repique(le(371), le(371).curva.passa.t); ok('371: cai a 3 e volta a mais de 5', perto(q.menos, 3, 0.3) && perto(q.volta, 2.3, 0.35) && perto(q.emMenos, 73, 8), q);
  const z = AN.repique(le(369), le(369).curva.passa.t); ok('369: não volta', z.volta < 1, z);
  /* o que a tabela mostra tem de fechar a conta: "sem repique" vale 0, e o que é notável se decide pela volta medida, para 0,9 × 1 não virar uma diferença de 1 */
  const T = Object.fromEntries(NS.filter(n => n !== '371').map(n => { const I = le(n); return [n, { I, q: AN.repique(I, I.curva.marca.t) }]; })), ks = Object.keys(T), mal = []; let nenhum = 0, um = 0;
  ks.forEach((a, i) => ks.slice(i + 1).forEach(b => { const D = dif(T[a].I, T[b].I), x = item(D, 'repique'), qa = T[a].q, qb = T[b].q, v = q => q.mais == null ? 0 : q.volta, d = Math.round((v(qb) - v(qa)) * 10) / 10; if (D.regua.tipo !== 'marca') return;
    if (qa.mais == null && qb.mais == null) { nenhum++; if (x.k) mal.push([a, b, 'nenhuma tem repique, e há Δ', x.d]); } else { if ((qa.mais == null) !== (qb.mais == null)) um++; if (x.a !== v(qa) || x.b !== v(qb) || x.d !== d || x.notavel !== (Math.abs(qb.volta - qa.volta) >= 1 - 1e-9)) mal.push([a, b, x, v(qa), v(qb), d]); } }));
  ok('repique: as células e o Δ fecham a conta (' + nenhum + ' pares sem nenhum, ' + um + ' só em uma)', !mal.length && nenhum > 20 && um > 20, mal.slice(0, 4));
  const d = bruto(369), f = d.timeindex[2]; d.temp2[f + 20] += 8; ok('um ponto falso da sonda não vira volta', AN.repique(AL.resumir(d, 'OCR 369.alog'), 558).volta < 1, AN.repique(AL.resumir(d, 'OCR 369.alog'), 558));
});

/* ---------- o registro do painel de torra ---------- */
if (!fs.existsSync(PASTA)) console.log('sem ' + PASTA + ': o registro do painel não foi testado');
else {
  const md = n => fs.readFileSync(path.join(PASTA, MD[n]), 'utf8'), P = n => AL.lerPainel(md(n), MD[n]), junta = n => copia(AL.juntaPainel(le(n), P(n))), gas = I => I.eventos.filter(e => e.grupo === 'gas' && e.valor != null).map(e => e.valor);
  const doMd = n => { const j = JSON.parse(md(n).split('```json')[1].split('```')[0]).registro; return j; };
  bloco('os dois da mesma torra se completam', () => {
    const I = junta(372), R = doMd(372), quer = R.ctrl.log.filter(x => x.canal === 'gas').map(x => x.v).filter((v, i, l) => v !== l[i - 1]);
    ok('o gás do painel entra, sem repetir', JSON.stringify(gas(I)) === JSON.stringify(quer) && quer.length === 10, [gas(I), quer]); ok('com hora, unidade e fase', I.eventos.every(e => typeof e.t === 'number' && e.fase === 'durante a torra' && e.o === 'painel') && I.eventos.filter(e => e.grupo === 'gas').every(e => e.unidade === 'mbar'), I.eventos[1]);
    ok('ar e rotação também', I.eventos.filter(e => e.grupo === 'ar').length === 2 && I.eventos.filter(e => e.grupo === 'rpm').map(e => e.valor).join() === '70,65', I.eventos.filter(e => e.grupo !== 'gas'));
    ok('o 1º crack passa a ser o tocado', perto(I.campos.fc.v.t, 605, 3) && I.campos.fc.o === 'painel' && !I.curva.auto && perto(I.campos.fc.v.bt, 207.1, 0.3), I.campos.fc); const T = I.campos.drop.v.t;
    ok('desenvolvimento e DTR saem dele', perto(I.campos.dev.v, T - I.campos.fc.v.t, 0.11) && perto(I.campos.dtr.v, 100 * (T - I.campos.fc.v.t) / T, 0.06), [I.campos.dev, I.campos.dtr]); ok('RoR no toque, pela conta do app', perto(I.campos.rorFc.v, 7, 0.4) && I.campos.rorFc.o === 'app', I.campos.rorFc);
    ok('peso verde do painel', I.campos.pesoVerde.v === 4 && I.campos.pesoVerde.o === 'painel', I.campos.pesoVerde); ok('diz de qual arquivo veio', I.painel && I.painel.arquivo === MD[372], I.painel); ok('não diz mais que o gás faltou', !I.avisos.some(a => /gás/.test(a)), I.avisos);
    ok('não toca no resumo que recebeu', (() => { const a = le(372), b = JSON.stringify(a); AL.juntaPainel(a, P(372)); return JSON.stringify(a) === b; })());
  });
  bloco('371 × 372 com os registros', () => {
    const A = junta(371), B = junta(372), D = dif(A, B); ok('comparados pelo 1º crack ouvido', D.regua.tipo === 'ouvido', D.regua); ok('+39 s, não +56', perto(item(D, 'dev').d, 39, 3), item(D, 'dev')); ok('DTR +4,6, não +6,8', perto(item(D, 'dtr').d, 4.6, 0.5), item(D, 'dtr'));
    ok('RoR 5,9 × 7,0', perto(item(D, 'rorFc').a, 5.9, 0.35) && perto(item(D, 'rorFc').b, 7, 0.35), item(D, 'rorFc')); const E = AN.entradasDif({ A: { importado: A }, B: { importado: B } }, []);
    ok('a única decisão diferente de gás é o 5º ajuste', E.length === 1 && E[0].k === 'gas' && /5º ajuste: de 10 para 10,5 mbar$/.test(E[0].txt), E); ok('o último ajuste volta a ser comparado', item(D, 'gasUlt').k === 'gasUlt' && !D.semGas.length, [item(D, 'gasUlt'), D.semGas]);
    /* os ajustes estão no registro do painel: mandar repetir "os passos do .alog" seria mandar procurar onde não há */
    const s = sessao(A, B, ['fim mais curto']), K = AN.decide(s), diz = [E[0].linha, E[0].manter.A, E[0].manter.B, K.partes.atencao].concat(K.passos.filter(p => p.aplica).map(p => p.texto)), semP = AN.entradasDif({ A: { importado: le(369) }, B: { importado: le(370) } }, []);
    ok('a recomendação aponta para o registro', /mesmos passos do registro do painel dele/.test(E[0].manter.A) && /mesmos passos do registro do painel dele/.test(E[0].manter.B), E[0].manter); ok('nenhuma frase dá o gás do painel como lido no .alog', /5º ajuste/.test(K.partes.atencao) && !diz.some(t => /\.alog/.test(t || '')), diz.filter(t => /\.alog/.test(t || '')));
    ok('sem registro, a frase é a de sempre', semP.length === 1 && / \(lido nos \.alog\)$/.test(semP[0].linha), semP);
  });
  bloco('todos os registros, nas onze torras', () => { const erros = []; Object.keys(MD).forEach(n => { const m = recusa(() => junta(n)); if (m) return erros.push(n + ': ' + m); const I = junta(n), R = doMd(n), toc = (R.markSrc || {}).fc === 'manual'; if (I.curva.auto === toc) erros.push(n + ' toque ' + toc + ', auto ' + I.curva.auto); if (n !== '362' && gas(I).length < 6) erros.push(n + ' gás ' + gas(I)); });
    ok('lidos e juntados', !erros.length, erros); ok('362 já tinha o gás no .alog: fica o dele', junta(362).eventos.every(e => e.o === 'marcado'), junta(362).eventos.length);
    const J7 = junta(367), t0 = doMd(367).ctrl.log.filter(x => x.canal === 'gas').map(x => x.t); ok('cada ajuste vai para o relógio do .alog', J7.eventos.filter(e => e.grupo === 'gas').every(e => t0.some(t => perto(e.t, t + J7.painel.desvio, 0.06))) && J7.painel.desvio > 2, J7.eventos.slice(0, 3));
    const d = J7.painel.desvio; ok('o relógio da 367 estava 4 s atrás, e é acertado', perto(d, 4, 1.5) && perto(junta(368).painel.desvio, 0, 1.5), [d, junta(368).painel.desvio]); });
  bloco('peso do painel (4 kg) contra a capacidade digitada no Artisan (5 kg)', () => { const A = junta(371), B = le(372), E = AN.entradasDif({ A: { importado: A }, B: { importado: B } }, []), cr = AN.alternativas(sessao(A, B)); ok('fontes diferentes não viram diferença de carga', A.campos.pesoVerde.v !== B.campos.pesoVerde.v && !E.some(x => x.k === 'peso') && !cr.some(x => x.atencao && /peso verde/.test(x.estado)), [E, cr]); });
  bloco('ar do painel contra ar do Artisan', () => { const E = AN.entradasDif({ A: { importado: le(361) }, B: { importado: junta(371) } }, []); ok('"Ar 1 100%" e "Ar 1" são o mesmo', !E.some(x => x.k === 'ar'), E.filter(x => x.k === 'ar')); });
  bloco('registro de outra torra', () => { const m = [[371, 372], [372, 371], [369, 370], [370, 369], [367, 368], [365, 366], [366, 365], [364, 365]].map(([a, b]) => [a, b, recusa(() => AL.juntaPainel(le(a), P(b)))]); ok('é recusado, com aviso', m.every(x => /outra torra/.test(x[2])), m.filter(x => !/outra torra/.test(x[2])));
    const dia = P(371); dia.carga -= 864e5; ok('mesma curva de outro dia também', /outra torra/.test(recusa(() => AL.juntaPainel(le(371), dia)))); });
  bloco('arquivo que não é um registro', () => { const T = md(372), casos = { 'vazio': '', 'texto': '# Torra\n\nsem bloco', 'cortado': T.slice(0, T.length - 500), 'outro formato': T.replace('torra-painel/registro', 'outra-coisa'), 'versão nova': T.replace(/"v":\s*1,/, '"v":2,'), 'sem leituras': T.replace(/"reads":\s*\[/, '"leituras":[') };
    Object.entries(casos).forEach(([k, t]) => { const m = recusa(() => AL.lerPainel(t, 'x.md')); ok('recusa: ' + k, m && !/SEM AVISO/.test(m), m || 'aceitou'); });
    const j = doMd(372); j.ctrl.log.push({ t: 'x', canal: 'gas', v: 3 }, { t: 300, canal: 'gas', v: '<b>9</b>' }, null, { t: 400, canal: 'gas', v: 77, retirado: true }, { t: 9e9, canal: 'gas', v: 5 }); const I = copia(AL.juntaPainel(le(372), AL.lerPainel('```json\n' + JSON.stringify({ formato: 'torra-painel/registro', v: 1, registro: j }) + '\n```', 'x.md')));
    ok('controle ilegível, retirado ou fora da torra não entra', JSON.stringify(gas(I)) === JSON.stringify(gas(junta(372))), gas(I)); });
}
console.log(falhas ? falhas + ' de ' + feitos + ' FALHARAM' : feitos + ' de ' + feitos + ' ok'); process.exit(falhas ? 1 : 0);

// Carrega os módulos sem tela do Triângulo OCR (OCR, OCRALOG, OCRLEX, OCRAN) a partir de um index.html e gera sessões de teste.
const fs = require('fs'), vm = require('vm'), path = require('path');
/* troca(src): altera o código antes de carregar, para simular as regras de outra versão */
function carrega(arq, troca) {
  let src = [...fs.readFileSync(arq, 'utf8').matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n;\n');
  const i = src.indexOf('const C = window.OCR, AN = window.OCRAN'), ini = src.lastIndexOf('(function', i);
  src = src.slice(0, ini); if (troca) src = troca(src);
  const ctx = { console, Math, JSON, Date, Number, String, Object, Array, Set, Map, RegExp, Error, isNaN, parseFloat, parseInt, crypto: require('crypto').webcrypto };
  ctx.window = ctx; vm.createContext(ctx); vm.runInContext(src, ctx); return ctx;
}
/* troca um trecho que precisa existir uma vez só: se o código mudar, o teste avisa em vez de passar sem testar */
const trecho = (de, para) => src => { const n = src.split(de).length - 1; if (n !== 1) throw new Error('trecho achado ' + n + ' vezes: ' + de.slice(0, 70)); return src.replace(de, () => para); };

function gerador(app, logs, semente) {
  let seed = semente || 12345; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648, pick = a => a[Math.floor(rnd() * a.length)];
  const C = app.OCR, AXK = C.AXES.map(a => a.k), copia = x => JSON.parse(JSON.stringify(x)), imp = {};
  const alog = c => { if (!imp[c]) { const nome = 'OCR ' + c + '.alog'; imp[c] = app.OCRALOG.lerAlog(fs.readFileSync(path.join(logs, nome), 'utf8'), nome); } return copia(imp[c]); };
  function ficha(av, aloc, va, vb, pref) {
    const ia = aloc.indexOf('A'), ib = 1 - ia, e = { 0: {}, 1: {} }, val = v => v == null ? { estado: 'nao_avaliado', v: null } : { estado: 'valor', v };
    AXK.forEach((k, i) => { e[ia][k] = val(va[i]); e[ib][k] = val(vb[i]); });
    return { avaliador: av, alocacao: aloc, livre: { 0: '', 1: '' }, esfriar: { 0: '', 1: '' }, eixos: e, descritores: [], sinais: { 0: { estado: 'nenhum', itens: [] }, 1: { estado: 'nenhum', itens: [] } },
      preferencia: { escolha: pref === 'nenhuma' ? 'nenhuma' : pref ? String(aloc.indexOf(pref)) : null, justificativa: '' }, travada: true, travadaEm: 1, criadaEm: 1, cega: true };
  }
  /* o que se escreve e se marca na ficha (texto livre, termos, sinais, hora). Sai de um sorteio à parte: as notas, os acertos e os ramos de decide continuam os
     mesmos de antes. Sem isso (até a v2.28), comparar duas versões não olhava nenhuma dessas partes, nem no relatório nem nas exportações */
  let sem2 = 54321; const r2 = () => (sem2 = (sem2 * 1103515245 + 12345) % 2147483648) / 2147483648, um = a => a[Math.floor(r2() * a.length)];
  const AN = app.OCRAN, LX = app.OCRLEX, liso = x => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const LIVRE = ['', 'caramelo, maçã vermelha', 'final "seco", curto', 'mais limpo;\nfica doce ao esfriar', 'lembra <b>cacau</b> & nibs'], MEUS = ['bala "de goma"', 'Caixeta', 'chá & mel', 'doce de leite <argentino>', 'caramélo'], MEU_SINAL = ['gosto de "borracha"', 'metálico'];
  function preenche(f) {
    const novo = (l, k, x) => { if (!l.some(y => y.pos === x.pos && liso(y[k]) === liso(x[k]))) l.push(x); }, quando = () => ({ fase: um(['', ...AN.FASES]), intensidade: um(['', 'leve', 'média', 'forte']) });
    [0, 1].forEach(p => { f.livre[p] = um(LIVRE); f.esfriar[p] = um(LIVRE);
      for (let i = Math.floor(r2() * 4); i--;) { const meu = r2() < 0.25, x = meu ? um(MEUS) : um(LX.TERMS); novo(f.descritores, 'termo', Object.assign({ pos: p, familia: meu ? null : x.familia, termo: meu ? x : x.nome, livre: meu }, quando())); }
      const q = r2(), itens = []; if (q < 0.4) for (let i = 1 + Math.floor(r2() * 3); i--;) novo(itens, 'sinal', Object.assign(r2() < 0.2 ? { sinal: um(MEU_SINAL), livre: true } : { sinal: um(AN.SINAIS) }, quando()));
      f.sinais[p] = { estado: itens.length ? 'registrado' : q < 0.7 ? 'nenhum' : 'nao_avaliado', itens }; });
    f.preferencia.justificativa = um(LIVRE); f.minInicio = Math.round(80 + r2() * 40) / 10; f.minFim = Math.round(f.minInicio * 10 + r2() * 90) / 10;
  }
  /* alguns zeros na régua, que são "não percebido". Sorteio à parte, para o resto da sessão continuar o mesmo */
  let sem3 = 777; const r3 = () => (sem3 = (sem3 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function zeros(s) { let n = 0; s.desc.fichas.forEach(f => [0, 1].forEach(p => Object.keys(f.eixos[p]).forEach(k => { if (r3() < 0.12) { f.eixos[p][k] = { estado: 'nao_percebido', v: null }; n++; } }))); return n > 0; }
  /* o que o guia sensorial grava (desde a v2.31): de quem é a palavra, certeza, agrado, como ficou ao esfriar, só a família, o que se procurou na outra xícara e o retrogosto. Outro sorteio à parte */
  let sem4 = 4242; const r4 = () => (sem4 = (sem4 * 1103515245 + 12345) % 2147483648) / 2147483648, sai = a => a[Math.floor(r4() * a.length)];
  function guia(s) { s.desc.fichas.forEach(f => {
    f.descritores.forEach(d => { d.origem = sai(d.livre ? ['livre', 'escrita', 'guia'] : ['livre', 'lista', 'guia', 'conferida']); if (!d.livre && r4() < 0.2 && !f.descritores.some(o => o.pos === d.pos && o.termo === d.familia)) { d.termo = d.familia; d.nivel = 'familia'; }
      const c = sai(['', 'certa', 'provável', 'dúvida']), g = sai(['', '', ...Object.keys(AN.AGRADO)]), e = sai(['', ...Object.keys(AN.EVOLUCAO)]); if (c) d.certeza = c; if (g) d.agrado = g; if (e) d.evolucao = { v: e, min: 18.5 }; });
    [0, 1].forEach(p => { f.descritores.forEach(d => { const k = LX.chave(d.termo); if (d.pos !== p && !f.descritores.some(o => o.pos === p && LX.chave(o.termo) === k) && r4() < 0.5) { f.conferidas = f.conferidas || {}; (f.conferidas[p] = f.conferidas[p] || {})[k] = 'nao'; } });
      if (r4() < 0.6) { const o = {}, n = Math.floor(r4() * 4); if (n) o.tempos = Array.from({ length: n }, () => Math.round(40 + r4() * 260) / 10); if (r4() < 0.8) o.limpeza = Math.floor(r4() * 4); const q = AN.RETRO.fica.filter(() => r4() < 0.2); if (q.length) o.fica = q; if (r4() < 0.7) o.agrado = sai(Object.keys(AN.AGRADO));
        if (Object.keys(o).length) (f.retrogosto = f.retrogosto || {})[p] = o; } }); }); }
  function sessao() {
    const tri = rnd() < 0.55, des = pick(['diferenca', 'semelhanca']), n = pick([12, 18, 24]);
    const [avs, modo] = pick([[['Ana'], 'solo'], [['Ana', 'Bruno'], 'revezamento'], [['Ana', 'Bruno', 'Carla'], 'revezamento']]);
    const mudancas = pick([['DROP mais tarde'], ['DROP mais tarde'], ['gás 1 mbar a menos', 'DROP mais tarde'], [], ['carga mais fria']]);
    const s = C.newSession({ A: 'OCR 801', B: 'OCR 802', objetivo: pick(['Mais doçura', 'Melhor para coado V60', '']), mudancas, avaliadores: avs, modo, n, desenho: des, pdMax: pick([0.2, 0.3, 0.4]), tri, desc: true });
    s.status = 'revelada'; s.desc.revelada = true;
    if (tri) {
      s.tri.plano = C.buildPlan({ n, mode: modo, tasters: avs });
      const feitas = rnd() < 0.15 ? n - 3 : n, h = Math.min(feitas, pick([1, 3, 4, 5, 6, 7, 8, 9, 10, 12, 14, 16]));
      s.tri.rodadas = s.tri.plano.slice(0, feitas).map((p, i) => { const o = C.oddOf(p.order), acerto = i < h;
        return { planoIdx: i, taster: p.taster, preparer: p.preparer, order: p.order, impar: o.pos, escolha: acerto ? o.pos : (o.pos + 1) % 3, acerto, status: 'valida', t: 1 }; });
      if (rnd() < 0.05) s.tri.interrompida = true;
      if (feitas < n) { s.tri.interrompida = true; s.status = 'interrompida'; }
      s.tri.revelado = true;
    }
    const nf = pick([0, 1, 2, 2, 3]), prefs = [pick(['A', 'B', 'nenhuma', null, 'B']), pick(['A', 'B', 'nenhuma', 'B']), pick(['A', 'B', 'nenhuma'])], base = [6, 5, 6, 5, 6, 5];
    s.desc.fichas = Array.from({ length: nf }, (_, i) => { const d = AXK.map(() => pick([-2, -1, -0.5, 0, 0, 0.5, 1, 2, null]));
      return ficha(avs[i % avs.length], pick([['A', 'B'], ['B', 'A']]), base, base.map((v, j) => d[j] == null ? null : v + d[j]), prefs[i]); });
    if (rnd() < 0.08) s.desc.fichas.push(Object.assign(ficha('Davi', ['A', 'B'], base, base, 'B'), { ladoPendente: true, semLado: true }));
    if (rnd() < 0.5) s.par.previsto = pick([{ docura: 'mais', acidez: 'igual' }, { docura: 'menos', corpo: 'mais', limpeza: 'igual' }, { finalizacao: 'mais' }, { acidez: 'mais', docura: 'mais', corpo: 'menos', limpeza: 'igual' }]);
    s.desc.fichas.forEach(preenche); s.lote = um(['', 'Arara P17', 'lote "B" <2026>']);
    s.tri.rodadas.forEach(r => { r.minAgua = Math.round(75 + r2() * 80) / 10; r.foraJanela = r.minAgua < 8 || r.minAgua > 14; });
    s.preparo.destoou = rnd() < 0.12;
    if (rnd() < 0.3) s.adocao = { controle: 'OCR 802', em: Date.UTC(2026, 11, 1, 12) };
    const par = pick([null, null, [349, 350], [342, 343], [344, 345], [359, 360]]);
    if (par) { s.torra.A.importado = alog(par[0]); s.torra.B.importado = alog(par[1]); }
    return copia(s);
  }
  /* prova em pares (desde a v2.32): mesas de três pares, uma por pessoa e por dia, com mesa invalidada e reposta, série interrompida e, às vezes, duas mesas no mesmo dia. Outro sorteio à parte */
  let sem5 = 90210; const r5 = () => (sem5 = (sem5 * 1103515245 + 12345) % 2147483648) / 2147483648, tira = a => a[Math.floor(r5() * a.length)];
  function pares() {
    const [avs, modo, prep] = tira([[['Ana'], 'solo'], [['Ana'], 'solo'], [['Ana', 'Bruno'], 'revezamento'], [['Ana', 'Bruno', 'Carla'], 'revezamento'], [['Ana'], 'dedicado', 'Davi']]), eixo = tira(C.ALVOS.map(a => a.k)), dir = tira(['mais', 'menos']);
    const n = tira(C.planosPar(modo === 'solo' ? 1 : avs.length)), forca = tira([0.05, 0.3, 0.5, 0.7, 0.85, 0.95, 1]), quer = dir === 'mais' ? 'B' : 'A', t0 = Date.UTC(2026, 10, 2, 15);
    const s = C.newSession({ A: 'OCR 801', B: 'OCR 802', objetivo: tira(['Comparação prévia', 'Mais doçura', 'coado menos seco']), mudancas: tira([['DROP mais tarde'], ['DROP mais tarde'], ['DROP mais tarde'], ['gás 1 mbar a menos', 'DROP mais tarde'], []]), avaliadores: avs, modo, preparador: prep, pares: n, alvo: { eixo, dir, termo: tira(['caramelo', 'chá & mel', 'gosto de "papel"']) } });
    s.dir.travadoEm = s.criadaEm = t0; s.dir.mesas = C.montaMesas({ n, mode: modo, tasters: avs, preparer: prep }); if (r5() < 0.15) { const i = Math.floor(r5() * s.dir.mesas.length); s.dir.mesas[i].inval = { motivo: 'Xícaras fora das posições do mapa', t: t0 }; s.dir.mesas.push(C.repoeMesa(s.dir.mesas, i)); }
    const junta = r5() < 0.2, para = r5() < 0.12 ? s.dir.mesas.length - 1 : s.dir.mesas.length;
    s.dir.mesas.slice(0, para).forEach((m, i) => { const t = t0 + Math.floor(i / (junta ? avs.length * 2 : avs.length)) * 864e5 + (i % avs.length) * 36e5; m.ini = t; m.aguaEm = r5() < 0.9 ? t + 3e5 : null; m.fim = t + 12e5;
      m.resp = [0, 1, 2].map(j => { const letra = r5() < forca ? quer : quer === 'A' ? 'B' : 'A', min = m.aguaEm ? Math.round((8 + r5() * 7) * 10) / 10 : null; return { pos: C.ladoDe(m, j).indexOf(letra), letra, t: t + 9e5, min, fora: min != null && (min < 8 || min > 14) }; }); });
    s.status = para < s.dir.mesas.length ? 'interrompida' : 'revelada'; s.dir.interrompida = para < s.dir.mesas.length; s.dir.revelado = true; s.dir.reveladoEm = Math.max(...s.dir.mesas.slice(0, para).map(m => m.fim), t0); s.preparo.destoou = r5() < 0.08; if (r5() < 0.1) s.dir.desvios.push({ t: t0, texto: 'conversa "na mesa"' });
    const par = tira([null, [349, 350], [369, 370]]); if (par) { s.torra.A.importado = alog(par[0]); s.torra.B.importado = alog(par[1]); }
    return copia(s);
  }
  return { sessao, ficha, alog, copia, zeros, guia, pares };
}
module.exports = { carrega, trecho, gerador };
/* node testes/app.js <index.html> <pasta dos .alog> <n> [pares] [sem-zeros] [sem-guia]: um store com n sessões reveladas, para abrir no navegador; com pares, só provas em pares.
   Uma em cada três tem "não percebido". sem-zeros é para comparar com versões até a v2.29, em que ele ficava fora da média e do Δ; sem-guia, até a v2.30, que não
   conhecia o que o guia sensorial grava */
if (require.main === module) {
  const [, , arq, logs, n, ...sem] = process.argv, app = carrega(arq), G = gerador(app, logs, 777), t0 = Date.UTC(2026, 10, 1, 12);
  if (sem.includes('pares')) { process.stdout.write(JSON.stringify({ schema: 3, sessoes: Array.from({ length: Number(n) }, (_, i) => Object.assign(G.pares(), { id: 'par' + String(i).padStart(3, '0'), criadaEm: t0 + i * 36e5, atualizadaEm: t0 + i * 36e5 + 18e5 })) })); process.exit(0); }
  const sessoes = Array.from({ length: Number(n) }, (_, i) => Object.assign(G.sessao(), { id: 'ger' + String(i).padStart(3, '0'), criadaEm: t0 + i * 36e5, atualizadaEm: t0 + i * 36e5 + 18e5 }));
  if (!sem.includes('sem-guia')) sessoes.forEach(s => G.guia(s));
  if (!sem.includes('sem-zeros')) sessoes.forEach((s, i) => { if (i % 3 === 0) G.zeros(s); });
  sessoes.forEach((s, i) => { const fim = s.criadaEm + (12 + i * 7 % 45) * 6e4; if (s.modulos.tri) s.tri.reveladoEm = fim; s.desc.reveladaEm = fim; });   /* o tempo de bancada, que o relatório e o Histórico mostram */
  process.stdout.write(JSON.stringify({ schema: 3, sessoes }));
}

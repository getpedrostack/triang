// Carrega os módulos sem tela do Triângulo OCR (OCR, OCRALOG, OCRLEX, OCRAN) a partir de um index.html e gera sessões de teste.
const fs = require('fs'), vm = require('vm'), path = require('path');
/* troca(src): altera o código antes de carregar, para simular as regras de outra versão */
function carrega(arq, troca) {
  let src = [...fs.readFileSync(arq, 'utf8').matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].filter(m => !m[0].startsWith("<script data-cedo")).map(m => m[1]).join('\n;\n');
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
  /* as características ditas no guia (desde a v2.33): em parte das notas, uma resposta de até três perguntas da família. Sorteio à parte */
  let sem6 = 909; const r6 = () => (sem6 = (sem6 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function tracos(s) { s.desc.fichas.forEach(f => f.descritores.forEach(d => { const P = LX.perguntas(d.familia || 'Frutado'); if (r6() < 0.3 && P.length) d.tracos = P.slice(0, 1 + Math.floor(r6() * 3)).map(p => p.ops[Math.floor(r6() * p.ops.length)].nome.toLowerCase()); })); }
  /* se agrada no começo e no fim do retrogosto, e em que segundo cada sensação apareceu (desde a v2.33). Sorteio à parte */
  let sem8 = 313; const r8 = () => (sem8 = (sem8 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function fins(s) { s.desc.fichas.forEach(f => [0, 1].forEach(p => { const r = (f.retrogosto || {})[p], g = Object.keys(AN.AGRADO), um8 = () => g[Math.floor(r8() * g.length)]; if (!r) return;
    if (r8() < 0.75) { delete r.agrado; const q = r8(); if (q < 0.9) r.comeco = um8(); if (q > 0.1) r.fim = um8(); }
    if (r.tempos && r.fica && r8() < 0.75) { const l = r.tempos.map(t => Object.fromEntries(r.fica.filter(() => r8() < 0.6).map(x => [x, Math.round(r8() * t * 10) / 10]))); if (l.some(o => Object.keys(o).length)) r.quando = l; } })); }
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
  /* notas de 0 a 10 nas xícaras dos pares (desde a v2.33), em duas de cada três séries, algumas pela metade ou só de um lado. Outro sorteio à parte: as séries continuam as mesmas */
  let sem7 = 77; const r7 = () => (sem7 = (sem7 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function notas(s) { if (!s.dir || r7() < 1 / 3) return s; const base = { A: 3 + Math.floor(r7() * 5), B: 3 + Math.floor(r7() * 5) }, falta = r7() < 0.4, n = L => Math.max(0, Math.min(10, base[L] + Math.round((r7() + r7() + r7() - 1.5) * 2.4)));
    s.dir.mesas.forEach((m, i) => m.resp.forEach((r, j) => { const L = C.ladoDe(m, j), escolhida = r.letra || L[r.pos], v = { [escolhida]: n(escolhida), [escolhida === 'A' ? 'B' : 'A']: n(escolhida === 'A' ? 'B' : 'A') }, outra = escolhida === 'A' ? 'B' : 'A', l = [null, null]; l[r.pos] = falta && r7() < 0.3 ? null : v[escolhida]; l[1 - r.pos] = falta && r7() < 0.3 ? null : v[outra]; if (l.some(x => x != null)) r.notas = l; }));
    return s; }
  /* a preferência no lugar do atributo (desde a v2.33), em uma de cada quatro séries: as mesmas respostas, lidas pela conta dos dois lados. Outro sorteio à parte */
  let sem10 = 1; const r10 = () => (sem10 = (sem10 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function gosto(s) { if (!s.dir || r10() < 3 / 4) return s; s.par.alvo = C.limpaAlvo({ eixo: 'outro', prefere: ['geral', 'coado', 'espresso'][Math.floor(r10() * 3)] });
    s.dir.regra = C.newSession({ A: 'OCR 801', B: 'OCR 802', objetivo: '', mudancas: [], avaliadores: s.avaliadores, modo: s.modo, preparador: s.preparador, pares: s.dir.nPares, alvo: s.par.alvo }).dir.regra; return s; }
  /* a hipótese (desde a v2.36): em duas de cada três sessões com previsão, as mesmas direções e, em parte delas, amargor ou secura (semBoca as deixa de fora), o porquê e a hora; nos pares, quando se perguntou por algo que
     ela pode esperar. As que esperam o mesmo costumam ser uma só, com o mesmo nome e a mesma hora, e as provas se somam. Outro sorteio à parte: o resto da sessão continua igual */
  let sem11 = 606; const r11 = () => (sem11 = (sem11 * 1103515245 + 12345) % 2147483648) / 2147483648, ESP = C.ESPERA ? C.ESPERA.map(x => x.k) : [];
  function hip(s, semBoca) { const [a, b, c, d, e] = [r11(), r11(), r11(), r11(), r11()], al = s.dir && ESP.includes(s.par.alvo.eixo) ? { [s.par.alvo.eixo]: s.par.alvo.dir } : null, base = s.dir ? al : s.par.previsto; if (!base || a < 1 / 3) return s;
    const mais = b < 0.1 ? { amargor: 'igual' } : base.docura === 'mais' ? { amargor: 'menos' } : base.finalizacao ? { secura: 'menos' } : {}, espera = Object.assign({}, base, semBoca ? {} : Object.fromEntries(Object.entries(mais).filter(x => !base[x[0]]))), nome = 'hip ' + ESP.filter(k => espera[k]).map(k => k + '=' + espera[k]).join(' ');
    s.par.hipotese = { id: c < 0.75 ? nome : nome + ' ' + Math.floor(d * 1e6), em: Date.UTC(2026, 9, 20, 12), txt: ['', 'menos calor no fim "limpa" o retrogosto', 'se vier, repito;\nse não, volto <b>2 mbar</b> & espero'][Math.floor(e * 3)], espera }; return s; }
  /* a prova guiada (desde a v2.37), em três de cada quatro fichas: o que se cheirou antes de provar, a hora do primeiro gole e as de voltar à xícara, quase fria, a que se provou e nada veio, a prova aberta antes da
     hora, a sessão sem relógio e, sozinho, o que se escreveu no fundo das xícaras e o que se leu nele. As outras continuam como as de antes. Outro sorteio à parte */
  let sem12 = 1212; const r12 = () => (sem12 = (sem12 * 1103515245 + 12345) % 2147483648) / 2147483648, um12 = a => a[Math.floor(r12() * a.length)], CHEIRO = ['', '', 'nozes', 'grama cortada', 'pão "quente", manteiga', 'flor\nbranca', '<i>cacau</i> & mel'];
  function guiada(s) { if (!s.desc.fichas.length) return s; const T = Date.UTC(2026, 10, 1, 11), d1 = v => Math.round(v * 10) / 10; if (r12() < 0.15) s.semRelogio = true;
    s.desc.fichas.forEach((f, i) => { if (r12() < 0.25) return; const a = {};
      [0, 1].forEach(p => { const o = {}; ['seco', 'crosta', 'quebra', 'nariz'].forEach(k => { const x = um12(CHEIRO); if (x) o[k] = x; }); if (Object.keys(o).length) a[p] = o; }); if (Object.keys(a).length) f.aromas = a;
      f.provaEm = T + i * 6e4; if (s.semRelogio) { delete f.minInicio; delete f.minFim; } else { if (r12() < 0.2) { f.liberada = 5.5; f.minInicio = 5.7; } if (r12() < 0.6) f.minMorna = d1(f.minInicio + 6 + r12() * 6); }
      if (r12() < 0.4) { f.fria = { 0: um12(LIVRE), 1: um12(LIVRE) }; if (!s.semRelogio) f.minFria = d1(26 + r12() * 12); }
      const nada = [0, 1].filter(p => !f.livre[p].trim() && r12() < 0.7); if (nada.length) f.semImpressao = nada; });
    /* cada ficha com o seu par na mesa, para cada uma ter a própria leitura do fundo */
    if (s.modo === 'solo' && r12() < 0.7) { s.desc.sorteios = s.desc.fichas.map((f, i) => { const t = T + i * 6e4, so = { t, alocacao: ['A', 'B'], aguaEm: t + 1e4, marcas: i % 2 ? { A: '0742', B: 'k-583 "z"' } : { A: 'OCR 801', B: 'OCR 802' }, lido: { esq: f.semLado ? null : f.alocacao[0], em: t + 3e4, como: f.semLado ? 'indeterminada' : 'fundo' } }; f.criadaEm = t + 5e3; if (r12() < 0.3) so.acerto = um12([90, -30, 270]); return so; }); }
    return s; }
  /* as horas da bancada (desde a v2.38), em três de cada quatro sessões só de ficha: a água de cada par, o primeiro gole (onde a ficha o guarda), quando cada tela apareceu, a trava e a revelação, com demoras
     variadas. Às vezes falta a água ou faltam as telas; e uma em cada três teve uma pausa, a não ser com semPausa. Outro sorteio à parte */
  let sem13 = 38, comHora = 0; const r13 = () => (sem13 = (sem13 * 1103515245 + 12345) % 2147483648) / 2147483648;
  function horas(s, semPausa) { const F = s.desc.fichas, so = s.desc.sorteios || []; if (s.modulos.tri || !F.length || r13() < 0.25) return s; let t = s.criadaEm; const mais = (a, b) => t += Math.round((a + r13() * (b - a)) * 6e4);
    F.forEach((f, i) => { const p = so[i], novo = !!p || !i, seca = s.semRelogio || r13() < 0.15; if (p) p.t = mais(0.1, 0.5); f.criadaEm = mais(0.05, 0.3);
      if (novo) { mais(3, 10); if (p) { if (seca) delete p.aguaEm; else p.aguaEm = t; } else if (!seca) s.desc.aguaEm = t; }
      mais(novo ? 7.6 : 0.5, novo ? 12 : 3); if (f.provaEm) f.provaEm = t;
      if (f.provaEm && r13() < 0.8) f.telas = [0, 1, 2].concat(r13() < 0.3 ? [1, 2] : [], 3, 4).map(k => [k, mais(0.3, 3)]); else mais(4, 12);
      f.travadaEm = mais(0.1, 1.5); if (p && p.lido) p.lido.em = mais(0.1, 0.6); });
    s.desc.reveladaEm = mais(0.2, 3); if (comHora++ % 3 === 0 && !semPausa) s.pausa = { min: 1 + Math.floor(r13() * 9), onde: ['provar', 'montar', 'esperar', 'revelar'][comHora % 4] }; return s; }
  return { sessao, ficha, alog, copia, zeros, guia, tracos, fins, pares, notas, gosto, hip, guiada, horas };
}
/* v2.37: depois de revelar, a frase diz o código da torra, e não a letra. Contra uma versão de antes, o código vira a letra dele (OCR 801 é A; OCR 802, B) e cada frase nova volta a ser a
   de antes, pela lista de frases_v37.json, que o rodar.py também usa: uma frase que trocasse as torras continua aparecendo como diferença. Entre versões de depois, nada se troca */
const FRASES = JSON.parse(fs.readFileSync(path.join(__dirname, 'frases_v37.json'), 'utf8')).flatMap(([de, para, vezes]) => Array(vezes || 1).fill([new RegExp(de, 'g'), para]));
const comLetras = arq => { const v = /name="ocr-build" content="v(\d+)\.(\d+)/.exec(fs.readFileSync(arq, 'utf8')), antes = v && (Number(v[1]) < 2 || (Number(v[1]) === 2 && Number(v[2]) < 37));
  return x => !antes ? x : JSON.parse(FRASES.reduce((t, [de, para]) => t.replace(de, para), JSON.stringify(x).replace(/OCR 801/g, 'A').replace(/OCR 802/g, 'B'))); };
module.exports = { carrega, trecho, gerador, comLetras };
/* node testes/app.js <index.html> <pasta dos .alog> <n> [pares] [sem-zeros] [sem-guia] [sem-tracos] [sem-notas] [sem-gosto] [sem-boca] [sem-momentos] [sem-pausa]: um store com n sessões reveladas, para abrir no navegador; com pares, só provas em pares, duas em cada três com nota nas xícaras (sem-notas tira) e uma em cada quatro perguntando a preferência (sem-gosto tira).
   Uma em cada três tem "não percebido". sem-zeros é para comparar com versões até a v2.29, em que ele ficava fora da média e do Δ; sem-guia, até a v2.30, que não
   conhecia o que o guia sensorial grava; sem-tracos, até a v2.32, que não conhecia as características nem o começo e o fim do retrogosto; sem-boca, até a v2.35, em que não se
   esperava nada de amargor nem de secura; sem-momentos, até a v2.36, que não guardava o que se cheirou, a hora do primeiro gole nem o que se leu no fundo das xícaras; sem-pausa, até a v2.37, que não sabia de pausa */
if (require.main === module) {
  const [, , arq, logs, n, ...sem] = process.argv, app = carrega(arq), G = gerador(app, logs, 777), t0 = Date.UTC(2026, 10, 1, 12);
  if (sem.includes('pares')) { process.stdout.write(JSON.stringify({ schema: 3, sessoes: Array.from({ length: Number(n) }, (_, i) => Object.assign((s => { if (!sem.includes('sem-notas')) G.notas(s); return G.hip(sem.includes('sem-gosto') ? s : G.gosto(s), sem.includes('sem-boca')); })(G.pares()), { id: 'par' + String(i).padStart(3, '0'), criadaEm: t0 + i * 36e5, atualizadaEm: t0 + i * 36e5 + 18e5 })) })); process.exit(0); }
  const sessoes = Array.from({ length: Number(n) }, (_, i) => Object.assign(G.sessao(), { id: 'ger' + String(i).padStart(3, '0'), criadaEm: t0 + i * 36e5, atualizadaEm: t0 + i * 36e5 + 18e5 }));
  if (!sem.includes('sem-guia')) sessoes.forEach(s => G.guia(s));
  if (!sem.includes('sem-guia') && !sem.includes('sem-tracos')) sessoes.forEach(s => { G.tracos(s); G.fins(s); });
  sessoes.forEach(s => G.hip(s, sem.includes('sem-boca')));
  if (!sem.includes('sem-momentos')) sessoes.forEach(s => G.guiada(s));
  if (!sem.includes('sem-zeros')) sessoes.forEach((s, i) => { if (i % 3 === 0) G.zeros(s); });
  sessoes.forEach((s, i) => { const fim = s.criadaEm + (12 + i * 7 % 45) * 6e4; if (s.modulos.tri) s.tri.reveladoEm = fim; s.desc.reveladaEm = fim; G.horas(s, sem.includes('sem-pausa')); });   /* o tempo de bancada, que o relatório e o Histórico mostram */
  process.stdout.write(JSON.stringify({ schema: 3, sessoes }));
}

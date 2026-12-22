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
    s.preparo.destoou = rnd() < 0.12;
    if (rnd() < 0.3) s.adocao = { controle: 'OCR 802', em: Date.UTC(2026, 11, 1, 12) };
    const par = pick([null, null, [349, 350], [342, 343], [344, 345], [359, 360]]);
    if (par) { s.torra.A.importado = alog(par[0]); s.torra.B.importado = alog(par[1]); }
    return copia(s);
  }
  return { sessao, ficha, alog, copia };
}
module.exports = { carrega, trecho, gerador };
/* node testes/app.js <index.html> <pasta dos .alog> <n>: um store com n sessões reveladas, para abrir no navegador */
if (require.main === module) {
  const [, , arq, logs, n] = process.argv, app = carrega(arq), G = gerador(app, logs, 777), t0 = Date.UTC(2026, 10, 1, 12);
  const sessoes = Array.from({ length: Number(n) }, (_, i) => Object.assign(G.sessao(), { id: 'ger' + String(i).padStart(3, '0'), criadaEm: t0 + i * 36e5, atualizadaEm: t0 + i * 36e5 + 18e5 }));
  process.stdout.write(JSON.stringify({ schema: 3, sessoes }));
}

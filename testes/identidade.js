/* node testes/identidade.js index.html
   Que torra estava em cada xícara (desde a v2.37): o que se escreve no fundo, o que se recusa, e a única função que liga posição na mesa a torra.
   Um lado trocado aqui inverte a sessão inteira e leva à batelada errada; por isso a conta das médias é refeita à parte, nos dois cenários. */
const fs = require('fs'), { carrega } = require('./app.js'), arq = process.argv[2] || 'index.html', app = carrega(arq), C = app.OCR, AN = app.OCRAN;
let ruins = 0; const ok = (nome, cond, extra) => { if (!cond) ruins++; console.log((cond ? 'ok     ' : 'FALHA  ') + nome + (cond ? '' : ' · ' + JSON.stringify(extra === undefined ? '' : extra).slice(0, 400))); };
if (!C.identifica) { ok('o núcleo sabe dizer que torra estava em cada xícara (C.identifica)', false, 'função ausente: ' + arq); process.exit(1); }
const par = (a, b) => ({ A: { ocr: a }, B: { ocr: b } }), copia = x => JSON.parse(JSON.stringify(x)), junto = m => m.A + ' × ' + m.B;

/* ---------- o que se escreve no fundo ---------- */
const exatos = [['369', '370'], ['OCR 369', 'OCR 370'], ['0369', '369'], ['007', '7'], ['Lote Ω 7b', 'lote ω 7c'], ['K-12/a', 'K-12/b'], ['★', '●']];
ok('o código vai para o fundo como foi digitado, com zeros, letras e sinais', exatos.every(([a, b]) => junto(C.marcasPadrao(par(a, b))) === a + ' × ' + b), exatos.map(([a, b]) => C.marcasPadrao(par(a, b))));
const iguais = [['OCR 369', 'OCR 369'], ['OCR 370', '370'], ['ocr370', 'OCR 370'], ['B370', '370']].map(([a, b]) => [a, b, C.marcasPadrao(par(a, b))]);
ok('dois códigos que se confundem ganham A e B', iguais.every(([a, b, m]) => m.A === a + ' A' && m.B === b + ' B' && !C.marcaRuim(m, par(a, b))), iguais);
ok('nenhum código digitado pela pessoa sai recusado', exatos.concat([['Arara', 'Catuaí Arara'], ['1', '11'], ['DEMO_A', 'DEMO_B']]).every(([a, b]) => !C.marcaRuim(C.marcasPadrao(par(a, b)), par(a, b))));

/* ---------- a marca escolhida pela pessoa ---------- */
const P = par('OCR 369', 'OCR 370'), ruim = (a, b, p) => { const r = C.marcaRuim({ A: a, B: b }, p || P); return r ? r.L + ' ' + r.por : ''; };
const casos = [['', 'K7', 'A vazia'], ['K7', '  ', 'B vazia'], ['K7', 'k 7', 'B igual'], ['Á1', 'a1', 'B igual'], ['1', '1', 'B igual'], ['OCR 5', '5', 'B igual'], ['A1', '1', 'B parecida'], ['1', 'A1', 'B parecida'],
  ['370', 'K7', 'A outra'], ['OCR 370', 'OCR 369', 'A outra'], ['K7', '369', 'B outra'], ['K7', 'ocr-369', 'B outra']];
casos.forEach(([a, b, quer]) => ok('recusa «' + a + '» × «' + b + '»: ' + quer, ruim(a, b) === quer, ruim(a, b)));
const bons = [['K7', 'M2'], ['1', '2'], ['1', '11'], ['A1', 'B1'], ['0369', '370'], ['742', '583'], ['★', '●'], ['+', '−'], ['OCR 369', 'OCR 370'], ['369', '370'], ['azul', 'vermelha']];
ok('aceita marcas que não se confundem', bons.every(([a, b]) => ruim(a, b) === ''), bons.map(([a, b]) => [a, b, ruim(a, b)]).filter(x => x[2]));
ok('o motivo da recusa vem escrito', casos.every(([a, b]) => { const r = C.marcaRuim({ A: a, B: b }, P); return r && typeof r.txt === 'string' && r.txt.length > 15 && r.txt.length < 140; }));
const gira = [['966', '996'], ['6', '9'], ['OCR 669', 'OCR 699'], ['106', '901']], naoGira = [['369', '370'], ['1', '2'], ['12', '21'], ['609', '606'], ['A6', 'B9'], ['8', '0']];
ok('avisa quando uma marca lida de cabeça para baixo vira a outra, sem impedir', gira.every(([a, b]) => C.marcaGira({ A: a, B: b }) && !C.marcaRuim({ A: a, B: b }, P)) && !naoGira.some(([a, b]) => C.marcaGira({ A: a, B: b })), [gira.map(([a, b]) => C.marcaGira({ A: a, B: b })), naoGira.map(([a, b]) => C.marcaGira({ A: a, B: b }))]);

/* ---------- quem estava à esquerda ---------- */
const AX = C.AXES.map(a => a.k);
/* a ficha é da mesa: o que se percebeu na esquerda e na direita. A verdade é a xícara que estava lá */
function ficha(esq, dir, prefPos, t, extra) {
  const e = [esq, dir].map(v => Object.fromEntries(AX.map(k => [k, { estado: 'valor', v }]))), n = { estado: 'nenhum', itens: [] };
  return Object.assign({ avaliador: 'Ana', alocacao: null, ladoPendente: true, livre: { 0: 'gole da esquerda', 1: 'gole da direita' }, esfriar: { 0: '', 1: '' }, eixos: { 0: e[0], 1: e[1] }, descritores: [{ pos: 0, termo: 'Caramelo', familia: 'Doce e caramelo', fase: 'sabor', intensidade: 'média', origem: 'livre' }],
    sinais: { 0: { estado: 'registrado', itens: [{ sinal: 'secura no final', fase: 'finalização', intensidade: 'forte' }] }, 1: copia(n) }, retrogosto: { 0: { tempos: [20], fica: ['secura'] }, 1: { tempos: [9] } }, preferencia: { escolha: String(prefPos), justificativa: 'a da ' + (prefPos ? 'direita' : 'esquerda') }, travada: true, travadaEm: t + 9, criadaEm: t }, extra);
}
function sessao(fichas, sorteios) {
  const s = C.newSession({ A: 'OCR 369', B: 'OCR 370', objetivo: 'Mais doçura', mudancas: ['DROP mais tarde'], avaliadores: ['Ana'], modo: 'solo', tri: false, desc: true });
  s.desc.alocacao = ['A', 'B']; s.desc.sorteios = sorteios || [{ t: 100, alocacao: ['A', 'B'], marcas: { A: 'OCR 369', B: 'OCR 370' } }]; s.desc.fichas = fichas; s.desc.revelada = true; s.status = 'revelada'; return s;
}
for (const [nome, esq] of [['CENÁRIO A: esquerda OCR 369', 'A'], ['CENÁRIO B: esquerda OCR 370', 'B']]) {
  const s = sessao([ficha(8, 3, 0, 200)]), L = esq, M = esq === 'A' ? 'B' : 'A', n = C.identifica(s, s.desc.sorteios[0], esq, 'fundo'), f = s.desc.fichas[0], p = AN.profile(s), pr = AN.prefTally(s), nt = AN.notas(s).find(x => x.nome === 'Caramelo'), rt = AN.retro(s), sg = AN.signals(s), D = AN.decide(s);
  ok(nome + ': a ficha fica com a torra de cada lado', n === 1 && f.alocacao.join() === L + ',' + M && f.ladoPendente === false && s.desc.sorteios[0].lido.esq === esq && s.desc.sorteios[0].lido.como === 'fundo' && s.desc.sorteios[0].lido.em > 0, [n, f.alocacao, s.desc.sorteios[0]]);
  ok(nome + ': notas, preferência, descritor, sinal e retrogosto na torra que estava lá', AX.every(k => p[L][k].mean === 8 && p[M][k].mean === 3 && p.delta[k] === (L === 'B' ? 5 : -5)) && pr[L] === 1 && pr[M] === 0 && nt[L].length === 1 && nt[M].length === 0 && rt[L].seg === 20 && rt[M].seg === 9 && !!sg[L]['secura no final'] && !sg[M]['secura no final'], [p.delta, pr.A, pr.B, rt]);
  ok(nome + ': a decisão favorece a torra escolhida', D.chave.startsWith('obs-' + L), D.chave);
}
{ /* duas pessoas no mesmo par, outra ficha num par que veio antes e uma que ninguém soube identificar */
  const S = [{ t: 100, alocacao: ['A', 'B'], marcas: { A: 'K7', B: 'M2' } }, { t: 500, alocacao: ['A', 'B'], marcas: { A: 'K7', B: 'M2' } }], f = [ficha(8, 3, 0, 200, { alocacao: ['B', 'A'], ladoPendente: false }), ficha(7, 2, 0, 600), ficha(6, 1, 0, 700, { avaliador: 'Bruno' })], s = sessao(f, S);
  ok('cada ficha acha o par que estava na mesa', C.sorteioDe(s, f[0]) === S[0] && C.sorteioDe(s, f[1]) === S[1] && C.sorteioDe(s, f[2]) === S[1] && C.fichasDoPar(s, S[1]).length === 2, S);
  const antes = copia(f[0]); ok('uma resposta vale para todas as fichas do par, e só para elas', C.identifica(s, S[1], 'B', 'fundo') === 2 && f[1].alocacao.join() === 'B,A' && f[2].alocacao.join() === 'B,A' && JSON.stringify(f[0]) === JSON.stringify(antes), f.map(x => x.alocacao));
}
{ const s = sessao([ficha(8, 3, 0, 200, { semLado: true })]), so = s.desc.sorteios[0]; ok('sem identificar, a ficha fica guardada, sem torra inventada e fora da análise', AN.profile(s).nFichas === 0 && s.desc.fichas[0].alocacao === null);
  C.identifica(s, so, 'B', 'depois'); ok('identificada depois, ela entra', AN.profile(s).nFichas === 1 && s.desc.fichas[0].alocacao.join() === 'B,A' && !('semLado' in s.desc.fichas[0]) && so.lido.como === 'depois', s.desc.fichas[0]); }
{ const s = sessao([ficha(8, 3, 0, 200)]), so = s.desc.sorteios[0]; C.identifica(s, so, 'A', 'fundo'); const c = AN.gravarConclusao(s, 'vT', 'revelacao'), ch = c.chave; const ini = so.lido.em; C.identifica(s, so, 'B', 'corrigida'); const n = AN.reverConclusao(s, 'vT'), h = AN.historiaConclusao(n);
  ok('corrigir troca tudo de lado, guarda o que estava e refaz a conclusão', s.desc.fichas[0].alocacao.join() === 'B,A' && so.lido.esq === 'B' && so.lido.de === 'A' && so.lido.como === 'corrigida' && AN.profile(s).delta.docura === 5 && ch.startsWith('obs-A') && n.chave.startsWith('obs-B') && !!n.original, [so.lido, ch, n.chave, ini]);
  ok('e o relatório diz por que a conclusão mudou', !!h && /identificação das xícaras/i.test(h.detalhe), h);
  C.identifica(s, so, null, 'indeterminada'); ok('"Não sei dizer" tira a ficha da análise sem apagar o que se escreveu', AN.profile(s).nFichas === 0 && s.desc.fichas[0].livre[0] === 'gole da esquerda' && s.desc.fichas[0].semLado === true && s.desc.fichas[0].alocacao === null && so.lido.esq === null, [s.desc.fichas[0].alocacao, so.lido]); }
{ const s = sessao([ficha(8, 3, 0, 200)]), so = s.desc.sorteios[0], antes = JSON.stringify(s); const r = ['C', '', undefined, 0, 1, 'a', {}].map(x => C.identifica(s, so, x, 'fundo')); ok('resposta que não é uma das duas torras não grava nada', r.every(x => x === 0) && JSON.stringify(s) === antes, r); }
{ const s = sessao([ficha(8, 3, 0, 200, { travada: false })]); C.identifica(s, s.desc.sorteios[0], 'B', 'fundo'); ok('ficha ainda não travada não recebe lado', s.desc.fichas[0].alocacao === null && s.desc.fichas[0].ladoPendente === true); }
{ /* sessões antigas: sorteio sem marcas, com o fundo 1 e 2 sorteado */
  const s = sessao([ficha(8, 3, 0, 200, { alocacao: ['B', 'A'], ladoPendente: false })], [{ t: 100, alocacao: ['B', 'A'] }]), t = sessao([ficha(8, 3, 0, 200, { alocacao: ['A', 'B'], ladoPendente: false })], [{ t: 100, alocacao: ['A', 'B'] }]), r = sessao([ficha(8, 3, 0, 200, { alocacao: ['B', 'A'], ladoPendente: false })]);
  const rev = sessao([ficha(8, 3, 0, 200, { alocacao: ['B', 'A'] })], [{ t: 100, alocacao: ['B', 'A'] }]); rev.modo = 'revezamento'; delete rev.desc.fichas[0].ladoPendente;
  ok('só pede conferência onde o fundo 1 era a segunda torra: ali, quem escreveu os códigos pode ter respondido trocado', C.paresAConferir(s).length === 1 && C.paresAConferir(t).length === 0 && C.paresAConferir(r).length === 0 && C.paresAConferir(rev).length === 0, [s, t, r, rev].map(x => C.paresAConferir(x).length));
  const f0 = copia(s.desc.fichas[0]); C.identifica(s, s.desc.sorteios[0], 'B', 'conferida'); ok('conferida, não muda nada nela e não pede de novo', JSON.stringify(s.desc.fichas[0]) === JSON.stringify(f0) && C.paresAConferir(s).length === 0 && !s.desc.sorteios[0].lido.de, s.desc.sorteios[0]);
  const v = sessao([ficha(8, 3, 0, 200, { alocacao: ['B', 'A'], ladoPendente: false })], undefined); delete v.desc.sorteios; v.desc.alocacao = ['B', 'A']; ok('sessão ainda mais antiga, sem os sorteios guardados, também se confere', C.paresAConferir(v).length === 1); const so = C.paresAConferir(v)[0]; C.identifica(v, so, 'A', 'corrigida'); ok('e também se corrige', v.desc.fichas[0].alocacao.join() === 'A,B' && C.paresAConferir(v).length === 0, v.desc); }

/* ---------- restauração ---------- */
{ const s = sessao([ficha(8, 3, 0, 200)], [{ t: 100, alocacao: ['A', 'B'], marcas: { A: 'K7', B: 'M2' }, lido: { esq: 'A', em: 5, como: 'fundo' } }, { t: 'x', alocacao: ['A', 'A'], marcas: { A: 5 }, lido: { esq: 'Z' } }, null, { t: 300, alocacao: ['B', 'A'], marcas: { A: '<b>1</b>', B: 'q'.repeat(400) }, lido: 5 }]);
  s.desc.fichas[0].alocacao = ['A', 'A']; const l = C.limpaXicaras(s), S = s.desc.sorteios; ok('no arquivo restaurado, sai o que não se lê e fica o resto', l === true && S.length === 2 && S[0].marcas.A === 'K7' && S[0].lido.esq === 'A' && S[1].t === 300 && !S[1].lido && !(S[1].marcas && S[1].marcas.B.length > 40), S);
  ok('associação impossível numa ficha não entra na análise', s.desc.fichas[0].alocacao === null && AN.profile(s).nFichas === 0, s.desc.fichas[0]);
  const b = sessao([ficha(8, 3, 0, 200)]); C.identifica(b, b.desc.sorteios[0], 'B', 'fundo'); const antes = JSON.stringify(b); ok('uma sessão boa volta igual', C.limpaXicaras(b) === false && JSON.stringify(b) === antes); }

/* ---------- uma fonte só ---------- */
{ const src = [...fs.readFileSync(arq, 'utf8').matchAll(/<script(?:\s[^>]*)?>([\s\S]*?)<\/script>/g)].map(m => m[1]).join('\n'), grava = src.split('\n').filter(l => /(?<!desc|so)\.alocacao = (?!null)/.test(l)).map(l => l.trim().slice(0, 90));
  ok('um lugar só diz que torra estava em cada lado de uma ficha: identifica, no núcleo', grava.length === 1 && /esq === 'A'/.test(grava[0]), grava); }
console.log(ruins ? ruins + ' FALHA(S)' : 'TUDO OK'); process.exit(ruins ? 1 : 0);

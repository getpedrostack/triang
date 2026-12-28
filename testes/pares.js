// Prova em pares (v2.32): a estatística contra uma conta refeita aqui, sem o código do app; o atributo lido do objetivo; o sorteio; a leitura por mesa e por dia; a decisão,
// a confiança e a conclusão gravada; a ET − BT antes do 1º crack. uso: node testes/pares.js <index.html> <pasta dos .alog>
const { carrega, gerador } = require('./app.js');
const [, , arq, logs] = process.argv, app = carrega(arq), C = app.OCR, AN = app.OCRAN, G = gerador(app, logs), copia = x => JSON.parse(JSON.stringify(x));
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra != null ? '\n        ' + extra : '')); } };
const bloco = (nome, f) => { try { f(); } catch (e) { feitos++; falhas++; console.log('FALHA · ' + nome + ' quebrou: ' + e.message); } };

/* ---------- a conta à parte: inteiros exatos para p = 1/2, e o modelo de Thurstone por integração numérica ---------- */
const comb = (n, k) => { let r = 1n; for (let i = 0n; i < BigInt(k); i++) r = r * (BigInt(n) - i) / (i + 1n); return r; };
const caudaMeio = (n, k) => { let t = 0n; for (let j = k; j <= n; j++) t += comb(n, j); return t; };           // P(X ≥ k) = caudaMeio / 2^n
const critico = n => { for (let k = 0; k <= n; k++) if (caudaMeio(n, k) * 20n <= 2n ** BigInt(n)) return k; return n + 1; };
const cauda = (n, k, p) => { let t = 0; for (let j = k; j <= n; j++) t += Number(comb(n, j)) * p ** j * (1 - p) ** (n - j); return t; };
const fi = x => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
const FI = x => { const h = x / 2000; let s = fi(0) + fi(x); for (let i = 1; i < 2000; i++) s += (i % 2 ? 4 : 2) * fi(i * h); return 0.5 + s * h / 3; };   // Simpson de 0 a x
const pcPar = d => FI(d / Math.SQRT2);
const pcTri = d => { const m = 800, h = 8 / m; let s = 0; for (let i = 0; i <= m; i++) { const x = i * h, w = i === 0 || i === m ? 1 : i % 2 ? 4 : 2; s += w * (FI(-x * Math.sqrt(3) + d * Math.sqrt(2 / 3)) + FI(-x * Math.sqrt(3) - d * Math.sqrt(2 / 3))) * fi(x); } return 2 * s * h / 3; };
const perto = (a, b, tol) => Math.abs(a - b) <= (tol || 1e-9);

bloco('limiar', () => { const dif = []; for (let n = 1; n <= 90; n++) if (C.criticalPar(n) !== critico(n)) dif.push(n + ': app ' + C.criticalPar(n) + ', conta ' + critico(n));
  ok('limiar de 1 a 90 pares igual ao da conta exata', !dif.length, dif.slice(0, 4).join(' · '));
  ok('os da nota: 6 em 6, 8 em 9, 10 em 12', C.criticalPar(6) === 6 && C.criticalPar(9) === 8 && C.criticalPar(12) === 10);
  ok('com 4 pares não há como concluir', C.criticalPar(4) === 5 && C.powerPar(4, 0.95) === 0); });
bloco('chance', () => { let pior = 0; for (const n of [6, 9, 12, 15, 18, 24, 27]) for (const pc of [0.6, 0.7602, 0.9496]) pior = Math.max(pior, Math.abs(C.powerPar(n, pc) - cauda(n, critico(n), pc)));
  ok('chance de concluir igual à da conta', pior < 1e-9, pior);
  ok('n sem diferença nenhuma: no máximo 5 %', [6, 9, 12, 18, 24, 27].every(n => C.powerPar(n, 0.5) <= 0.05 && perto(C.powerPar(n, 0.5), Number(caudaMeio(n, critico(n))) / 2 ** n))); });
bloco('diferença fina e clara', () => { const F = C.REGRAS.PAR_FINO, K = C.REGRAS.PAR_CLARO; let lo = 0, hi = 6; for (let i = 0; i < 40; i++) { const m = (lo + hi) / 2; if (pcTri(m) < 2 / 3) lo = m; else hi = m; }
  ok('fina é d′ = 1', perto(F, pcPar(1), 5e-4), F + ' × ' + pcPar(1)); ok('clara é a mesma diferença do plano do triângulo (acerto de 2 em 3)', perto(K, pcPar(lo), 5e-4), K + ' × ' + pcPar(lo) + ' (d′ ' + lo.toFixed(3) + ')'); });
bloco('n para 80 %', () => { const F = C.REGRAS.PAR_FINO, meu = (pc, k) => { for (let n = 6; n <= 90; n++) if (n % k === 0 && cauda(n, critico(n), pc) >= 0.8) return n; return null; };
  for (const k of [3, 6, 9, 12]) ok('primeiro n de ' + k + ' em ' + k + ' com 80 % para a diferença fina', C.nForPar(F, 0.8, k) === meu(F, k), C.nForPar(F, 0.8, k) + ' × ' + meu(F, k));
  ok('24 com uma ou duas pessoas, 27 com três', C.nForPar(F, 0.8, 3) === 24 && C.nForPar(F, 0.8, 6) === 24 && C.nForPar(F, 0.8, 9) === 27); });
bloco('limites', () => { let ex = ''; for (const [n, x] of [[6, 0], [6, 3], [6, 6], [9, 5], [12, 9], [24, 13]]) { const L = C.parBounds(n, x, 0.95);
    if (x > 0 && !perto(cauda(n, x, L.lo), 0.05, 1e-6)) ex = ex || n + '/' + x + ' lo ' + L.lo; if (x < n && !perto(1 - cauda(n, x + 1, L.hi), 0.05, 1e-6)) ex = ex || n + '/' + x + ' hi ' + L.hi;
    if ((x === 0 && L.lo !== 0) || (x === n && L.hi !== 1)) ex = ex || n + '/' + x + ' ponta'; }
  ok('limites de 95 % exatos (Clopper-Pearson, um lado)', !ex, ex); });

/* ---------- o atributo que o objetivo diz ---------- */
bloco('ler o atributo do objetivo', () => { const T = [['Comparação prévia', null], ['', null], ['Melhor para coado V60', null], ['coado menos seco', 'secura menos'], ['mais doce e encorpada', 'docura mais'], ['Mais doçura', 'docura mais'], ['Doçura', 'docura mais'],
    ['qual é mais doce e encorpada', 'docura mais'], ['menos amargo e mais doce', 'amargor menos'], ['sem amargor', 'amargor menos'], ['reduzir a acidez', 'acidez menos'], ['acidez mais baixa', 'acidez menos'], ['Acidez', 'acidez '], ['mais corpo sem perder doçura', 'corpo mais'],
    ['manter a doçura com menos gás', null], ['sem perder doçura, menos adstringência', 'secura menos'], ['Retrogosto mais longo', 'finalizacao mais'], ['final menos seco', 'secura menos'], ['xícara mais limpa', 'limpeza mais'], ['mais complexidade', 'complexidade mais'],
    ['ENCORPADO', 'corpo mais'], ['um café de bom corpo para espresso', 'corpo mais'], ['não tão ácido', 'acidez menos'], ['Segunda-feira', null], ['aumentar a doçura', 'docura mais'], ['docência', null], ['incorporar o lote', null]];
  T.forEach(([t, quer]) => { const r = C.lerAlvo(t), deu = r ? r.eixo + ' ' + r.dir : null; ok('«' + t + '»', deu === quer, 'deu ' + deu + ', esperado ' + quer); }); });
bloco('atributos', () => { const eixos = new Set(C.AXES.map(a => a.k)); ok('os seis eixos da ficha estão na lista, com o mesmo nome', C.AXES.every(a => { const x = C.ALVOS.find(y => y.k === a.k); return x && x.ficha && x.nome === a.name.toLowerCase(); }));
  ok('só os da ficha dizem que são', C.ALVOS.every(x => !!x.ficha === eixos.has(x.k)));
  /* a pergunta é a mesma para "mais" e "menos": quem prova não pode deduzir dela o que se espera de B */
  ok('a pergunta não muda com a direção esperada', C.ALVOS.every(x => C.perguntaPar({ eixo: x.k, dir: 'mais', termo: 'banana' }) === C.perguntaPar({ eixo: x.k, dir: 'menos', termo: 'banana' })));
  ok('toda pergunta termina com interrogação e não cita A nem B', C.ALVOS.every(x => /\?$/.test(C.perguntaPar({ eixo: x.k, dir: 'mais', termo: 'banana' })) && !/\b[AB]\b/.test(C.perguntaPar({ eixo: x.k, dir: 'mais', termo: 'banana' }))));
  ok('atributo livre entra na pergunta', C.perguntaPar({ eixo: 'outro', dir: 'mais', termo: 'caramelo' }) === 'Qual tem mais caramelo?');
  ok('o que é atributo completo', C.alvoOk({ eixo: 'docura', dir: 'mais' }) && !C.alvoOk({ eixo: 'docura', dir: '' }) && !C.alvoOk({ eixo: 'outro', dir: 'mais', termo: '  ' }) && C.alvoOk({ eixo: 'outro', dir: 'menos', termo: 'papel' }) && !C.alvoOk({ eixo: 'nada', dir: 'mais' }) && !C.alvoOk(null) && !C.alvoOk('docura')); });

/* ---------- o plano: uma pessoa por mesa, três pares, uma moeda por par ---------- */
bloco('mesas', () => { const M = C.montaMesas({ n: 12, mode: 'revezamento', tasters: ['Ana', 'Bruno'] });
  ok('12 pares são 4 mesas de 3', M.length === 4 && M.every(m => m.ordem.length === 3 && m.ordem.every(x => x === 0 || x === 1))); ok('as pessoas se revezam, e quem monta não prova', M.map(m => m.quem + '/' + m.prepara).join(' ') === 'Ana/Bruno Bruno/Ana Ana/Bruno Bruno/Ana');
  ok('sozinho, quem monta é quem prova', C.montaMesas({ n: 6, mode: 'solo', tasters: ['Ana'] }).every(m => m.prepara === 'Ana' && m.quem === 'Ana')); ok('preparador dedicado', C.montaMesas({ n: 6, mode: 'dedicado', tasters: ['Ana'], preparer: 'Davi' }).every(m => m.prepara === 'Davi'));
  /* a moeda de cada par é independente: nem metade para cada lado, nem alternada. Com ordem equilibrada, quem reparte as respostas ao meio teria 5 % de alarme falso com 6 pares, e não 1,6 % */
  let esq = 0, iguais = 0, tot = 0, eq = 0; const R = 4000; for (let i = 0; i < R; i++) { const o = C.montaMesas({ n: 6, mode: 'solo', tasters: ['Ana'] }).flatMap(m => m.ordem); o.forEach((x, j) => { tot++; esq += x; if (j) iguais += x === o[j - 1]; }); eq += o.reduce((a, b) => a + b, 0) === 3; }
  ok('cada lado sai em metade dos pares', Math.abs(esq / tot - 0.5) < 0.02, esq / tot); ok('um par não depende do anterior', Math.abs(iguais / (R * 5) - 0.5) < 0.02, iguais / (R * 5)); ok('três e três saem em 20 de 64 sorteios, não sempre', Math.abs(eq / R - 20 / 64) < 0.03, eq / R); });

/* ---------- sessão de pares: ajuda para montar ---------- */
const DIA = Date.UTC(2026, 10, 2, 15);
/* acertos: por mesa, quantos dos três foram para a torra esperada */
function sessao(acertos, o) { o = Object.assign({ modo: 'revezamento', avs: ['Ana', 'Bruno'], dir: 'mais', eixo: 'docura', dias: null }, o); const k = o.modo === 'solo' ? 1 : o.avs.length;
  const s = C.newSession({ A: 'OCR 801', B: 'OCR 802', objetivo: 'Mais doçura', mudancas: ['DROP mais tarde'], avaliadores: o.avs, modo: o.modo, preparador: o.preparador, pares: o.n || acertos.length * 3, alvo: o.prefere ? { eixo: 'outro', dir: 'mais', prefere: o.prefere } : { eixo: o.eixo, dir: o.dir } });
  s.dir.mesas = C.montaMesas({ n: o.n || acertos.length * 3, mode: o.modo, tasters: o.avs, preparer: o.preparador }); const quer = o.dir === 'mais' ? 'B' : 'A', outra = quer === 'A' ? 'B' : 'A';
  acertos.forEach((h, i) => { const m = s.dir.mesas[i], t = DIA + (o.dias ? o.dias[i] : Math.floor(i / k)) * 864e5; m.ini = t; m.aguaEm = t + 6e4; m.fim = t + 15 * 6e4; m.resp = [0, 1, 2].map(j => { const letra = j < h ? quer : outra; return { pos: C.ladoDe(m, j).indexOf(letra), letra, t: t + 6e5, min: 9.5, fora: false }; }); });
  s.status = 'revelada'; s.dir.revelado = true; return s; }
bloco('ler a sessão', () => { const s = sessao([3, 2]), d = C.dirStats(s); ok('5 de 6: não chega', d.n === 6 && d.hits === 5 && d.crit === 6 && d.complete && d.sig === false && !d.contraria && perto(d.p, 7 / 64));
  const m = C.dirStats(sessao([3, 3])); ok('6 de 6: confirma, p = 1/64', m.sig === true && perto(m.p, 1 / 64));
  ok('com "menos", acerto é a torra A ter sido escolhida na pergunta por "mais"', (() => { const x = sessao([3, 3], { dir: 'menos', eixo: 'secura' }); return x.dir.mesas[0].resp[0].letra === 'A' && C.dirStats(x).sig === true; })());
  const c = C.dirStats(sessao([0, 0])); ok('0 de 6: a direção contrária', c.contraria === true && c.sig === false); ok('1 de 6 não é nenhuma das duas', (() => { const x = C.dirStats(sessao([1, 0])); return !x.contraria && !x.sig; })()); });
bloco('série incompleta', () => { const s = sessao([3, 3], { n: 12 }), d = C.dirStats(s); ok('6 de 12 pares: sem p e sem veredito, com o limiar do plano', !d.complete && d.sig === null && d.p === null && d.crit === 10 && d.n === 6 && d.nPlanejado === 12);
  const i = sessao([3, 3]); i.dir.interrompida = true; ok('interrompida nunca é completa', C.dirStats(i).complete === false); });
bloco('por dia', () => { const d = C.dirStats(sessao([3, 3, 1, 3], { avs: ['Ana'], modo: 'solo', n: 12 })); ok('um dia por mesa', d.dias.length === 4 && d.dias.map(x => x.hits + '/' + x.n).join(' ') === '3/3 3/3 1/3 3/3', JSON.stringify(d.dias)); ok('o dia que foi para o outro lado é ressalva', d.exploratory.includes('um dia foi para o outro lado'), d.exploratory.join(', '));
  const j = C.dirStats(sessao([3, 3], { avs: ['Ana'], modo: 'solo', dias: [0, 0] })); ok('duas mesas da mesma pessoa no mesmo dia é ressalva', j.exploratory.includes('mais de uma mesa por pessoa no mesmo dia') && j.dias.length === 1, j.exploratory.join(', '));
  const r = C.dirStats(sessao([3, 3], { dias: [0, 0] })); ok('uma mesa de cada pessoa no mesmo dia não é', !r.exploratory.includes('mais de uma mesa por pessoa no mesmo dia')); });
bloco('invalidar e repor', () => { const s = sessao([3, 0], { n: 6 }), m = s.dir.mesas[1]; m.inval = { motivo: 'xícaras trocadas', t: 1 }; s.dir.mesas.push(C.repoeMesa(s.dir.mesas, 1)); const nova = s.dir.mesas[2];
  ok('a reposição é da mesma pessoa, no fim, com pares novos', nova.quem === m.quem && nova.prepara === m.prepara && nova.repoe === 1 && nova.resp.length === 0 && nova.ordem.length === 3); let d = C.dirStats(s); ok('a mesa invalidada não conta', d.n === 3 && d.hits === 3 && !d.complete && d.invalidadas === 1 && d.exploratory.includes('mesas invalidadas'));
  nova.ini = nova.aguaEm = nova.fim = DIA; nova.resp = [0, 1, 2].map(j => ({ pos: C.ladoDe(nova, j).indexOf('B'), letra: 'B', t: DIA, min: 9, fora: false })); d = C.dirStats(s); ok('com a reposta, a série fecha no n do plano', d.n === 6 && d.complete && d.sig); });
bloco('sozinho', () => { const s = sessao([3, 3], { avs: ['Ana'], modo: 'solo' }); s.dir.mesas[1].resp.forEach(r => { r.letra = null; }); const d = C.dirStats(s); ok('par sem o fundo virado não conta', d.n === 3 && d.semFundo === 3 && !d.complete); const t = C.dirStats(sessao([3, 3], { avs: ['Ana'], modo: 'solo' })); ok('sozinho é ressalva', t.exploratory.includes('modo solo') && t.exploratory.includes('um só avaliador')); });
bloco('sessão nova', () => { const s = C.newSession({ A: '1', B: '2', pares: 9, alvo: { eixo: 'corpo', dir: 'mais' }, avaliadores: ['Ana'], modo: 'solo' }); ok('só o módulo de pares, com a regra travada', s.modulos.dir === true && !s.modulos.tri && !s.modulos.desc && s.dir.nPares === 9 && s.dir.alpha === 0.05 && /1\/2/.test(s.dir.regra) && s.par.alvo.eixo === 'corpo');
  const v = C.newSession({ A: '1', B: '2', tri: false }); ok('as outras não ganham campo novo', !('dir' in v) && !('dir' in v.modulos) && !('alvo' in v.par)); ok('sem pares, a leitura devolve null', C.dirStats(v) === null); });

/* ---------- os planos oferecidos ---------- */
bloco('planos', () => { const P = k => C.planosPar(k).join(' '); ok('uma pessoa: 6, 9, 12 e os 24 de uma diferença fina', P(1) === '6 9 12 24', P(1)); ok('duas: múltiplos de 6', P(2) === '6 12 18 24', P(2)); ok('três: múltiplos de 9, e os 27 já dão 80 %', P(3) === '9 18 27', P(3));
  ok('todo plano é de mesas inteiras e iguais por pessoa', [1, 2, 3, 4, 5].every(k => C.planosPar(k).every(n => n % (3 * k) === 0 && n >= 6))); });

/* ---------- a decisão ---------- */
const DUAS = { avs: ['Ana', 'Bruno'] }, dec = s => AN.decide(s), ramo = s => dec(s).chave;
bloco('decisão: confirmada', () => { const s = sessao([3, 3, 2, 3], DUAS), D = dec(s); ok('código', D.chave === 'dir-B · controle A · variante B · próxima em pares', D.chave);
  ok('diz o atributo, os pares e a torra', /^OCR 802 teve mais doçura em 11 de 12 pares às cegas\./.test(D.partes.acao), D.partes.acao); ok('manda torrar de novo na mesma posição do dia, antes de fixar', /torrar OCR 802 de novo, na mesma posição do dia/.test(D.partes.acao) && /antes de/.test(D.partes.acao), D.partes.acao);
  ok('a próxima batelada repete B em pares', D.proximo.variante === 'OCR 802' && D.proximo.mod === 'dir' && /pares/.test(D.proximo.prova) && !D.proximo.adotavel, JSON.stringify(D.proximo)); ok('mais doce não é melhor: isso fica dito', /não qual agrada mais/.test(D.partes.mais), D.partes.mais);
  ok('síntese com limiar e p', /^Direção confirmada: OCR 802 \(B\) com mais doçura em 11 de 12 pares \(limiar 10, p = 0,003\)/.test(D.sintese), D.sintese); ok('nada de preferência, que ninguém perguntou', !/prefer/i.test(D.sintese), D.sintese); });
bloco('decisão: com "menos"', () => { const D = dec(sessao([3, 3], { dir: 'menos', eixo: 'secura' })); ok('fala de B, e não da resposta', /^OCR 802 teve menos secura em 6 de 6 pares/.test(D.partes.acao), D.partes.acao); });
bloco('decisão: não confirmada', () => { const D = dec(sessao([2, 2], DUAS)); ok('código', D.chave === 'dir-nula · controle A · variante livre · próxima A/B', D.chave); ok('mantém o controle e não diz que são iguais', /^Manter o controle \(OCR 801\)/.test(D.partes.forte) && /4 de 6 pares, e o plano pedia 6/.test(D.decisao) && /não mostra que são iguais/.test(D.decisao), D.decisao);
  ok('diz quanto custa procurar uma diferença fina, e que não se somam pares', /24 pares/.test(D.partes.mais) && /somar/.test(D.partes.mais), D.partes.mais); });
bloco('decisão: ao contrário', () => { const D = dec(sessao([0, 0], DUAS)); ok('código', D.chave === 'dir-contraria · controle A · variante livre · próxima A/B', D.chave); ok('diz o contrário do esperado, falando de B', /menos doçura em 6 de 6 pares/.test(D.decisao) && /^Manter o controle/.test(D.partes.forte), D.decisao); ok('o plano só testava a outra direção', /só a direção esperada/.test(D.decisao), D.decisao); });
bloco('decisão: a mesma ordem de sempre', () => { ok('incompleta', /^incompleta · .*próxima em pares/.test(ramo(sessao([3, 3], { n: 12 }))), ramo(sessao([3, 3], { n: 12 }))); ok('incompleta não fala em tríades nem rodadas', !/tríade|rodada/.test(dec(sessao([3, 3], { n: 12 })).decisao + dec(sessao([3, 3], { n: 12 })).sintese));
  const p = sessao([3, 3]); p.preparo.destoou = true; ok('preparo destoou', /^preparo/.test(ramo(p))); const m = sessao([3, 3]); m.par.mudancas = ['gás', 'drop']; ok('duas mudanças: isolar', /^isolar/.test(ramo(m)) && dec(m).proximo.variante === ''); });

/* ---------- a confiança ---------- */
const conf = s => AN.confianca(s);
bloco('confiança', () => { const s = conf(sessao([3, 3, 3, 3], Object.assign({ n: 12 }, DUAS))); ok('duas pessoas, sem ressalva: sustentada', s.nivel === 'sustentada' && s.tipo === 'Direção confirmada' && /não para um painel/.test(s.porque), JSON.stringify(s));
  const u = conf(sessao([3, 3, 3], { avs: ['Ana'], modo: 'solo' })); ok('uma pessoa só: no máximo indicativa', u.nivel === 'indicativa' && /modo solo/.test(u.porque) && /um só avaliador/.test(u.porque), JSON.stringify(u));
  const o = conf(sessao([3, 3, 3, 3, 1, 3], Object.assign({ n: 18 }, DUAS))); ok('um dia para o outro lado não aparece quando a soma do dia não foi', o.nivel === 'sustentada', JSON.stringify(o));
  const w = conf(sessao([3, 3, 3, 3, 1, 1, 3, 3], Object.assign({ n: 24 }, DUAS))); ok('um dia foi para o outro lado: indicativa', w.nivel === 'indicativa' && /um dia foi para o outro lado/.test(w.porque), JSON.stringify(w));
  const l = conf(sessao([2, 2], DUAS)); ok('nulo curto: limitada, com até quanto B ainda venceria', l.nivel === 'limitada' && l.tipo === 'Inconclusivo' && /até \d+ %/.test(l.porque), JSON.stringify(l));
  const g = conf(sessao([1, 1, 2, 1, 1, 1, 2, 1, 1], { avs: ['Ana', 'Bruno', 'Carla'], n: 27 })); ok('nulo longo: vira limite, não "limitada"', g.nivel !== 'limitada' && g.tipo === 'Inconclusivo' && /no máximo \d+ %/.test(g.porque), JSON.stringify(g));
  const c = conf(sessao([0, 0], DUAS)); ok('ao contrário: indicativa, e não uma conclusão travada', c.nivel === 'indicativa' && c.tipo === 'Direção contrária', JSON.stringify(c));
  const i = conf(sessao([3], Object.assign({ n: 6 }, DUAS))); ok('incompleta: sem conclusão', i.nivel === 'sem-conclusao' && i.tipo === 'Sem conclusão' && /3 de 6 pares/.test(i.porque), JSON.stringify(i));
  const p = sessao([3, 3]); p.preparo.destoou = true; ok('preparo destoou: sem conclusão', conf(p).nivel === 'sem-conclusao'); });

/* ---------- a conclusão gravada ---------- */
bloco('conclusão gravada', () => { const s = sessao([3, 3], DUAS); AN.gravarConclusao(s, 'v2.32', 'revelacao'); const foto = JSON.stringify(s), l = copia(s); AN.reverConclusao(l, 'v9.9'); ok('reabrir não muda nada', JSON.stringify(l) === foto && !AN.conclusaoVigente(l).outra);
  s.preparo.destoou = true; AN.reverConclusao(s, 'v2.32'); ok('o preparo marcado depois refaz a conclusão', /^preparo/.test(s.conclusao.chave) && AN.historiaConclusao(s.conclusao) != null);
  const t = sessao([3, 3], DUAS); AN.gravarConclusao(t, 'v2.32', 'revelacao'); const antes = t.conclusao.entradas; t.dir.mesas[0].resp[0].letra = 'A'; ok('uma resposta diferente muda a impressão', (AN.gravarConclusao(t, 'v2.32', 'dados'), t.conclusao.entradas) !== antes);
  const v = sessao([3, 3], DUAS); AN.gravarConclusao(v, 'v2.32', 'revelacao'); const a = v.conclusao.entradas; v.par.alvo = { eixo: 'corpo', dir: 'mais' }; ok('outro atributo muda a impressão', (AN.gravarConclusao(v, 'v2.32', 'dados'), v.conclusao.entradas) !== a); });

/* ---------- a sessão A/B de teste ---------- */
const base = [6, 5, 6, 5, 6, 5], maisDoce = [6, 7, 6, 5, 6, 5];
const ab = (alvo, fichas, o) => { const s = C.newSession(Object.assign({ A: 'OCR 801', B: 'OCR 802', objetivo: 'Comparação prévia', mudancas: ['DROP mais tarde'], avaliadores: ['Ana'], modo: 'solo', n: 6, tri: false, desc: true, alvo }, o)); s.status = 'revelada'; s.desc.revelada = true; s.desc.fichas = fichas || [G.ficha('Ana', ['A', 'B'], base, maisDoce, 'B')]; return s; };

/* ---------- a preferência (v2.33): um julgamento, não um atributo. Vale para os dois lados, e a conta tem duas caudas ---------- */
const crit2 = n => { for (let k = 0; k <= n; k++) if (caudaMeio(n, k) * 40n <= 2n ** BigInt(n)) return k; return n + 1; };
const GOSTA = { eixo: 'outro', dir: 'mais', prefere: 'coado' }, GO = o => Object.assign({ prefere: 'coado' }, DUAS, o);
bloco('preferência: a pergunta', () => { const P = p => C.perguntaPar({ eixo: 'outro', dir: 'mais', prefere: p }); ok('para que uso', P('geral') === 'Qual você prefere?' && P('coado') === 'Qual você prefere para coado?' && P('espresso') === 'Qual você prefere para espresso?', [P('geral'), P('coado'), P('espresso')]);
  ok('fica gravada de um jeito que a versão anterior sabe ler', JSON.stringify(C.limpaAlvo(GOSTA)) === JSON.stringify({ eixo: 'outro', dir: 'mais', termo: 'preferência para coado', prefere: 'coado' }), JSON.stringify(C.limpaAlvo(GOSTA)));
  ok('de um arquivo, só os usos que existem', ['constructor', '', 'x', 5, null, {}].every(x => { const l = C.limpaAlvo({ eixo: 'outro', dir: 'mais', termo: 'banana', prefere: x }); return l && !('prefere' in l) && l.termo === 'banana'; }) && C.limpaAlvo({ eixo: 'outro', dir: 'mais', prefere: 'constructor' }) === null);
  ok('cada pergunta é de um tipo', C.ALVOS.filter(x => x.tipo === 'qualidade').map(x => x.k).join() === 'limpeza,complexidade' && C.ALVOS.filter(x => x.tipo !== 'qualidade').every(x => x.tipo === 'intensidade') && C.alvoDe(GOSTA).tipo === 'gosto');
  const L = t => (C.lerPrefere(t) || {}).prefere || null; ok('lida do objetivo, com o uso', L('Qual prefiro para espresso?') === 'espresso' && L('A preferida no coado') === 'coado' && L('preferência') === 'geral' && L('coado ou espresso, qual eu prefiro') === 'geral' && L('Mais doçura') === null && L('') === null, ['Qual prefiro para espresso?', 'A preferida no coado', 'preferência', 'Mais doçura'].map(L).join()); });
bloco('preferência: duas caudas', () => { const dif = []; for (let n = 1; n <= 90; n++) if (C.criticalPar(n, 0.025) !== crit2(n)) dif.push(n); ok('limiar de 1 a 90 pares igual ao da conta exata', !dif.length, dif.slice(0, 5).join()); ok('nos planos curtos é o mesmo de um atributo; com 18 e 24 pede um a mais', [6, 9, 12, 18, 24].map(n => crit2(n) - critico(n)).join() === '0,0,0,1,1');
  let ex = ''; for (const [a, b] of [[3, 3], [0, 0], [3, 2], [2, 1], [0, 1]]) { const s = sessao([a, b], GO()), d = C.dirStats(s), h = a + b, m = Math.max(h, 6 - h), p = Math.min(1, 2 * Number(caudaMeio(6, m)) / 64); if (!perto(d.p, p) || d.crit !== crit2(6) || d.sig !== (h >= crit2(6)) || d.contraria !== (6 - h >= crit2(6))) ex = ex || h + ': p ' + d.p + ' × ' + p;
    if (h && !perto(cauda(6, h, d.lim.lo), 0.025, 1e-6)) ex = ex || h + ' lo ' + d.lim.lo; if (h < 6 && !perto(1 - cauda(6, h + 1, d.lim.hi), 0.025, 1e-6)) ex = ex || h + ' hi ' + d.lim.hi; } ok('p e limites de 95 %, dos dois lados', !ex, ex);
  const g = sessao([3, 3, 3, 3, 1, 0], GO({ n: 18 })), h = C.dirStats(g); ok('13 de 18 confirma um atributo, e não uma preferência', h.hits === 13 && h.crit === 14 && h.sig === false && C.dirStats(sessao([3, 3, 3, 3, 1, 0], Object.assign({ n: 18 }, DUAS))).sig === true, JSON.stringify([h.hits, h.crit]));
  const meu = k => { for (let n = 6; n <= 90; n++) if (n % k === 0 && cauda(n, crit2(n), C.REGRAS.PAR_FINO) >= 0.8) return n; }; ok('o plano de 80 % sai da conta de duas caudas', C.nForPar(C.REGRAS.PAR_FINO, 0.8, 3, 0, 0.025) === meu(3) && C.planosPar(1, 0.025).join(' ') === '6 9 12 ' + meu(3) && C.planosPar(1).join(' ') === '6 9 12 24', C.planosPar(1, 0.025).join(' ') + ' × ' + meu(3)); ok('a regra travada diz isso', /duas caudas/.test(g.dir.regra), g.dir.regra); });
bloco('preferência: a decisão', () => { const b = dec(sessao([3, 3], GO())), a = dec(sessao([0, 0], GO())), n = dec(sessao([2, 2], GO())), T = D => [D.sintese, D.decisao, D.partes.mais, D.passos.filter(x => x.aplica).map(x => x.texto).join(' '), D.proximo.criterio].join(' | ');
  ok('B preferida: torrar de novo e repetir', /^dir-B · controle A · variante B · próxima em pares/.test(b.chave) && /^OCR 802 teve a preferência para coado em 6 de 6 pares às cegas\./.test(b.partes.acao) && /torrar OCR 802 de novo/.test(b.partes.acao), b.partes.acao); ok('diz que não se sabe por quê', /não por quê/.test(b.partes.mais) && /A\/B/.test(b.partes.mais), b.partes.mais);
  ok('A preferida: é conclusão do plano, e fala de A', /^dir-contraria/.test(a.chave) && /OCR 801 teve a preferência para coado em 6 de 6 pares/.test(a.decisao) && !/contrário|só a direção/.test(T(a)), T(a)); ok('nenhuma: falta de prova, não empate', /^dir-nula/.test(n.chave) && /4 de 6 pares, e o plano pedia 6/.test(n.decisao) && /tanto faz/.test(n.decisao), T(n));
  ok('nunca se fala em direção, em "mais preferência" nem em "menos"', ![a, b, n].some(D => /dire[cç]|mais preferência|menos preferência|torra esperada/i.test(T(D))), [a, b, n].map(T).find(x => /dire[cç]|mais preferência|menos preferência|torra esperada/i.test(x))); });
bloco('preferência: a confiança', () => { const N = (h, o) => conf(sessao(h, GO(o))), b = N([3, 3, 3, 3], { n: 12 }), a = N([0, 0, 0, 0], { n: 12 }), n = N([2, 2]), u = N([3, 3], { avs: ['Ana'], modo: 'solo' }); ok('os dois lados valem o mesmo', b.nivel === 'sustentada' && a.nivel === 'sustentada' && a.tipo === 'Preferência confirmada' && b.tipo === a.tipo, JSON.stringify([a, b]));
  ok('nulo curto: limitada', n.nivel === 'limitada' && !/direção/i.test(n.porque), JSON.stringify(n)); ok('uma pessoa: seis respostas dela não são seis pessoas', u.nivel === 'indicativa' && /um só avaliador/.test(u.porque) && /este avaliador, não para um painel/.test(u.porque), JSON.stringify(u)); });
bloco('o nulo diz o tamanho do que ainda cabe', () => { const N = (h, o) => conf(sessao(h, o)).porque, F = /cabe aí uma (diferença fina|preferência fraca)/, K = /cabe aí até uma (diferença clara|preferência forte)/;
  ok('5 de 6: 99 % ainda cabe, e isso é mais do que uma diferença fina', C.dirStats(sessao([3, 2])).lim.hi >= C.REGRAS.PAR_CLARO && K.test(N([3, 2])) && !F.test(N([3, 2])), N([3, 2])); ok('3 de 6: só a fina', C.dirStats(sessao([2, 1])).lim.hi < C.REGRAS.PAR_CLARO && F.test(N([2, 1])) && !K.test(N([2, 1])), N([2, 1]));
  ok('na preferência também: 4 de 6 deixa caber uma forte, 10 de 18 só uma fraca', K.test(N([2, 2], GO())) && F.test(N([2, 2, 2, 2, 1, 1], GO({ n: 18 }))), N([2, 2], GO()) + ' | ' + N([2, 2, 2, 2, 1, 1], GO({ n: 18 }))); });
bloco('preferência: oferecida depois da A/B', () => { const P = s => JSON.stringify(AN.paraPreferir(s)), igual = [G.ficha('Ana', ['A', 'B'], base, base, 'B')]; ok('B escolhida sem diferença na ficha', P(ab(null, igual)) === JSON.stringify(C.limpaAlvo({ eixo: 'outro', dir: 'mais', prefere: 'geral' })) && P(ab(null, igual, { objetivo: 'coado menos seco' })).includes('"coado"'), P(ab(null, igual)));
  ok('A escolhida, preparo destoado ou duas mudanças: não', P(ab(null, [G.ficha('Ana', ['A', 'B'], base, base, 'A')])) === 'null' && P(ab(null, igual, { mudancas: ['gás', 'drop'] })) === 'null' && (() => { const s = ab(null, igual); s.preparo.destoou = true; return P(s) === 'null'; })()); });

/* ---------- a comparação A/B com atributo ---------- */
bloco('A/B com atributo', () => { const sem = dec(ab(null)), com = dec(ab({ eixo: 'docura', dir: 'mais' })); ok('o ramo, o controle e a próxima prova não mudam', sem.chave === com.chave && sem.complementos === com.complementos, sem.chave + ' × ' + com.chave); ok('sem atributo, o texto é o de sempre', /triângulo curto/.test(sem.partes.mais) && !/pares/.test(sem.decisao));
  ok('com atributo, sugere os pares no lugar do triângulo', /prova em pares/.test(com.partes.mais) && /mais doçura/.test(com.partes.mais) && !/triângulo/.test(com.partes.mais), com.partes.mais); });
bloco('A/B em que a ficha contraria o atributo', () => { const c = dec(ab({ eixo: 'docura', dir: 'menos' })); ok('B escolhido com o contrário do que o objetivo pede: não manda confirmar em pares, e diz o que houve', !/prova em pares/.test(c.partes.mais) && /menos doçura/.test(c.partes.mais) && /contrário/.test(c.partes.mais) && /\+2/.test(c.partes.mais), c.partes.mais);
  ok('nem na próxima prova', !/pares/.test(c.proximo.prova), c.proximo.prova); });
bloco('confirmar em pares', () => { const j = x => JSON.stringify(x), P = AN.paraPares; ok('o atributo do plano', j(P(ab({ eixo: 'corpo', dir: 'mais' }))) === j({ eixo: 'corpo', dir: 'mais' })); ok('sem ele, o que a ficha mostrou na torra escolhida', j(P(ab(null))) === j({ eixo: 'docura', dir: 'mais' }), j(P(ab(null))));
  ok('o objetivo diz antes da ficha', j(P(ab(null, null, { objetivo: 'coado menos seco' }))) === j({ eixo: 'secura', dir: 'menos' })); ok('a ficha mostrou o contrário: não oferece', P(ab({ eixo: 'docura', dir: 'menos' })) === null); ok('A foi a escolhida: não oferece', P(ab({ eixo: 'docura', dir: 'mais' }, [G.ficha('Ana', ['A', 'B'], base, maisDoce, 'A')])) === null);
  ok('nada mudou na ficha e nada foi pedido: não oferece', P(ab(null, [G.ficha('Ana', ['A', 'B'], base, base, 'B')])) === null); ok('duas mudanças: primeiro isolar', P(ab({ eixo: 'docura', dir: 'mais' }, null, { mudancas: ['gás', 'drop'] })) === null); ok('sessão de pares não oferece a si mesma', P(sessao([3, 3])) === null); });
bloco('o que o objetivo pedia', () => { const O = AN.oAlvo; ok('na direção', O(ab({ eixo: 'docura', dir: 'mais' })).st === 'confirma'); ok('contra', O(ab({ eixo: 'docura', dir: 'menos' })).st === 'contraria'); ok('não apareceu', O(ab({ eixo: 'corpo', dir: 'mais' })).st === 'nao-apareceu'); ok('a ficha não mede', O(ab({ eixo: 'secura', dir: 'menos' })).st === 'nao-mede'); ok('sem atributo', O(ab(null)) === null); });

/* ---------- a série de pares que vem de um arquivo ---------- */
bloco('série restaurada', () => { const D = () => copia(sessao([3, 2], DUAS).dir), O = C.dirOk, com = f => { const d = D(); f(d); return O(d); }; ok('uma série feita no app é aceita', O(D())); let r = 0; for (let i = 0; i < 200; i++) if (!O(copia(G.pares().dir))) r++; ok('200 sorteadas também', !r, r + ' recusadas');
  const RUINS = { 'sem mesas': d => { delete d.mesas; }, 'mesa que não é mesa': d => { d.mesas[0] = null; }, 'ordem com outro número': d => { d.mesas[0].ordem[1] = 2; }, 'ordem com dois pares': d => { d.mesas[0].ordem.pop(); }, 'quatro respostas': d => { d.mesas[0].resp.push(d.mesas[0].resp[0]); }, 'letra C': d => { d.mesas[0].resp[0].letra = 'C'; },
    'lado 2': d => { d.mesas[0].resp[0].pos = 2; }, 'hora em texto': d => { d.mesas[0].fim = 'ontem'; }, 'plano de 5 pares': d => { d.nPares = 5; }, 'menos mesas do que o plano pede': d => { d.nPares = 9; }, 'sem lista de desvios': d => { d.desvios = null; }, 'etapa numa mesa que não existe': d => { d.etapa = { mesa: 7, fase: 'prova' }; }, 'fase desconhecida': d => { d.etapa = { mesa: 0, fase: 'xis' }; }, 'mesa sem quem provou': d => { d.mesas[1].quem = 3; } };
  for (const [nome, f] of Object.entries(RUINS)) ok('recusa: ' + nome, com(f) === false); ok('recusa o que nem objeto é', !O(null) && !O([]) && !O('x')); });

/* ---------- a ET − BT antes do 1º crack, contra a conta feita à parte em Python ---------- */
bloco('ET − BT', () => { const v = c => G.alog(c).campos.etbt; const t = { 340: null }; ok('369 e 370, com a diferença que a nota registra', v(369).v === 64 && v(370).v === 73.5 && v(369).u === '°C', JSON.stringify([v(369), v(370)])); ok('365 a 368', [365, 366, 367, 368].map(c => v(c).v).join(' ') === '67.4 78.4 70.8 72.4', [365, 366, 367, 368].map(c => v(c).v).join(' '));
  const s = ab(null); s.torra.A.importado = G.alog(369); s.torra.B.importado = G.alog(370); const x = AN.alternativas(s), i = x.findIndex(y => y.k === 'calor'); ok('aparece logo depois da ordem das torras', i > 0 && x[i - 1].k === 'ordem', x.map(y => y.k).join(' ')); ok('diz os dois valores e a diferença, e pesa', x[i].estado.endsWith(': 64 °C em ' + s.par.A.ocr + ' · 73,5 °C em ' + s.par.B.ocr + ' (+9,5)') && x[i].atencao === true, x[i].estado); ok('diz o dado que decide, sem causa', /posição do dia/.test(x[i].decide) && !/porque|causa/.test(x[i].estado + x[i].decide), x[i].decide);
  const p = ab(null); p.torra.A.importado = G.alog(367); p.torra.B.importado = G.alog(368); ok('diferença pequena não pesa', AN.alternativas(p).find(y => y.k === 'calor').atencao === false);
  /* v2.33: a série leva dias, e as duas torras descansam mais a cada mesa */
  const desc = (dias, o) => { const s = sessao([3, 3], { dias, ...o }); s.preparo.idadeA = '7 dias'; s.preparo.idadeB = '7 dias'; if (o && o.inval) s.dir.mesas[1].inval = { motivo: 'x', t: 1 }; return AN.alternativas(s).find(y => y.k === 'descanso').estado.split(s.par.A.ocr + ', ').join('A ').split(s.par.B.ocr + ', ').join('B '); };
  ok('duas mesas em dias diferentes: diz quanto as torras descansaram a mais', /A 7 dias · B 7 dias · da primeira à última mesa, mais 3 dias de descanso nas duas$/.test(desc([0, 3])) && /mais 1 dia de descanso/.test(desc([0, 1])), desc([0, 3]));
  ok('no mesmo dia, ou com a outra mesa invalidada, não diz nada', /B 7 dias$/.test(desc([0, 0])) && /B 7 dias$/.test(desc([0, 3], { inval: true })), [desc([0, 0]), desc([0, 3], { inval: true })]);
  const velho = ab(null); velho.torra.A.importado = G.alog(369); velho.torra.B.importado = G.alog(370); delete velho.torra.A.importado.campos.etbt; ok('importação antiga, sem o dado: nada aparece', !AN.alternativas(velho).some(y => y.k === 'calor'));
  const fs = require('fs'), bruto = fs.readFileSync(logs + '/OCR 369.alog', 'utf8'), ler = txt => app.OCRALOG.lerAlog(txt, 'OCR 369.alog').campos.etbt; const semET = bruto.replace(/('temp1': \[)([^\]]*)\]/, (m, a, l) => a + l.split(',').map(() => '-1.0').join(', ') + ']'); ok('arquivo sem ET: nada, e sem erro', semET !== bruto && ler(semET) === undefined);
  const semFc = bruto.replace(/('timeindex': \[\d+, \d+, )\d+/, '$10'); ok('sem 1º crack marcado: nada', semFc !== bruto && ler(semFc) === undefined); });

/* ---------- pares e a torra ---------- */
bloco('torra × xícara', () => { const s = sessao([3, 3], DUAS); s.torra.A.importado = G.alog(349); s.torra.B.importado = G.alog(350); const l = AN.relacoesXicara(s); ok('o atributo confirmado aparece ao lado das diferenças de torra, como hipótese', l.length === 1 && l[0].atributo === 'Doçura' && /mais doçura em 6 de 6 pares/.test(l[0].txt) && /associação, não causa/.test(l[0].txt), JSON.stringify(l));
  const n = sessao([1, 2], DUAS); n.torra.A.importado = G.alog(349); n.torra.B.importado = G.alog(350); ok('sem confirmação, nada se associa', AN.relacoesXicara(n).length === 0); });

/* ---------- sessões sorteadas: todos os ramos, sem texto quebrado, e os números do texto iguais aos contados aqui ---------- */
bloco('sorteadas', () => { const ramos = {}; let ruins = 0, ex = '', longa = ''; const N = 800;
  for (let i = 0; i < N; i++) { const s = G.pares(), D = dec(s), CF = conf(s), txt = [D.decisao, D.sintese, CF.porque, CF.titulo, CF.tipo, D.proximo.prova, D.proximo.criterio, D.proximo.manter.join(' '), D.passos.map(x => x.texto).join(' '), D.partes.forte, D.partes.resto, AN.alternativas(s).map(x => x.estado + x.decide).join(' ')].join(' | ');
    ramos[D.chave.split(' · ')[0]] = (ramos[D.chave.split(' · ')[0]] || 0) + 1; if (D.partes.forte.length > longa.length) longa = D.partes.forte;
    const quer = s.par.alvo.dir === 'mais' ? 'B' : 'A', val = s.dir.mesas.filter(m => !m.inval).flatMap(m => m.resp).filter(r => r.letra), h = val.filter(r => r.letra === quer).length;
    AN.gravarConclusao(s, 'v2.32', 'revelacao'); const l = copia(s); AN.reverConclusao(l, 'v9.9');
    const erro = /undefined|NaN|null|\[object/.test(txt) ? 'texto quebrado' : D.stats && 'dir-B' === D.chave.split(' · ')[0] && !(val.length >= s.dir.nPares && h >= critico(val.length)) ? 'confirmou sem limiar' : /^dir-/.test(D.chave) && !txt.includes(' de ' + val.length + ' pares') ? 'não diz os pares' : !/[.!?]$/.test(D.partes.forte) ? 'manchete sem ponto' :
      JSON.stringify(l.conclusao) !== JSON.stringify(s.conclusao) ? 'reabrir mudou' : /tríade|triângul/.test(D.decisao + CF.porque) ? 'fala em triângulo' : '';
    if (erro) { ruins++; ex = ex || erro + ': ' + txt.slice(0, 400); } }
  ok(N + ' sessões sem defeito', !ruins, ruins + ' ruins · ' + ex); ok('todos os ramos apareceram', ['dir-B', 'dir-nula', 'dir-contraria', 'incompleta', 'preparo', 'isolar'].every(r => ramos[r]), JSON.stringify(ramos)); ok('manchete até 80 caracteres', longa.length <= 80, longa.length + ': ' + longa); console.log('ramos: ' + JSON.stringify(ramos)); });

console.log(falhas ? falhas + ' de ' + feitos + ' FALHARAM' : feitos + ' de ' + feitos + ' ok'); process.exit(falhas ? 1 : 0);

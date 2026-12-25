// A descrição para o cliente (v2.33): uma sugestão de texto só com o que a ficha sustenta. Entra a palavra de quem provou, sem dúvida marcada, que não incomoda e que alguém procuraria no café;
// o que veio com ajuda do app, está em dúvida, incomoda ou foi procurado e não achado fica de fora, com o motivo escrito. uso: node testes/descricao.js <index.html>
const { carrega } = require('./app.js');
const app = carrega(process.argv[2]), C = app.OCR, AN = app.OCRAN;
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra != null ? '\n        ' + (typeof extra === 'string' ? extra : JSON.stringify(extra)) : '')); } };
const bloco = (nome, f) => { try { f(); } catch (e) { feitos++; falhas++; console.log('FALHA · ' + nome + ' quebrou: ' + e.message); } };

/* fichas: [[palavras de A], {eixos de A}, retrogosto de A, chaves procuradas e não achadas em A] por avaliador. Palavra: 'Caramelo' ou ['Caramelo', {origem, certeza, agrado, intensidade}] */
let nId = 0;
function sessao(fichas, o) { o = Object.assign({ A: 'OCR 801', B: 'OCR 802' }, o);
  const s = C.newSession({ A: o.A, B: o.B, objetivo: 'Mais doçura', avaliadores: fichas.map((x, i) => 'P' + i), modo: 'revezamento', mod: 'desc' }); s.id = 'd' + nId++; s.origem = 'v3'; if (o.demo) s.demo = true;
  s.desc.fichas = fichas.map(([pal, ex, rt, nao], i) => ({ avaliador: 'P' + i, alocacao: ['A', 'B'], travada: true, cega: true, livre: ['', ''], sinais: [{ itens: [] }, { itens: [] }], preferencia: { escolha: null },
    eixos: [0, 1].map(p => Object.fromEntries(C.AXES.map(a => { const v = p ? null : (ex || {})[a.k]; return [a.k, v == null ? { estado: 'nao_avaliado' } : v === 0 ? { estado: 'nao_percebido', v: null } : { estado: 'valor', v }]; }))),
    descritores: (pal || []).map(x => Array.isArray(x) ? x : [x, {}]).map(([termo, y]) => Object.assign({ pos: 0, termo, familia: '', fase: 'sabor', intensidade: '', origem: 'livre' }, y)),
    ...(rt ? { retrogosto: { 0: rt } } : {}), ...(nao ? { conferidas: { 0: Object.fromEntries(nao.map(k => [k, 'nao'])) } } : {}) }));
  if (o.revelada !== false) { s.desc.revelada = true; s.status = 'revelada'; } return s; }
const D = (s, outras, L) => AN.descricao(s, L || 'A', [s].concat(outras || [])), texto = (fichas, outras) => D(sessao(fichas), outras).texto, fora = (fichas, outras) => D(sessao(fichas), outras).fora;
const guia = { origem: 'guia' }, prov = { certeza: 'provável' };

bloco('palavras', () => {
  ok('palavra da própria pessoa entra', texto([[['Caramelo']]]) === 'Notas de caramelo.', texto([[['Caramelo']]]));
  ok('três, com “e” na última; a quarta não entra no texto, mas é dita', (d => d.texto === 'Notas de caramelo, rapadura e maçã vermelha.' && d.entrou.length === 3 && d.tambem.join() === 'Avelã')(D(sessao([[['Caramelo', 'Rapadura', 'Maçã vermelha', 'Avelã']]]))), D(sessao([[['Caramelo', 'Rapadura', 'Maçã vermelha', 'Avelã']]])));
  ok('a mais forte vem primeiro', texto([[[['Caramelo', { intensidade: 'leve' }], ['Rapadura', { intensidade: 'forte' }]]]]) === 'Notas de rapadura e caramelo.');
  ok('a palavra sai como está na biblioteca, qualquer que seja a caixa', texto([[['CARAMELO']]]) === 'Notas de caramelo.');
  ok('sem nada: sem texto', texto([[[]]]) === '' && D(sessao([[[]]])).fora.length === 0);
});
bloco('o que fica de fora', () => {
  const so = (x, por, n) => { const f = fora([[[x]]]); ok(n, texto([[[x]]]) === '' && f.length === 1 && por.test(f[0][1]), f); };
  so(['Pêssego', guia], /ajuda do app/, 'o que veio do guia'); so(['Pêssego', { origem: 'lista' }], /ajuda do app/, 'o que veio da lista'); so(['Pêssego', { origem: 'conferida' }], /ajuda do app/, 'o que veio da outra xícara');
  so(['Caramelo', { certeza: 'dúvida' }], /em dúvida/, 'o que está em dúvida'); so(['Caramelo', { agrado: 'incomoda' }], /incomoda/, 'o que incomoda'); so(['Caramelo', prov], /provável/, 'o provável dito uma vez só');
  so(['Feno', {}], /agrada/, 'vegetal, sem dizer que agrada'); so(['Queimado', { certeza: 'certa' }], /agrada/, 'queimado, sem dizer que agrada'); so(['Amargo', { agrado: 'agrada' }], /gosto ou textura/, 'gosto básico não é nota'); so(['Cremosidade', { agrado: 'agrada' }], /gosto ou textura/, 'textura não é nota');
  so(['meia de lã', {}], /agrada/, 'palavra fora da biblioteca, sem dizer que agrada');
  ok('que agrada, entra: vegetal e palavra própria', texto([[[['Feno', { agrado: 'agrada' }], ['Doce de banana', { agrado: 'agrada' }]]]]) === 'Notas de feno e doce de banana.', texto([[[['Feno', { agrado: 'agrada' }], ['Doce de banana', { agrado: 'agrada' }]]]]));
  const soNaB = [[['Caramelo', { pos: 1 }]], null, null, ['caramelo']];   /* a outra pessoa sentiu na B, voltou à A e não achou */
  ok('procurado e não achado por outra pessoa: fora', (f => f.length === 1 && /não achado/.test(f[0][1]))(fora([[['Caramelo']], soNaB])) && texto([[['Caramelo']], soNaB]) === '', fora([[['Caramelo']], soNaB]));
  ok('uma ficha diz que incomoda: fora, mesmo que a outra goste', texto([[[['Caramelo', { agrado: 'agrada' }]]], [[['Caramelo', { agrado: 'incomoda' }]]]]) === '');
});
bloco('o que se repete', () => {
  ok('com ajuda numa ficha e espontânea na outra: entra', texto([[[['Pêssego', guia]]], [['Pêssego']]]) === 'Notas de pêssego.');
  ok('provável em duas fichas: entra', texto([[[['Pêssego', prov]]], [[['Pêssego', prov]]]]) === 'Notas de pêssego.');
  const antes = sessao([[['Pêssego']]]), noB = sessao([[[]]], { A: 'OCR 700', B: 'OCR 801' }); noB.desc.fichas[0].descritores = [{ pos: 1, termo: 'Pêssego', familia: 'Frutado', fase: 'sabor', origem: 'escrita' }];
  const uma = [[[['Pêssego', prov]]]];
  ok('provável aqui e já dito noutra sessão da mesma torra: entra, com a conta', (d => d.texto === 'Notas de pêssego.' && /1 outra sessão/.test(d.entrou[0][1]))(D(sessao(uma), [antes])), D(sessao(uma), [antes]));
  ok('vale também quando a torra era a B', (d => d.texto === 'Notas de pêssego.' && /2 outras sessões/.test(d.entrou[0][1]))(D(sessao(uma), [antes, noB])), D(sessao(uma), [antes, noB]));
  const nao = { 'de outra torra': sessao([[['Pêssego']]], { A: 'OCR 900', B: 'OCR 901' }), 'de demonstração': sessao([[['Pêssego']]], { demo: true }), 'ainda não revelada': sessao([[['Pêssego']]], { revelada: false }), 'com ajuda': sessao([[[['Pêssego', guia]]]]), 'em dúvida': sessao([[[['Pêssego', { certeza: 'dúvida' }]]]]) };
  Object.entries(nao).forEach(([n, x]) => ok('sessão ' + n + ' não confirma', D(sessao(uma), [x]).texto === '', D(sessao(uma), [x])));
  ok('outra sessão não acrescenta palavra que esta não tem', D(sessao([[[]]]), [antes]).texto === '');
});
bloco('intensidades', () => {
  const t = e => texto([[[], e]]);
  ok('doçura, acidez e corpo, nesta ordem', t({ acidez: 5, docura: 8, corpo: 2 }) === 'Doçura alta, acidez média e corpo leve.', t({ acidez: 5, docura: 8, corpo: 2 }));
  ok('os cortes: 3 é baixa, 4 e 6 são médias, 7 é alta', [3, 4, 6, 7].map(v => t({ acidez: v })).join(' ') === 'Acidez baixa. Acidez média. Acidez média. Acidez alta.', [3, 4, 6, 7].map(v => t({ acidez: v })));
  ok('corpo: leve, médio, intenso', [2, 5, 8].map(v => t({ corpo: v })).join(' ') === 'Corpo leve. Corpo médio. Corpo intenso.', [2, 5, 8].map(v => t({ corpo: v })));
  ok('doçura baixa não vai para o texto, e isso é dito', t({ docura: 2, acidez: 5 }) === 'Acidez média.' && /baixa/.test(JSON.stringify(fora([[[], { docura: 2, acidez: 5 }]]))), fora([[[], { docura: 2, acidez: 5 }]]));
  ok('não percebido e não avaliado não viram texto', t({ acidez: 0, docura: 7 }) === 'Doçura alta.' && t({}) === '', t({ acidez: 0, docura: 7 }));
  ok('vale a média das fichas', texto([[[], { docura: 6 }], [[], { docura: 8 }]]) === 'Doçura alta.');
  ok('finalização, complexidade e limpeza não entram: a nota não diz se são boas', t({ finalizacao: 9, complexidade: 9, limpeza: 9 }) === '');
});
bloco('retrogosto', () => {
  const t = r => texto([[[], null, r]]), f = r => fora([[[], null, r]]);
  ok('limpo e doce', t({ limpeza: 3, fica: ['doçura'], fim: 'agrada' }) === 'Retrogosto limpo e doce.', t({ limpeza: 3, fica: ['doçura'], fim: 'agrada' }));
  ok('só limpo', t({ limpeza: 3 }) === 'Retrogosto limpo.'); ok('só doce', t({ fica: ['doçura', 'acidez'] }) === 'Retrogosto doce.');
  ok('quase limpo não é limpo', t({ limpeza: 2 }) === '');
  ok('fica amargor ou secura: nada, e o motivo é dito', t({ limpeza: 3, fica: ['doçura', 'secura'] }) === '' && /secura/.test(JSON.stringify(f({ limpeza: 3, fica: ['doçura', 'secura'] }))), f({ limpeza: 3, fica: ['doçura', 'secura'] }));
  ok('termina incomodando: nada', t({ limpeza: 3, comeco: 'agrada', fim: 'incomoda' }) === '' && t({ limpeza: 3, agrado: 'incomoda' }) === '');
  ok('termina sujo: nada, mesmo que fique doçura', t({ limpeza: 1, fica: ['doçura'] }) === '' && /sujo/.test(JSON.stringify(f({ limpeza: 1, fica: ['doçura'] }))), f({ limpeza: 1, fica: ['doçura'] }));
  ok('as fichas discordam da limpeza: nada', [1, 2].every(v => texto([[[], null, { limpeza: 3 }], [[], null, { limpeza: v }]]) === ''));
});
bloco('tudo junto', () => { const s = sessao([[['Caramelo', ['Maçã vermelha', prov], ['Pêssego', guia]], { acidez: 5, docura: 7, corpo: 6 }, { limpeza: 3, fica: ['doçura'], fim: 'agrada' }]]), antes = JSON.stringify(s), d = D(s);
  ok('as três frases, nesta ordem', d.texto === 'Notas de caramelo. Doçura alta, acidez média e corpo médio. Retrogosto limpo e doce.', d.texto); ok('os que ficaram de fora', d.fora.map(x => x[0]).join() === 'Pêssego,Maçã vermelha' || d.fora.map(x => x[0]).join() === 'Maçã vermelha,Pêssego', d.fora); ok('a sessão não muda', JSON.stringify(s) === antes);
  ok('a outra xícara, sem palavras nem notas, fica sem texto', D(s, [], 'B').texto === ''); });

console.log((falhas ? falhas + ' FALHA(S)' : 'tudo ok') + ' · ' + feitos + ' verificações'); process.exit(falhas ? 1 : 0);

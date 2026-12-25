// O guia que investiga por características (v2.33): a tabela de traços contra o catálogo; o motor de perguntas, em todos os caminhos possíveis de cada termo;
// o cartão de cada termo (o que observar, o exercício), o que separa dois termos e a busca pela descrição. uso: node testes/tracos.js <index.html>
const { carrega } = require('./app.js');
const app = carrega(process.argv[2]), L = app.OCRLEX, T = L.TERMS, porNome = new Map(T.map(t => [t.nome, t]));
let falhas = 0, feitos = 0;
const ok = (nome, cond, extra) => { feitos++; if (!cond) { falhas++; console.log('FALHA · ' + nome + (extra != null ? '\n        ' + (typeof extra === 'string' ? extra : JSON.stringify(extra)).slice(0, 600) : '')); } };
const bloco = (nome, f) => { try { f(); } catch (e) { feitos++; falhas++; console.log('FALHA · ' + nome + ' quebrou: ' + e.message); } };
const deveras = l => l.filter(Boolean), GOSTO = ['Gostos básicos', 'Sensação na boca'];

/* ---------- o catálogo novo ---------- */
bloco('catálogo', () => {
  const novos = { Graviola: 'ocr', 'Milho cozido': 'ocr', Pamonha: 'ocr', Brigadeiro: 'ocr', 'Açúcar queimado': 'corrente' };
  ok('98 termos, com os cinco novos marcados pela origem', T.length === 98 && Object.entries(novos).every(([n, g]) => porNome.get(n) && porNome.get(n).grau === g), T.length + ' ' + JSON.stringify(Object.keys(novos).map(n => porNome.get(n) && porNome.get(n).grau)));
  const quer = [['Limão', 'Toranja'], ['Maçã vermelha', 'Pera'], ['Caramelo', 'Rapadura'], ['Açúcar mascavo', 'Açúcar queimado'], ['Herbáceo', 'Cereal cru'], ['Laranja', 'Tangerina'], ['Morango', 'Framboesa'], ['Mel', 'Melado de cana'], ['Avelã', 'Amêndoa'], ['Chocolate amargo', 'Cacau'], ['Amargo', 'Adstringência']];
  const falta = quer.filter(([a, b]) => !L.vizinhos(a).some(x => x[0] === b)); ok('os onze pares do pedido dizem o que separa um do outro', !falta.length, falta);
  const sos = T.filter(t => !L.vizinhos(t.nome).length).map(t => t.nome); ok('todo termo novo tem vizinho com quem se comparar', Object.keys(novos).every(n => !sos.includes(n)), sos);
});

/* ---------- a tabela ---------- */
bloco('tabela', () => {
  const f = [], textos = /[<>&"]/;
  for (const fam of L.FAMILIAS) {
    const P = L.perguntas(fam), deCasa = T.filter(t => t.familia === fam); if (!P.length) { f.push(fam + ' sem perguntas'); continue; }
    if (new Set(P.map(p => p.k)).size !== P.length) f.push(fam + ': chave repetida');
    P.forEach(p => {
      if (!p.q.trim().endsWith('?') || !p.dica.trim().endsWith('.')) f.push(fam + '/' + p.k + ': pergunta sem “?” ou dica sem ponto'); if (p.ops.length < 2 || p.ops.length > 5) f.push(fam + '/' + p.k + ': ' + p.ops.length + ' opções');
      if (new Set(p.ops.map(o => o.nome)).size !== p.ops.length) f.push(fam + '/' + p.k + ': opção repetida');
      p.ops.forEach(o => { if (o.nome.includes(',')) f.push('vírgula em “' + o.nome + '”: o nome da resposta entra numa lista'); if (!o.nome || o.nome.length > 28 || !o.apoio || o.apoio.length > 40 || textos.test(o.nome + o.apoio)) f.push(fam + '/' + p.k + ': "' + o.nome + '" comprida ou sem explicação'); if (!o.tem.size) f.push(fam + '/' + p.k + '/' + o.nome + ' vazia');
        [...o.tem].forEach(n => { if (!porNome.has(n)) f.push(fam + '/' + p.k + ' → ' + n + ' não existe'); }); });
      if (p.ops.some(o => p.ops.every(x => x === o || [...o.tem].every(n => x.tem.has(n))))) f.push(fam + '/' + p.k + ': uma opção não separa nada');
    });
    deCasa.forEach(t => { if (!P.some(p => p.ops.some(o => o.tem.has(t.nome)))) f.push(t.nome + ' não aparece em nenhuma pergunta de ' + fam); });
    if (GOSTO.includes(fam) && !P.every(p => p.boca)) f.push(fam + ': pergunta de gosto ou toque sem a marca “só na boca”');
  }
  ok('cada família tem perguntas de 2 a 5 respostas explicadas, e tudo o que elas citam existe', !f.length, f);
  const ref = T.filter(t => t.familia === 'Frutado' && /fresc/.test(t.ref.texto) && !L.perguntas('Frutado').find(p => p.k === 'ponto').ops[0].tem.has(t.nome)).map(t => t.nome); ok('quem tem a fruta fresca como referência cabe em “fresca”', !ref.length, ref);
});

/* ---------- o motor, em todos os caminhos ---------- */
/* responde como quem percebe exatamente o termo t: em cada pergunta, cada opção em que ele está; se ele não está em nenhuma, “não sei”. engana: uma resposta trocada no caminho */
function caminhos(fam, sub, t, cheiro, fim, engana) {
  const anda = (resp, n, errou) => { const antes = JSON.stringify(resp), I = L.investiga(fam, sub, resp, cheiro), p = I.pergunta; if (JSON.stringify(resp) !== antes) throw new Error('mexeu nas respostas'); if (!p) return fim(I, n, errou, resp); if (n > 9) throw new Error('não termina');
    if (resp[p.k] != null) throw new Error('repetiu ' + p.k); if (p.boca && cheiro) throw new Error('perguntou da boca a quem só cheirou');
    const is = p.ops.map((o, i) => i).filter(i => p.ops[i].tem.has(t.nome)); (is.length ? is : [-1]).forEach(i => anda({ ...resp, [p.k]: i }, n + 1, errou)); if (engana && !errou && is.length) p.ops.map((o, i) => i).filter(i => !is.includes(i)).forEach(i => anda({ ...resp, [p.k]: i }, n + 1, true)); };
  anda({}, 0, false);
}
bloco('motor', () => {
  const some = [], longos = [], largos = [], perdidos = []; let n = 0, soma = 0, maior = 0, media = 0;
  for (const cheiro of [false, true]) for (const t of T) { if (cheiro && GOSTO.includes(t.familia)) continue;
    caminhos(t.familia, null, t, cheiro, (I, q, errou, r) => { if (errou) { if (![...I.cabem, ...I.quase].some(x => x.t === t)) perdidos.push(t.nome + ' ' + JSON.stringify(r)); return; }
      n++; soma += q; media += I.cabem.length; maior = Math.max(maior, I.cabem.length); if (!I.cabem.some(x => x.t === t)) some.push(t.nome + ' ' + JSON.stringify(r)); if (q > 5) longos.push(t.nome + ': ' + q); if (I.cabem.length > 6) largos.push(t.nome + ': ' + I.cabem.length + ' ' + JSON.stringify(r)); }, true); }
  ok('quem responde o que o termo é chega a ele, sempre', !some.length, some.slice(0, 6)); ok('em até cinco perguntas, e menos de três em média', !longos.length && soma / n < 3, [soma / n, longos.slice(0, 6)]); ok('sobram no máximo seis', !largos.length, largos.slice(0, 6)); ok('uma resposta trocada não some com ele: aparece entre os que quase cabem', !perdidos.length, perdidos.slice(0, 6));
  if (process.argv[3]) console.log('  ' + n + ' caminhos · ' + (soma / n).toFixed(1) + ' perguntas e ' + (media / n).toFixed(1) + ' termos no fim, em média · no máximo ' + maior);
});
bloco('grupos', () => { const f = []; for (const fam of L.FAMILIAS) for (const sub of L.subsOf(fam)) if (L.subsOf(fam).length > 1) for (const t of T.filter(t => t.familia === fam && t.sub === sub)) caminhos(fam, sub, t, false, (I, q) => { if (!I.cabem.some(x => x.t === t)) f.push(sub + ' perdeu ' + t.nome); if ([...I.cabem, ...I.quase].some(x => x.t.sub !== sub)) f.push(sub + ' trouxe termo de fora'); if (q > 3) f.push(sub + ': ' + q + ' perguntas'); });
  ok('dentro de um grupo, só os dele, em até três perguntas', !f.length, [...new Set(f)].slice(0, 6)); });
bloco('não sei', () => { const f = []; for (const fam of L.FAMILIAS) { const casa = T.filter(t => t.familia === fam).length; let r = {}, k = 0, I; while ((I = L.investiga(fam, null, r, false)).pergunta && k++ < 12) r = { ...r, [I.pergunta.k]: -1 }; if (I.pergunta || I.cabem.length !== casa || I.ditas.length) f.push(fam + ': ' + I.cabem.length + ' de ' + casa); }
  ok('“não sei” em tudo não tira ninguém, não vira característica e termina', !f.length, f); });
bloco('regras do motor', () => {
  const I = (r, fam, sub, ch) => L.investiga(fam || 'Frutado', sub || null, r, !!ch), nomes = x => x.cabem.map(c => c.t.nome), P = L.perguntas('Frutado'), i = (k, n) => P.find(p => p.k === k).ops.findIndex(o => o.nome === n);
  ok('a primeira pergunta de cada família é a que abre a tabela', L.FAMILIAS.every(f => I({}, f).pergunta === L.perguntas(f)[0]), L.FAMILIAS.filter(f => I({}, f).pergunta !== L.perguntas(f)[0]));
  const coz = I({ ponto: i('ponto', 'Cozida'), junto: i('junto', 'Com açúcar') }); ok('fruta cozida com açúcar traz a goiabada, que mora em outra família', nomes(coz).includes('Goiabada'), nomes(coz));
  ok('as características saem na ordem da tabela, em minúsculas', JSON.stringify(I({ junto: i('junto', 'Com flor'), ponto: 0 }).ditas) === '["fresca","com flor"]', I({ junto: i('junto', 'Com flor'), ponto: 0 }).ditas);
  const x = I({ ponto: i('ponto', 'Seca'), saliva: 0 }); ok('sem ninguém que combine com tudo, mostra os mais próximos e diz o que não bate', !x.cabem.length && x.quase.length && x.quase.every(q => q.nao.length === x.quase[0].nao.length && q.nao.length > 0), [nomes(x), x.quase.map(q => [q.t.nome, q.nao])]);
  ok('quem combina com mais respostas vem antes', (l => l.every((c, k) => !k || l[k - 1].sim >= c.sim))(I({ ponto: 1, cor: 1 }).cabem)); ok('família sem nome conhecido não quebra', L.investiga('Nada', null, {}, false).pergunta === null);
});

/* ---------- o cartão, a comparação e a busca ---------- */
bloco('cartão', () => {
  const f = []; T.forEach(t => { const o = L.tracos(t.nome), e = L.exercicio(t.nome); if (!o.length || o.some(x => !x || x !== x.toLowerCase())) f.push(t.nome + ': ' + JSON.stringify(o)); if (!e || !/[.]$/.test(e) || !e.includes(t.ref.texto.replace(' (cheirar)', ''))) f.push(t.nome + ': exercício “' + e + '”');
    if (t.ref.uso === 'cheirar' && /prove/i.test(e)) f.push(t.nome + ': manda provar o que é só de cheirar'); L.vizinhos(t.nome).forEach(([n]) => { if (e.includes(porNome.get(n).ref.texto.replace(' (cheirar)', '')) && porNome.get(n).ref.uso === 'cheirar' && /prove/i.test(e)) f.push(t.nome + ': manda provar ' + n); }); });
  ok('cada termo diz o que observar e tem um exercício que não manda provar o que só se cheira', !f.length, f.slice(0, 5));
  ok('o que observar junta as opções da mesma pergunta', L.tracos('Goiabada').includes('firme de cortar') && L.tracos('Morango')[0] === 'fresca, bem madura ou cozida', [L.tracos('Goiabada'), L.tracos('Morango')]);
});
bloco('o que separa', () => { const s = L.separa('Limão', 'Manga'); ok('dois termos sem par escrito ainda se comparam pelas perguntas da família', s.length >= 1 && s.every(x => x.length === 3 && x[1] !== x[2]), s); ok('de famílias diferentes, nada a dizer por aqui', L.separa('Limão', 'Cacau').length === 0);
  const f = []; for (const a of T) for (const b of T) if (a.familia === b.familia) L.separa(a.nome, b.nome).forEach(([q, x, y]) => { const p = L.perguntas(a.familia).find(p => p.q === q); if (!p || p.ops.some(o => o.tem.has(a.nome) && o.tem.has(b.nome))) f.push(a.nome + ' × ' + b.nome + ': ' + q); }); ok('só separa o que não tem nenhuma resposta em comum', !f.length, f.slice(0, 5)); });
bloco('busca pela descrição', () => { const p = q => [L.searchLex(q).length, L.parecidos(q).map(t => t.nome)];
  for (const [q, tem] of [['doce escuro', 'Melado de cana'], ['fruta vermelha acida', 'Framboesa'], ['folha seca', 'Tabaco'], ['trava a boca', 'Caju'], ['milho verde cozido', 'Milho cozido']]) { const r = p(q); ok('“' + q + '” acha ' + tem + ' pela descrição', r[0] === 0 && r[1].includes(tem), r); }
  ok('o que ninguém descreve continua sem achar nada', p('zzzz qqqq')[1].length === 0, p('zzzz qqqq')); ok('busca pelo nome não mudou: “mel” acha Mel primeiro', L.searchLex('mel')[0].nome === 'Mel'); });

console.log(feitos + ' verificações, ' + falhas + ' falha(s)'); process.exit(falhas ? 1 : 0);

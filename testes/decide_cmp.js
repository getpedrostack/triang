// Compara decide e confianca entre duas versões em sessões geradas (todos os ramos): texto, passos, próxima batelada e a divisão na tela.
// uso: node testes/decide_cmp.js <index antigo> <index novo> <pasta dos .alog> [sessões]
// Em partes ao mesmo tempo, cada uma com o seu sorteio: node testes/decide_cmp.js <antigo> <novo> <logs> 1000 <semente>
const { carrega, gerador } = require('./app.js');
const [, , velho, novo, logs, qtd, semente] = process.argv, V = carrega(velho), N = carrega(novo), G = gerador(V, logs, Number(semente) || 0), N_SESS = Number(qtd || 4000);
/* até a v2.22 a tela dividia a decisão pela redação; a versão que ainda faz isso não devolve partes */
function pelaRedacao(txt) {
  const fr = String(txt || '').split(/(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ"“])/), at = [], resto = [];
  fr.forEach(x => (/^Atenção:/.test(x) || (at.length && /^Para isolar/.test(x)) ? at : resto).push(x));
  const naAcao = (x, i) => i < 2 || /controle/i.test(x);
  return { acao: resto.filter(naAcao).join(' '), mais: resto.filter((x, i) => !naAcao(x, i)).join(' '), atencao: at.join(' ') };
}
/* v2.24: "Adotar B" deixou de aparecer quando a própria decisão manda corrigir o preparo ou isolar a mudança (esperado) */
const semAdotar = p => { const x = Object.assign({}, p); delete x.adotavel; return x; };
/* uma em cada três sessões tem zeros na régua ("não percebido"): até a v2.28 nenhuma sessão gerada tinha um.
   Expectativa mudada na v2.30: o "não percebido" passou a contar como 0 na média e no Δ. Até a v2.29 ele ficava fora: 6 contra 1 era Δ −5, e 6 contra 0, diferença maior, não era
   nenhuma. Contra uma dessas versões, a sessão com zeros vai para ela com o 0 escrito como nota (valor 0), que ela sempre pôs na média: é a mesma conta, e as duas têm de dar o
   mesmo, letra por letra, em tudo o que lê médias. Só a contagem naoPercebido fica de fora. As outras sessões, duas em cada três, vão iguais para as duas, como sempre.
   E, com a sessão tal como foi gravada, a versão velha e a nova têm de decidir o mesmo: ramo, controle, próxima prova e confiança */
const versao = arq => (/name="ocr-build" content="v(\d+)\.(\d+)/.exec(require('fs').readFileSync(arq, 'utf8')) || [0, 0, 0]).slice(1).map(Number), foraDaMedia = arq => { const [x, y] = versao(arq); return x < 2 || (x === 2 && y < 30); };
const TROCA = foraDaMedia(velho) && !foraDaMedia(novo), comNota = s => { s.desc.fichas.forEach(f => [0, 1].forEach(p => Object.values(f.eixos[p]).forEach(e => { if (e.estado === 'nao_percebido') { e.estado = 'valor'; e.v = 0; } }))); return s; };
const ramos = {}, j = JSON.stringify, c = x => JSON.parse(j(x)), lv = [], ln = []; let dDec = 0, dOutros = 0, dConf = 0, dPartes = 0, prevMov = 0, adotou = 0, comZero = 0, dNotas = 0, dRumo = 0, reobs = 0, prev = 0;
for (let i = 0; i < N_SESS; i++) {
  const s = G.sessao(), zero = i % 3 === 0 && G.zeros(s), sv = TROCA && zero ? comNota(c(s)) : s; if (zero) comZero++;
  if (s.torra.A.importado) { lv.push(sv); ln.push(s); }
  const a = V.OCRAN.decide(c(sv)), b = N.OCRAN.decide(c(s)), semConta = P => { if (sv !== s) ['A', 'B'].forEach(L => Object.values(P[L]).forEach(x => { delete x.naoPercebido; })); return P; };
  const notas = (O, x) => j([semConta(O.profile(c(x))), O.previsao(c(x)).map(y => y.d == null ? [y.k, y.prev, y.st] : y), O.relacoesXicara(c(x))]);   // sem Δ, o texto do resumo muda na v2.29
  if (notas(V.OCRAN, sv) !== notas(N.OCRAN, s) && dNotas++ < 3) console.log('NOTAS, PREVISÃO OU TORRA × XÍCARA DIFERENTES');
  if (sv !== s) { const o = V.OCRAN.decide(c(s)), rumo = (O, D) => j([D.chave, D.proximo.controle, D.proximo.variante, D.proximo.mod, D.proximo.n, O.confianca(c(s))]); if (rumo(V.OCRAN, o) !== rumo(N.OCRAN, b) && dRumo++ < 3) console.log('RUMO DIFERENTE\n  velha: ' + o.decisao + '\n  nova:  ' + b.decisao);
    if (o.proximo.criterio !== b.proximo.criterio) reobs++; if (j(V.OCRAN.previsao(c(s)).map(x => [x.d, x.st])) !== j(N.OCRAN.previsao(c(s)).map(x => [x.d, x.st]))) prev++; }
  const r = (b.chave || a.chave || a.decisao.slice(0, 40)).split(' · ')[0]; ramos[r] = (ramos[r] || 0) + 1;
  if (a.decisao !== b.decisao && dDec++ < 3) console.log('DECISÃO DIFERENTE\n  velha: ' + a.decisao + '\n  nova:  ' + b.decisao);
  const so = a.proximo.adotavel && !b.proximo.adotavel && /^(preparo|isolar)/.test(r); if (so) adotou++;
  if ((a.sintese !== b.sintese || j(a.passos) !== j(b.passos) || j(so ? semAdotar(a.proximo) : a.proximo) !== j(so ? semAdotar(b.proximo) : b.proximo)) && dOutros++ < 3) console.log('síntese, passos ou próximo diferentes');
  if (j(V.OCRAN.confianca(c(sv))) !== j(N.OCRAN.confianca(c(s))) && dConf++ < 3) console.log('confiança diferente');
  const p = a.partes || pelaRedacao(a.decisao), q = b.partes;
  /* esperado da v2.22 para a v2.23: com decisão de uma frase só, a previsão sai da ação e vai para o complemento */
  const k = p.acao.indexOf(' Previsão feita antes da prova:');
  if (k >= 0 && q.acao === p.acao.slice(0, k) && q.mais === p.acao.slice(k + 1) + (p.mais ? ' ' + p.mais : '') && q.atencao === p.atencao) prevMov++;
  else if (['acao', 'mais', 'atencao'].some(x => p[x] !== q[x]) && dPartes++ < 3) console.log('DIVISÃO DIFERENTE\n  velha: ' + j(p) + '\n  nova:  ' + j(q));
}
console.log(N_SESS + ' sessões · ' + Object.keys(ramos).length + ' ramos: ' + Object.entries(ramos).sort((x, y) => y[1] - x[1]).map(([k, n]) => k + ' ' + n).join(' · '));
console.log('decisão: ' + (dDec ? dDec + ' DIFERENTES' : 'igual') + ' · síntese, passos e próximo: ' + (dOutros ? dOutros + ' DIFERENTES' : 'iguais') + ' · confiança: ' + (dConf ? dConf + ' DIFERENTES' : 'igual') + ' · "Adotar B" retirado em preparo/isolar (esperado): ' + adotou);
const dApr = j(V.OCRAN.aprendizado(lv)) !== j(N.OCRAN.aprendizado(ln));   /* o Histórico entre sessões, que conta os Δ de todas */
console.log('médias, Δ, previsão e torra × xícara: ' + (dNotas ? dNotas + ' DIFERENTES' : 'iguais') + ' · entre ' + ln.length + ' sessões com .alog: ' + (dApr ? 'DIFERENTE' : 'igual') + ' · sessões com "não percebido": ' + comZero);
if (TROCA) console.log('com o "não percebido" valendo 0 (esperado), nessas ' + comZero + ': "Reobservar" muda em ' + reobs + ' e a previsão em ' + prev + ' · ramo, controle, próxima prova e confiança: ' + (dRumo ? dRumo + ' DIFERENTES' : 'iguais'));
console.log('divisão na tela: ' + (dPartes ? dPartes + ' DIFERENTES' : 'igual') + ' · previsão que saiu da ação para o complemento (esperado): ' + prevMov);
process.exit(dDec || dOutros || dConf || dPartes || dNotas || dApr || dRumo || !comZero || (TROCA && !(reobs && prev)) ? 1 : 0);

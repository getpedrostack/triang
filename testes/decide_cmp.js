// Compara decide e confianca entre duas versões em sessões geradas (todos os ramos): texto, passos, próxima batelada e a divisão na tela.
// uso: node testes/decide_cmp.js <index antigo> <index novo> <pasta dos .alog> [sessões]
const { carrega, gerador } = require('./app.js');
const [, , velho, novo, logs, qtd] = process.argv, V = carrega(velho), N = carrega(novo), G = gerador(V, logs), N_SESS = Number(qtd || 4000);
/* até a v2.22 a tela dividia a decisão pela redação; a versão que ainda faz isso não devolve partes */
function pelaRedacao(txt) {
  const fr = String(txt || '').split(/(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÂÊÔÃÕÇ"“])/), at = [], resto = [];
  fr.forEach(x => (/^Atenção:/.test(x) || (at.length && /^Para isolar/.test(x)) ? at : resto).push(x));
  const naAcao = (x, i) => i < 2 || /controle/i.test(x);
  return { acao: resto.filter(naAcao).join(' '), mais: resto.filter((x, i) => !naAcao(x, i)).join(' '), atencao: at.join(' ') };
}
/* v2.24: "Adotar B" deixou de aparecer quando a própria decisão manda corrigir o preparo ou isolar a mudança (esperado) */
const semAdotar = p => { const x = Object.assign({}, p); delete x.adotavel; return x; };
/* uma em cada três sessões tem zeros na régua ("não percebido"): até a v2.28 nenhuma sessão gerada tinha um */
const ramos = {}, j = JSON.stringify, c = x => JSON.parse(j(x)); let dDec = 0, dOutros = 0, dConf = 0, dPartes = 0, prevMov = 0, adotou = 0, comZero = 0, dNotas = 0;
for (let i = 0; i < N_SESS; i++) {
  const s = G.sessao(); if (i % 3 === 0 && G.zeros(s)) comZero++;
  const a = V.OCRAN.decide(c(s)), b = N.OCRAN.decide(c(s)), notas = O => j([O.profile(c(s)), O.previsao(c(s)).map(x => x.d == null ? [x.k, x.prev, x.st] : x)]);   // sem Δ, o texto do resumo muda na v2.29
  if (notas(V.OCRAN) !== notas(N.OCRAN) && dNotas++ < 3) console.log('NOTAS OU PREVISÃO DIFERENTES');
  const r = (b.chave || a.chave || a.decisao.slice(0, 40)).split(' · ')[0]; ramos[r] = (ramos[r] || 0) + 1;
  if (a.decisao !== b.decisao && dDec++ < 3) console.log('DECISÃO DIFERENTE\n  velha: ' + a.decisao + '\n  nova:  ' + b.decisao);
  const so = a.proximo.adotavel && !b.proximo.adotavel && /^(preparo|isolar)/.test(r); if (so) adotou++;
  if ((a.sintese !== b.sintese || j(a.passos) !== j(b.passos) || j(so ? semAdotar(a.proximo) : a.proximo) !== j(so ? semAdotar(b.proximo) : b.proximo)) && dOutros++ < 3) console.log('síntese, passos ou próximo diferentes');
  if (j(V.OCRAN.confianca(c(s))) !== j(N.OCRAN.confianca(c(s))) && dConf++ < 3) console.log('confiança diferente');
  const p = a.partes || pelaRedacao(a.decisao), q = b.partes;
  /* esperado da v2.22 para a v2.23: com decisão de uma frase só, a previsão sai da ação e vai para o complemento */
  const k = p.acao.indexOf(' Previsão feita antes da prova:');
  if (k >= 0 && q.acao === p.acao.slice(0, k) && q.mais === p.acao.slice(k + 1) + (p.mais ? ' ' + p.mais : '') && q.atencao === p.atencao) prevMov++;
  else if (['acao', 'mais', 'atencao'].some(x => p[x] !== q[x]) && dPartes++ < 3) console.log('DIVISÃO DIFERENTE\n  velha: ' + j(p) + '\n  nova:  ' + j(q));
}
console.log(N_SESS + ' sessões · ' + Object.keys(ramos).length + ' ramos: ' + Object.entries(ramos).sort((x, y) => y[1] - x[1]).map(([k, n]) => k + ' ' + n).join(' · '));
console.log('decisão: ' + (dDec ? dDec + ' DIFERENTES' : 'igual') + ' · síntese, passos e próximo: ' + (dOutros ? dOutros + ' DIFERENTES' : 'iguais') + ' · confiança: ' + (dConf ? dConf + ' DIFERENTES' : 'igual') + ' · "Adotar B" retirado em preparo/isolar (esperado): ' + adotou);
console.log('médias, Δ e previsão: ' + (dNotas ? dNotas + ' DIFERENTES' : 'iguais') + ' · sessões com "não percebido": ' + comZero);
console.log('divisão na tela: ' + (dPartes ? dPartes + ' DIFERENTES' : 'igual') + ' · previsão que saiu da ação para o complemento (esperado): ' + prevMov);
process.exit(dDec || dOutros || dConf || dPartes || dNotas || !comZero ? 1 : 0);

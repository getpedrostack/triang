// A/B sozinho com dois .alog reais e notas escolhidas; termina revelado (PAR.naosei: "Não sei qual estava à esquerda"). Usa window.PAR = { A: 342, B: 343, n1: [6 valores], n2: [6 valores], pref: 'A'|'B'|null }
(async()=>{
const P = window.PAR;
await tap('[data-act="home"]'); const bd = btn(/Descartar/); if (bd) await tap(bd);
await tap('[data-act="nova"]'); await put('OCR ' + P.A + '.alog','A'); await tap('#alogAplicar'); await put('OCR ' + P.B + '.alog','B'); await tap('#alogAplicar');
setv('#fObjetivo','Mais doçura'); setv('#fMudancas','teste ' + P.A + '×' + P.B);
while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega A\/B/));
[...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-montado"]');
[...document.querySelectorAll('#app textarea')].filter(e=>e.checkVisibility()).forEach((t,i)=>{t.value=i?'seco':'doce'; t.dispatchEvent(new Event('input',{bubbles:true}));}); await tap('[data-act="livre-ok"]');
const S0=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], al=S0.desc.alocacao; /* posição 0/1 → A/B */
const val = (k, p) => { const L = al[p]; return (L === 'A' ? P.n1 : P.n2)[k]; };
for (let passo = 0; passo < 2; passo++) {
  [...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{ const k = ['acidez','docura','corpo','finalizacao','complexidade','limpeza'].indexOf(e.dataset.axis); e.value = val(k, Number(e.dataset.pos)); e.dispatchEvent(new Event('input',{bubbles:true})); });
  await tap(prox()); }
await tap(prox());
for (const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
await tap('[data-act="ficha-ok"]');
if (P.pref) { const posPref = al.indexOf(P.pref); await tap(btn(posPref === 0 ? /^Esquerda$/ : /^Direita$/)); }
await tap('#btnTravarFicha'); const tsp = document.querySelector('#confirmSemPref'); if (tsp) await tap(tsp);
/* fundo à esquerda = posição 0 */
if (P.naosei) { await tap('[data-act="lado-naosei"]'); await tap('[data-act="lado-naosei-ok"]'); } else { await tap(document.querySelector('[data-lado="0"]')); await tap('#btnLadoOk'); }
await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar'));
return 'ok ' + P.A + '×' + P.B;
})()

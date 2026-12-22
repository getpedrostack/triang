// A/B sozinho com previsão (doçura ↑, acidez =), OCR 349 × 350 com .alog, só "DROP mais tarde" declarado (aviso de carga), preferência pela esquerda; termina revelado
(async()=>{
await tap('[data-act="nova"]'); await put('OCR 349.alog','A'); await tap('#alogAplicar'); await put('OCR 350.alog','B'); await tap('#alogAplicar');
setv('#fObjetivo','Mais doçura sem perder acidez'); setv('#fMudancas','DROP mais tarde');
while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega A\/B/));
await tap('[data-prev="docura"][data-dir="mais"]'); await tap('[data-prev="acidez"][data-dir="igual"]');
[...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-agua-inicio"]'); await tap('[data-act="desc-montado"]');
[...document.querySelectorAll('#app textarea')].filter(e=>e.checkVisibility()).forEach((t,i)=>{t.value=i?'seco':'doce'; t.dispatchEvent(new Event('input',{bubbles:true}));}); await tap('[data-act="livre-ok"]');
[...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach((e,i)=>{e.value=[5,6,5,7,5,6][i]; e.dispatchEvent(new Event('input',{bubbles:true}));}); await tap(prox());
[...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{e.value=5; e.dispatchEvent(new Event('input',{bubbles:true}));}); await tap(prox()); await tap(prox());
for (const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
await tap('[data-act="ficha-ok"]'); await tap(btn(/^Esquerda$/)); await tap('#btnTravarFicha');
const S=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0]; const fundoB=S.desc.alocacao.indexOf('B');
await tap(document.querySelector('[data-lado="'+fundoB+'"]')); await tap('#btnLadoOk');
await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar'));
return 'ok';
})()

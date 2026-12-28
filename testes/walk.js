(async()=>{ const R=['vw '+document.documentElement.clientWidth+'×'+innerHeight+' · '+document.querySelector('meta[name="ocr-build"]').content];
/* a bancada guiada (desde a v2.37): a hora anda pelo "Acertar o relógio" do próprio app, meio minuto por toque */
const guiada=!!window.OCR.ETAPAS, acerta=async min=>{ await tap('#btnRelogio'); for(let i=0;i<min*2;i++) document.querySelector('[data-act="acerto"][data-d="30"]').click(); await tap('#btnAcertoOk'); };
const fechaJanela=async re=>{ const b=[...document.querySelectorAll('[role=dialog] button')].find(x=>re.test(x.textContent.trim())); if(b) await tap(b); };
R.push(await audit('home'));
await tap('[data-act="nova"]'); setv('#fA','OCR 349'); setv('#fB','OCR 350'); setv('#fObjetivo','Mais doçura sem perder acidez'); setv('#fMudancas','DROP mais tarde');
for (const n of ['Ana','Bruno']) { setv('#fAval',n); await tap('#btnAddAval'); }
await tap(btn(/^Preparador dedicado/)); R.push(await audit('setup dedicado')); await tap(btn(/^Revezamento/)); await tap(btn(/^Só triângulo/)); await tap(btn(/^Semelhança/)); R.push(await audit('setup semelhança'));
await tap(btn(/^Comparação cega A\/B/)); await tap(btn(/^Embaralhar/));
document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(); R.push(await audit('setup A/B embaralhar aberto'));
await put('OCR 349.alog','A'); R.push(await audit('janela prévia .alog')); await tap('#alogAplicar'); await put('OCR 350.alog','B'); await tap('#alogAplicar'); R.push(await audit('setup com .alog'));
await tap('#helpBtn'); R.push(await audit('janela Por quê?')); await fechaJanela(/Entendi/);
[...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
R.push(await audit('prep')); await verMapa(); if(!guiada) await tap('[data-act="desc-agua-inicio"]'); R.push(await audit('mapa'));
if(guiada){ await tap('[data-act="marcas"]'); R.push(await audit('mapa com marcas')); } await tap('[data-act="desc-montado"]');
if(guiada){ R.push(await audit('bancada pó')); setv('#seco0','castanha, mel'); setv('#seco1','grama seca'); await tap('#btnAguaFoi'); R.push(await audit('janela acertar')); await tap('#btnAcertoOk'); R.push(await audit('bancada infusão')); await acerta(4); R.push(await audit('bancada quebra')); setv('#quebra0','caramelo'); await tap('.como-fazer,[data-act="como"]'); R.push(await audit('janela como fazer')); await fechaJanela(/Entendi|Fechar/);
  await acerta(1.5); await tap('#btnAromas'); R.push(await audit('bancada aroma')); await tap('#btnAromas'); await tap('#btnProvarJa'); R.push(await audit('janela provar já')); await fechaJanela(/Esperar|Cancelar/); await acerta(2.5); }
setv('#livre0','caramelo, maçã vermelha'); setv('#livre1','chocolate amargo, seco'); await w(); R.push(await audit('livre')); await tap('[data-act="livre-ok"]');
[...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach((e,i)=>{e.value=[6,5,7,4,6,5][i]; e.dispatchEvent(new Event('input',{bubbles:true}));}); R.push(await audit('passo1')); await tap(prox());
[...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach((e,i)=>{e.value=[5,6,0,4,6,7][i]; e.dispatchEvent(new Event('input',{bubbles:true}));}); R.push(await audit('passo2')); await tap(prox());
await tap(document.querySelector('[data-livresug="caramelo"]')); R.push(await audit('passo3'));
await tap('#btnTermo0,#btnLexAbrir'); setv('#lexBusca','caramelo'); await w(300); R.push(await audit('janela léxico')); await fechaJanela(/Fechar/);
await tap(prox()); await tap(btn(/^Percebi algo/)); const sg=document.querySelector('[data-sinal][data-pos="0"]'); if(sg) await tap(sg); R.push(await audit('passo4'));
await tap('[data-act="ficha-ok"]'); R.push(await audit('escolha')); await tap(btn(/^Esquerda$/)); await tap('#btnTravarFicha'); R.push(await audit('aguarda'));
await tap('#btnMesmoPar'); R.push(await audit('entrega')); await tap('[data-act="desc-pronto"]'); await aFicha();
for(let i=0;i<3;i++){ [...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{e.value=5; e.dispatchEvent(new Event('input',{bubbles:true}));}); await tap(prox()); }
for (const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
await tap('[data-act="ficha-ok"]'); await tap(btn(/^Sem preferência/)); await tap('#btnTravarFicha'); R.push(await audit('lado')); if(guiada){ await tap('[data-lado="A"]'); R.push(await audit('lado conferido')); await tap('#btnLadoMais'); } else await esquerda('A'); R.push(await audit('travada'));
await tap('[data-act="revelar"]'); R.push(await audit('janela revelar')); await fechaJanela(/^Revelar$/);
R.push(await audit('relatório A/B fechado')); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(300); R.push(await audit('relatório A/B aberto'));
await tap('[data-act="home"]'); await tap('[data-act="nova"]'); setv('#fA','OCR 701'); setv('#fB','OCR 702'); setv('#fObjetivo','x'); await dobras();
await tap(btn(/^Revezamento/)); await tap(btn(/^A\/B \+ triângulo/)); await tap(document.querySelector('[data-nset]')); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
R.push(await audit('tri rodada')); await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]); const ag=document.querySelector('[data-act="agua-inicio"]'); if(ag) await tap(ag); R.push(await audit('tri mapa'));
await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]); R.push(await audit('tri entrega')); await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]); if(guiada){ R.push(await audit('tri espera')); await acerta(8); } R.push(await audit('tri prova'));
await tap(document.querySelector('.cup')); await tap('#btnConfirmar'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(); R.push(await audit('tri registrada'));
await tap('[data-act="home"]'); await tap('[data-act="historico"]'); R.push(await audit('histórico'));
let blob=null; const oc=URL.createObjectURL; URL.createObjectURL=b=>{blob=b; return oc.call(URL,b);}; const ac=HTMLAnchorElement.prototype.click; HTMLAnchorElement.prototype.click=function(){};
await tap(btn(/Baixar backup/)); HTMLAnchorElement.prototype.click=ac; URL.createObjectURL=oc;
const st=JSON.parse(await blob.text()); st.sessoes.forEach(x=>{x.id=x.id+'_c'; x.atualizadaEm=1;}); const inp=document.querySelector('#fileRestaurar'); const dt=new DataTransfer(); dt.items.add(new File([JSON.stringify(st)],'backup.json',{type:'application/json'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true})); await w(600);
R.push(await audit('janela restaurar')); await fechaJanela(/Cancelar|Nada/);
await tap('[data-act="demo"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(300); R.push(await audit('demonstração aberta'));
await tap('[data-act="home"]'); await tap('[data-act="biblioteca"]'); R.push(await audit('biblioteca')); await tap('[data-act="home"]'); await tap('[data-act="treino"]'); R.push(await audit('treino'));
/* o treino que pergunta (desde a v2.34): um exercício às cegas com troca e outro certo, e as seis perguntas de palavra */
if(window.OCRLEX.treino){
  await tap('#btnTreinar'); R.push(await audit('treino exercício')); await tap('#btnTreinoVirar'); R.push(await audit('treino copos virados')); await tap('[data-trlugar="0:1"]'); await tap('#btnTreinoOk'); R.push(await audit('treino com troca')); await tap('#btnTreinoDeNovo'); await tap('#btnTreinoVirar'); await tap('#btnTreinoOk'); R.push(await audit('treino no lugar')); await tap('#btnTreinoFim');
  await tap('#btnPalavras'); R.push(await audit('treino palavra')); await tap('[data-trdisse]'); R.push(await audit('treino palavra respondida')); await tap('#btnTreinoProx'); for(let i=0;i<5;i++){ await tap('[data-trdisse]'); await tap('#btnTreinoProx'); } R.push(await audit('treino palavras no fim')); }
/* prova em pares (desde a v2.32): com duas pessoas até o relatório, e depois sozinho, até a pausa entre um dia e outro */
const marca=async()=>{ [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await w(); };
const pares=async(modo,n,so)=>{ await tap('[data-act="home"]'); await tap('[data-act="nova"]'); setv('#fA','OCR 369'); setv('#fB','OCR 370'); setv('#fObjetivo','Mais doçura no coado'); setv('#fMudancas','carga mais quente'); await dobras(); if(so) await tap('[data-act="rm-aval"][data-i="1"]'); await tap(btn(modo)); await tap('[data-mod="dir"]'); await tap('[data-parset="'+n+'"]'); };
const tresPares=async()=>{ for(let i=0;i<3;i++){ await tap(document.querySelectorAll('.cup')[i%2]); await tap('#btnConfirmar'); } };
if(window.OCR.dirStats){
  await pares(/^Revezamento/,6); await put('OCR 369.alog','A'); await tap('#alogAplicar'); await put('OCR 370.alog','B'); await tap('#alogAplicar'); await dobras(); await marca(); R.push(await audit('configuração em pares')); await tap('#btnTravar'); R.push(await audit('par mesa'));
  await tap('#btnPreparar'); await tap('#btnAgua'); R.push(await audit('par mapa')); await tap('#btnMontado'); R.push(await audit('par entrega')); await tap('#btnProntoProvar'); if(guiada){ R.push(await audit('par espera')); await acerta(8); } R.push(await audit('par prova')); await tap('.cup'); R.push(await audit('par escolhida')); await tresPares(); R.push(await audit('par guardadas'));
  await tap('#btnProxima'); await tap('#btnPreparar'); await tap('#btnMontado'); await tap('#btnProntoProvar'); if(guiada){ R.push(await audit('par sem relógio')); await aProva(); } await tresPares(); R.push(await audit('par fim')); await tap('#btnRevelar'); await fechaJanela(/^Revelar$/); R.push(await audit('relatório em pares fechado')); await dobras(); await w(300); R.push(await audit('relatório em pares aberto'));
  await pares(/^Embaralhar/,6,true); await marca(); await tap('#btnTravar'); await tap('#btnPreparar'); if(!guiada) await tap('#btnAgua'); R.push(await audit('par mapa sozinho')); await tap('#btnMontado'); if(guiada){ R.push(await audit('par água')); await tap('#btnAgua'); await acerta(8); } await tresPares(); for(const j of [0,1,2]) await tap('[data-fundo="'+j+':'+j%2+'"]'); R.push(await audit('par fundos')); await tap('#btnFundosOk'); R.push(await audit('par descanso')); await tap('#btnParar'); R.push(await audit('início com série à espera')); await tap('[data-act="historico"]'); R.push(await audit('histórico com pares')); }
const ruins=R.slice(1).filter(x=>!/: ok$/.test(x)); return [R[0], 'ok '+(R.length-1-ruins.length)+' de '+(R.length-1)].concat(ruins); })()

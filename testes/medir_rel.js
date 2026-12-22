// mede a primeira tela do relatório aberto
(async()=>{ scrollTo(0,0); await w(250);
const q=s=>{const e=document.querySelector(s); if(!e) return '-'; const b=e.getBoundingClientRect(); return Math.round(b.top)+'→'+Math.round(b.bottom)+(b.bottom<=innerHeight?' visível':' FORA');};
return {build:document.querySelector('meta[name="ocr-build"]').content, vh:innerHeight, decisao:q('#rDecisao'), atencao:q('#rAtencao'), criar:q('#btnProximoAB'), texto:document.querySelector('#rDecisao').innerText.slice(0,160), aviso:(document.querySelector('#rAtencao')||{}).innerText||'' };
})()

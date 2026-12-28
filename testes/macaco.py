"""O macaco: toca, digita e volta atrás ao acaso, milhares de vezes, e a cada passo confere o que nunca pode quebrar.

É o roteiro macaco de testes/rodar.py. O sorteio é fixo por semente: a mesma falha volta com a mesma semente, e o rastro diz o que foi tocado.
Em toda tela: um título só, nada fora da borda, a ação à vista (a auditoria inteira nas primeiras visitas de cada tela) e nenhum erro no console.
Na prova: os códigos das torras não estão na tela nem no HTML. Nos dados: ficha travada não muda, a fase gravada é o termo inteiro da lista,
a conclusão só existe depois de revelar e sessão só some quando se apaga. Sozinho, a torra de cada lado só entra pelo que se leu no fundo, e a hora de provar não chega antes dos 8 min sem deixar escrito. Andar pela ficha, travá-la, sair do app e voltar ou recarregar não tira nada
do que está escrito nela. Na prova em pares: a resposta dada não some nem muda, a letra é a da xícara escolhida e, sozinho, só entra depois de virar.
"""
import asyncio
from direcional import JEITO
from toques import PREPARA

# as sementes dos pares começam com uma série travada, e outra quando ela acaba: ao acaso, quase nunca se chega lá
SERIE = """async modo=>{ const t=localStorage.getItem('triangulo_ocr_v3'); if((t?JSON.parse(t).sessoes:[]).some(s=>s.status==='pares')) return; const h=document.querySelector('.cab [data-act="home"]'); if(!document.querySelector('[data-act="nova"]')&&h){ await tap(h); const d=btn(/^Descartar/); if(d) await tap(d); }
  await monta(new RegExp('^'+modo), modo==='Embaralhar'?['Ana']:['Ana','Bruno'], 6, 'mais doçura'); await tap('#btnTravar'); }"""

SORTE = """(()=>{ let a=%d; const r=()=>{ a=a+0x6D2B79F5|0; let t=Math.imul(a^a>>>15,1|a); t=t+Math.imul(t^t>>>7,61|t)^t; return ((t^t>>>14)>>>0)/4294967296; };
  crypto.getRandomValues=v=>{ for(let i=0;i<v.length;i++) v[i]=Math.floor(r()*4294967296); return v; }; window.sorte=r; window.print=()=>{}; URL.createObjectURL=()=>'#'; })()"""

# o que está nas fichas em andamento, gravado na hora, e o que se perdeu entre um momento e outro
FICHAS = r"""()=>{ const T=JSON.stringify, V=Object.values; window.lefichas=()=>{ window.dispatchEvent(new Event('pagehide')); const t=localStorage.getItem('triangulo_ocr_v3'); return (t?JSON.parse(t).sessoes:[]).flatMap(s=>((s.desc&&s.desc.fichas)||[]).map(f=>[s.id+' '+f.avaliador+' '+f.criadaEm,f])); };
  const cheia=f=>V(f.livre).concat(V(f.esfriar),V(f.fria||{}),V(f.aromas||{}).flatMap(V),f.preferencia.justificativa).some(t=>String(t||'').trim())||f.preferencia.escolha!=null||f.descritores.length>0||!!f.retrogosto||!!f.conferidas||[0,1].some(p=>f.sinais[p].estado!=='nao_avaliado'||V(f.eixos[p]).some(c=>c.estado!=='nao_avaliado')), falta=(a,b)=>a.some(x=>!b.some(y=>T(x)===T(y)));
  window.perdeu=(antes,depois)=>{ const D=new Map(depois); for(const [k,f] of antes){ if(f.travada||!cheia(f)) continue; const g=D.get(k); if(!g) return 'ficha com conteúdo sumiu'; const q=['livre','aromas','eixos','esfriar','fria','preferencia','retrogosto','conferidas'].find(c=>T(f[c])!==T(g[c]))||(falta(f.descritores,g.descritores)?'descritores':[0,1].some(p=>falta(f.sinais[p].itens,g.sinais[p].itens))?'sinais':''); if(q) return 'a ficha perdeu '+q; } return ''; }; }"""

MACACO = r"""async([n,volta])=>{ const ANDA=/^(livre-ok|ficha-passo|ficha-ok|voltar-ficha|desc-pronto|desc-montado|desc-remontar|desc-voltar-mapa|desc-ver-mapa|desc-agua-inicio|zerar|acertar|acerto-ok|aromas|provar|provar-ja-ok|sem-relogio|com-relogio|morna|lex-abrir|lex-fechar|travar-ficha)$/; const r=window.sorte, um=l=>l[Math.floor(r()*l.length)], A='ZQA1', B='ZQB2', ruins=[], rastro=window.rastro=window.rastro||[], M=window.visto=window.visto||{}, F=window.fichas=window.fichas||{};
  const PROVA=/^(Cheire |Espere a infusão|Quebre a crosta|Tire a espuma|Primeira prova|Sirva a água|Sua ficha|Continuar a ficha|Acidez, doçura|Finalização, compl|Descritores, do|Sinais obs|Qual xícara|Resposta registrada|Ficha de .+ travada|Entregue o aparelho|Par \d de 3|Levante as três|Respostas guardadas)/, FORA=/^(alog-escolher|exp-|exportar-tudo|baixar-bruto|restaurar$|recarregar)/, CODIGO=['','',' carga alta, gás cedo','-lote/terreiro'], TXT=['','x','doce, com fim seco','um texto bem mais comprido do que o campo mostra de uma vez, para ver se quebra','caramelo/rapadura/melado','<b>7</b> & "aspas"','0,5'];
  const dif=(m)=>{ ruins.push(m+' · '+rastro.slice(-6).join(' › ')); }; let antes=null;
  for(let i=0;i<n&&ruins.length<4;i++){
    /* sai pelo topo e volta por "Retomar", como quem troca de aplicativo no meio da prova */
    if(r()<.05&&!document.querySelector('.modal .box')&&document.querySelector('#app h1').textContent!=='Nova comparação'){ const a=lefichas(); document.querySelector('#btnHome').click(); await w(5); const b=document.querySelector('#app [data-act="retomar"]'); if(b) b.click(); await w(5); rastro.push('saiu e voltou'); const q=perdeu(a,lefichas()); if(q) dif(q); continue; }
    const caixa=document.querySelector('.modal .box'), raiz=caixa||document.querySelector('#app'), els=[...raiz.querySelectorAll('button,summary,input,select,textarea,[role=radio],svg [role=button]')].filter(e=>e.checkVisibility({visibilityProperty:true})&&!e.disabled&&!e.matches('.sr-only,[type=file]')&&!FORA.test(e.dataset.act||''));
    if(!caixa&&r()<.02) els.push(...document.querySelectorAll('#topbar button')); const vazio=els.filter(e=>/^(fA|fB|fObjetivo|fAval|fPreparador)$/.test(e.id)&&!e.value), prim=els.filter(e=>e.matches('.btn.primary')), marca=els.filter(e=>e.dataset.bench!=null&&!e.checked);
    let e=vazio.length&&r()<.6?um(vazio):marca.length&&r()<.4?um(marca):prim.length&&r()<.35?um(prim):um(els); if(!e){ rastro.push('Esc'); document.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true})); await w(5); continue; }
    if(e.dataset.act==='home'&&r()<.7) continue;
    rastro.push((e.dataset.act||e.id||e.getAttribute('aria-label')||e.textContent.trim().replace(/\s+/g,' ')||e.tagName).slice(0,26));
    if(e.type==='range'){ e.value=Math.floor(r()*11); e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); }
    else if(e.tagName==='SELECT'){ e.selectedIndex=Math.floor(r()*e.options.length); e.dispatchEvent(new Event('change',{bubbles:true})); }
    else if(e.matches('textarea,input:not([type=checkbox],[type=radio])')){ e.focus(); e.value=e.id==='fA'?A+um(CODIGO):e.id==='fB'?B+um(CODIGO):e.id==='fObjetivo'?'mais doçura':e.id==='fAval'?um(['Ana','Bruno','Caio','Ana','Maria Fernanda de Vasconcelos']):e.id==='fPreparador'?um(['Dora','Ana']):e.type==='number'?String(Math.floor(r()*40)):um(TXT); e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); if(r()<.4) e.dispatchEvent(new KeyboardEvent('keydown',{key:'Enter',bubbles:true,cancelable:true})); }
    else { const a=ANDA.test(e.dataset.act||'')?lefichas():null; if(e.click) e.click(); else e.dispatchEvent(new MouseEvent('click',{bubbles:true})); if(a){ await w(5); const q=perdeu(a,lefichas()); if(q) dif(q); } }
    await w(r()<.1?30:0);
    const app=document.querySelector('#app'), h=[...app.querySelectorAll('h1')], tit=h[0]?h[0].textContent.trim().replace(/\s+/g,' '):'', cx=document.querySelector('.modal .box'), k=(cx?'janela '+((cx.querySelector('h2')||{}).textContent||'?'):tit);
    if(h.length!==1) dif('títulos: '+h.length); const dw=document.documentElement; if(dw.scrollWidth>dw.clientWidth+1) dif('página de '+dw.scrollWidth+' em '+dw.clientWidth+' em "'+k+'"');
    if(PROVA.test(tit)&&(app.outerHTML+(cx?cx.outerHTML:'')).match(A+'|'+B)) dif('código da torra na prova, em "'+k+'"');
    if(/^(Par \d de 3|Levante as três|Respostas guardadas|Sirva a água nas seis)/.test(tit)&&/(mais|menos) doçura/i.test(app.outerHTML)) dif('a direção esperada na prova, em "'+k+'"');
    if((M[k]=(M[k]||0)+1)<=3){ window.rolei=true; const a=audit(k); if(!/: ok$/.test(a)&&!/^[^:]*: ação fora da tela/.test(a)||/ação fora/.test(a)&&!cx&&scrollY<2) dif(a); }
    const t=localStorage.getItem('triangulo_ocr_v3'); if(t!==antes){ antes=t; const S=t?JSON.parse(t).sessoes:[]; const ids=new Set(S.map(s=>s.id));
      for(const id in F) if(!ids.has(id)){ if(!rastro.slice(-40).some(x=>/^apagar-ok/.test(x))) dif('sessão sumiu'); delete F[id]; }
      for(const s of S){ const g=F[s.id]=F[s.id]||{}; if(s.conclusao&&!(s.desc&&s.desc.revelada)&&!(s.tri&&s.tri.revelado)&&!(s.dir&&s.dir.revelado)) dif('conclusão antes de revelar');
        if(s.dir){ const P=g.pares=g.pares||{}; s.dir.mesas.forEach((m,i)=>{ const a=P[i]||[], v=m.resp.map(x=>[x.pos,x.t,x.letra]); if(v.length<a.length||a.some((x,j)=>x[0]!==v[j][0]||x[1]!==v[j][1]||x[2]&&x[2]!==v[j][2])) dif('resposta do par mudou, na mesa '+(i+1)); P[i]=v;
          if(s.modo!=='solo'&&m.resp.some((x,j)=>x.letra!==OCR.ladoDe(m,j)[x.pos])) dif('a letra não é a da xícara escolhida, na mesa '+(i+1)); if(s.modo==='solo'&&!m.fim&&v.some(x=>x[2])) dif('letra antes de virar, na mesa '+(i+1)); }); }
        for(const f of (s.desc&&s.desc.fichas)||[]){ if(s.modo==='solo'&&!f.alocacao!==!!(f.ladoPendente||!f.travada)&&!s.demo) dif('sozinho, a torra de cada lado sem ninguém ter lido o fundo: '+JSON.stringify([f.alocacao,f.ladoPendente,!!f.travada]));
          if(f.minInicio!=null&&f.minInicio<8&&f.liberada==null&&OCR.imersao(s.preparo.metodo)&&!((s.desc.sorteios||[]).some(x=>x.acerto))) dif('provou aos '+f.minInicio+' min sem ter liberado');
          const x=[...f.descritores,...f.sinais[0].itens,...f.sinais[1].itens].find(i=>i.fase&&!OCRAN.FASES.includes(i.fase)); if(x) dif('fase gravada fora da lista: '+x.fase); if(!f.travada) continue; const q=f.avaliador+f.criadaEm, v=JSON.stringify([f.livre,f.aromas,f.eixos,f.descritores,f.esfriar,f.fria,f.sinais,f.preferencia,f.travadaEm,f.retrogosto,f.conferidas]); if(g[q]&&g[q]!==v) dif('ficha travada mudou: '+q); g[q]=v; } } } }
  return {ruins, telas:Object.keys(M).length, passos:rastro.length, sessoes:Object.keys(F).length, fichas:Object.values(F).reduce((n,g)=>n+Object.keys(g).filter(k=>k!=='pares').length,0), pares:Object.values(F).flatMap(g=>Object.values(g.pares||{})).reduce((n,v)=>n+v.length,0), M, F, rastro:rastro.slice(-60)}; }"""

async def macaco(nav, url, Tela, casos=((1, 390, 844, None), (2, 320, 640, None), (3, 768, 1024, None), (4, 844, 390, None), (5, 390, 844, 32), (6, 390, 844, None, 'Embaralhar'), (7, 768, 1024, None, 'Revezamento')), voltas=5, passos=260):
    async def um(semente, l, a, fonte, serie=None):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; ruins, r, fichas = [], {'M': {}, 'F': {}, 'rastro': []}, []
            for v in range(voltas):   # a cada volta, recarrega no ponto em que estiver: o app retoma de onde parou
                await t.pg.add_init_script(SORTE % (semente * 1000 + v)) if v == 0 else None
                await t.abre(); await t.js("([M,F,rastro])=>{ window.visto=M; window.fichas=F; window.rastro=rastro.concat('recarregou'); }", [r['M'], r['F'], r['rastro']]); await t.js(FICHAS)
                q = await t.js("a=>perdeu(a,lefichas())", fichas); ruins += ['ao recarregar: %s · %s' % (q, ' › '.join(r['rastro'][-6:]))] if q else []
                if serie: await t.js(PREPARA); await t.js(JEITO); await t.js(SERIE, serie)
                r = await t.js(MACACO, [passos, v]); ruins += r['ruins']; fichas = await t.js("lefichas()")
                if ruins: break
            t.ok('semente %d, %d×%d%s: %d toques, %d telas e janelas, %s' % (semente, l, a, ' com letra a 200 %' if fonte else '', voltas * passos, r['telas'], '%d pares respondidos' % r['pares'] if serie else '%d fichas travadas' % r['fichas']), not ruins and not t.erros and r['telas'] > 12 and (not serie or r['pares'] >= 12), ' | '.join(ruins + t.erros)[:1500])
            return t.saida
    return sum(await asyncio.gather(*[um(*c) for c in casos]), [])

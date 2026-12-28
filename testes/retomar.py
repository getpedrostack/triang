"""Sair do app no meio de uma ficha não perde o que a pessoa escreveu.

retomar: sozinho, em dupla, com triângulo antes, com preparador e no revezamento. Em cada passo da ficha, e também com a montagem reaberta,
recarrega a página e depois sai pelo Início e volta por "Retomar": o que estava escrito continua lá e a ação principal leva de volta ao mesmo passo.
"""
import asyncio
from toques import PREPARA

AJUDA = r"""()=>{ window.h1=()=>document.querySelector('#app h1').textContent.replace(/\s+/g,' ').trim(); window.visivel=s=>[...document.querySelectorAll(s)].find(e=>e.checkVisibility());
  window.escrito=async()=>{ await w(480); const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], v=o=>Object.entries(o).filter(([,c])=>c.estado!=='nao_avaliado').map(([k,c])=>k+' '+c.v).join(','), livre=s.desc.fichas.filter(f=>!f.travada).slice(-1)[0];
    return livre?JSON.stringify([livre.avaliador,livre.aromas||{},livre.livre,v(livre.eixos[0]),v(livre.eixos[1]),livre.descritores.map(d=>d.pos+' '+d.termo),[0,1].map(p=>livre.sinais[p].itens.map(x=>x.sinal)),livre.preferencia.escolha]):'nenhuma ficha'; };
  /* da tela de quem prepara até a ficha, só pela ação principal */
  window.ateFicha=async(fim)=>{ for(let i=0;i<5&&h1()!==fim&&!aVista('#bancada');i++){ const b=visivel('#app .btn.primary'); if(!b||b.disabled) break; await tap(b); } return h1(); };
  window.triangulos=async()=>{ for(let i=0;i<40&&!visivel('#btnIrDescritiva');i++){ await aProva(); const c=visivel('.cup'); if(c) await tap(c); await tap(visivel('#app .btn.primary')); } await tap('#btnIrDescritiva'); await tap('#btnDescVerMapa'); }; }"""
LIVRE = "Cheire o pó das duas"
MODOS = [('sozinho', "nova(/^Embaralhar/,/^Comparação cega/,[])", ''), ('dupla que embaralha', "nova(/^Embaralhar/,/^Comparação cega/,['Ana','Bruno'])", "tap('#btnDescVerMapa')"),
         ('sozinho com triângulo antes', "nova(/^Embaralhar/,/^A\\/B \\+ triângulo/,[])", 'triangulos()'), ('com preparador', "(async()=>{ await nova(/^Preparador dedicado/,/^Comparação cega/,['Ana']); setv('#fPreparador','Carla'); await w(); })()", "tap('#btnDescVerMapa')"),
         ('revezamento', "nova(/^Revezamento/,/^Comparação cega/,['Ana','Bruno'])", "tap('#btnDescVerMapa')")]
PASSOS = [("cheiro do pó", "(async()=>{ setv('#seco0','castanha'); setv('#seco1','feno'); await w(); })()", "aProva()"),
          ("primeira prova", "(async()=>{ setv('#livre0','caramelo'); setv('#livre1','seco no fim'); await w(); })()", "aFicha()"),
          ("réguas", "(async()=>{ setv('#ax_0_acidez','7'); setv('#ax_1_corpo','4'); await w(); })()", "(async()=>{ await tap(prox()); await tap(prox()); })()"),
          ("descritores", "anotaTermo('mel')", "tap(prox())"),
          ("sinais", "tap('[data-sinal]')", "tap('#btnFichaOk')"), ("escolha", "tap('[data-pref=\"1\"]')", None)]

async def retomar(nav, url, Tela, modos=MODOS):
    async def um(nome, monta, abre_mapa):
        async with Tela(nav, url, 390, 844) as t:
            async def recarrega(): await t.abre(); await t.js(PREPARA); await t.js(AJUDA)
            inicio = lambda: t.js("(async()=>{ await tap('[data-act=\"home\"]'); await tap('#btnRetomar'); })()"); fora = []
            await recarrega(); await t.js("x=>eval(x)", monta); await t.js("tap('#btnTravar')")
            if abre_mapa: await t.js("x=>eval(x)", abre_mapa)
            await t.js("ateFicha('%s')" % LIVRE)
            for passo, escreve, segue in PASSOS:
                await t.js("x=>eval(x)", escreve); titulo, antes = await t.js('h1()'), await t.js('escrito()')
                for como, sai in (('recarregar', recarrega), ('Início e Retomar', inicio)):
                    for mapa in (False, True):
                        if mapa:   # quem montou reabre o mapa no meio da ficha, para iniciar o relógio que esqueceu
                            await inicio()
                            if not await t.js("(async()=>{ const b=visivel('#btnDescVoltarMapa'); if(b) await tap(b); return !!b; })()"):
                                await t.js("ateFicha(%r)" % titulo)
                                if not await t.js("(async()=>{ const b=visivel('#btnRemontar'); if(b) await tap(b); return !!b; })()"): continue
                        await sai(); depois = await t.js('escrito()'); onde = '%s, %s%s' % (passo, como, ' com a montagem aberta' if mapa else '')
                        if depois != antes: fora.append('%s: %s → %s' % (onde, antes, depois)); break
                        volta = await t.js("ateFicha(%r)" % titulo)
                        if volta != titulo: fora.append('%s: não volta a "%s", fica em "%s"' % (onde, titulo, volta)); break
                    if fora: break
                if fora: break
                if segue: await t.js("x=>eval(x)", segue)
            t.ok('%s: sair do app em qualquer passo não apaga a ficha' % nome, not fora, ' · '.join(fora)); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(*[um(*m) for m in modos]), [])

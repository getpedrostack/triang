"""Nova comparação: a ação à vista, o que falta escrito no botão, a recusa junto dele e o que veio da última sessão recolhido.

São os roteiros configurar390 e configurar768 de testes/rodar.py.
"""
import asyncio, urllib.parse, urllib.request
import rodar

# o que a pessoa vê: a linha do botão, as duas dobras do que se repete, a recusa, o foco e o tamanho da tela
VE = r"""()=>{ const q=s=>document.querySelector(s), tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():'', dobra=k=>{ const e=q('[data-key="setup-'+k+'"]'); return e?{aberta:e.open,resumo:tx(e.querySelector('summary small'))}:null; };
  const livre=e=>{ if(!e) return false; const r=e.getBoundingClientRect(), b=q('.acts-fixas'), cima=q('#topbar').getBoundingClientRect().bottom, baixo=b&&getComputedStyle(b).position==='sticky'&&!b.contains(e)?b.getBoundingClientRect().top:innerHeight; return r.top>=cima-1&&r.bottom<=baixo+1; }, e=q('#setupErr'), f=document.activeElement;
  return { h1:tx(q('#app h1')), falta:tx(q('#setupFalta')), travar:livre(q('#btnTravar')), quem:dobra('quem'), comparar:dobra('comparar'), recusa:e&&e.checkVisibility()?tx(e):'', recusaLivre:livre(e), foco:f&&f.id, focoLivre:livre(f), y:Math.round(scrollY),
    alto:document.documentElement.scrollHeight, palavras:(q('#app').innerText.match(/[\p{L}\d]+/gu)||[]).length }; }"""
CONFERE = "async()=>{ for(const c of document.querySelectorAll('#app [data-bench]')) if(!c.checked) c.click(); await w(); }"
NOVA = "async([a,b])=>{ if(!document.querySelector('[data-act=\"nova\"]')) await tap('[data-act=\"home\"]'); await tap('[data-act=\"nova\"]'); setv('#fA',a); setv('#fB',b); setv('#fObjetivo','mais doçura'); await w(); }"

ESPERA = 20000   # ms. Com o processador 15 vezes mais lento o toque leva 2,4 s; na bateria, com o computador ocupado, 4 s já não bastaram

async def arquivos(nav, url, l, a):
    """importar, trocar e remover um .alog tocando nos botões, com a janela de escolher arquivo do navegador: na configuração e no relatório"""
    async with rodar.Tela(nav, url, l, a) as t:
        le = lambda nome: urllib.request.urlopen(url + '/logs/' + urllib.parse.quote(nome)).read(); no = lambda onde, act, L: '[data-act="%s"][data-l="%s"][data-alvo="%s"]' % (act, L, onde)
        async def toca(q): await t.pg.wait_for_timeout(760); await t.pg.locator(q).first.click(timeout=ESPERA)
        async def escolhe(onde, L, nome):
            """toca no botão, escolhe o arquivo na janela do navegador e aceita a prévia; devolve o nome do arquivo que ficou escrito"""
            await t.pg.wait_for_timeout(760)
            try:
                async with t.pg.expect_file_chooser(timeout=ESPERA) as fc: await t.pg.locator(no(onde, 'alog-escolher', L)).first.click(timeout=ESPERA)
            except Exception: return 'a janela de arquivos não abriu'
            await (await fc.value).set_files({'name': nome, 'mimeType': 'application/octet-stream', 'buffer': await asyncio.to_thread(le, nome)}); await t.pg.wait_for_selector('#alogAplicar'); await toca('#alogAplicar'); await t.js('w(200)'); return await t.js("q=>{ const e=document.querySelector(q); return e?e.parentElement.querySelector('span').firstChild.textContent:'sem arquivo'; }", no(onde, 'alog-remover', L))
        async def remove(onde, L):
            """toca no x e confirma; devolve se a janela abriu e se o botão de importar voltou"""
            await toca(no(onde, 'alog-remover', L)); await t.js('w(200)'); abriu = await t.js("!!document.querySelector('.modal #btnAlogRmOk')")
            if abriu: await toca('#btnAlogRmOk'); await t.js('w(200)')
            return abriu, await t.js("q=>!document.querySelector(q)", no(onde, 'alog-remover', L))
        await t.abre(); await t.js(NOVA, ['OCR 349', 'OCR 350']); await t.js('dobras()'); r = [await escolhe('draft', 'A', 'OCR 349.alog'), await escolhe('draft', 'B', 'OCR 351.alog'), await escolhe('draft', 'B', 'OCR 350.alog')]
        t.ok('na configuração, o botão abre a janela de arquivos, e “Trocar” troca', r == ['OCR 349.alog', 'OCR 351.alog', 'OCR 350.alog'], r)
        if r[0] != 'OCR 349.alog': return t.saida
        r = await remove('draft', 'B'); t.ok('e o x remove, depois de perguntar', r == (True, True), r)
        await t.js("""async()=>{ await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega/)); }"""); await t.js(CONFERE); await t.js("""async()=>{ await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); for(let i=0;i<3;i++) await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref="0"]'); await tap('#btnTravarFicha'); await tap('[data-lado="0"]'); await tap('#btnLadoOk'); await tap('#btnRevelar'); await tap(btn(/^Revelar$/)); document.querySelectorAll('#app details').forEach(d=>d.open=true); }""")
        r = await escolhe('sessao', 'B', 'OCR 350.alog'); t.ok('no relatório, o botão também abre a janela de arquivos', r == 'OCR 350.alog', r)
        await t.js("()=>document.querySelectorAll('#app details').forEach(d=>d.open=true)"); r = await remove('sessao', 'B') if r == 'OCR 350.alog' else r; t.ok('e o x remove', r == (True, True), r); t.ok('.alog, console sem erros', not t.erros, t.erros); return t.saida

async def configurar(nav, url, l, a, alto):
    return sum(await asyncio.gather(preencher(nav, url, l, a, alto), arquivos(nav, url, l, a)), [])

async def preencher(nav, url, l, a, alto):
    """alto: até onde a configuração repetida pode ir, em px (na v2.25 passava de 3.000 no celular e de 2.700 no tablet)"""
    async with rodar.Tela(nav, url, l, a) as t:
        ve = lambda: t.js(VE); await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); v = await ve()
        t.ok('primeira vez: tudo aberto, com a ação à vista', v['travar'] and v['quem'] is None and v['comparar'] is None, v)
        t.ok('o botão diz o que falta', v['falta'] == 'Falta: códigos, objetivo e mais 2', v['falta'])
        await t.js("async()=>{ setv('#fA','OCR 801'); await w(); }"); v = await ve(); t.ok('e acompanha o que se digita', v['falta'] == 'Falta: código de B, objetivo e mais 2', v['falta'])

        await t.js("async()=>{ scrollTo(0,300); await w(); }"); y = (await ve())['y']; await t.js("tap('#btnTravar')"); v = await ve()
        t.ok('a recusa sai junto do botão e recebe o foco', v['recusa'].startswith('Informe os códigos') and v['recusaLivre'] and v['travar'] and v['foco'] == 'setupErr', v)
        t.ok('sem mover a página', y == 300 and v['y'] == y, [y, v['y']])
        await t.js("tap('[data-act=\"ir-falta\"]')"); v = await ve(); t.ok('"Ir para" leva ao campo que falta, livre das barras', v['foco'] == 'fB' and v['focoLivre'], v)
        await t.js("async()=>{ setv('#fB','OCR 802'); await w(); }"); v = await ve(); t.ok('digitar apaga a recusa', v['recusa'] == '', v['recusa'])
        # nome digitado e ainda não adicionado: entra na lista ao mexer noutra escolha, Enter adiciona e travar leva junto
        nomes = lambda: t.js("[...document.querySelectorAll('#app .chip')].map(c=>c.textContent.trim())"); digitado = lambda: t.js("document.querySelector('#fAval').value")
        await t.js("async()=>{ setv('#fObjetivo','mais doçura'); setv('#fAval','Ana'); await tap(btn(/^Revezamento/)); }"); t.ok('mudar outra escolha põe na lista o nome que ficou no campo', [await nomes(), await digitado()] == [['Ana'], ''], [await nomes(), await digitado()])
        await t.js("async()=>{ const x=document.querySelector('[data-act=\"rm-aval\"]'); if(x) await tap(x); setv('#fAval','Ana'); await w(); }"); await t.pg.press('#fAval', 'Enter'); await t.js('w()'); t.ok('Enter adiciona o nome e o campo fica pronto para o próximo', [await nomes(), await digitado(), (await ve())['foco']] == [['Ana'], '', 'fAval'], [await nomes(), await digitado(), (await ve())['foco']])
        await t.js("async()=>{ setv('#fAval','Bruno'); await tap('#btnTravar'); }"); v = await ve(); t.ok('travar leva junto o nome que ficou digitado', await nomes() == ['Ana', 'Bruno'] and v['recusa'].startswith('Confira o lembrete'), [await nomes(), v['recusa']])
        t.ok('por fim, só o lembrete', v['falta'] == 'Falta: lembrete', v['falta'])
        # o que falta conta o nome digitado e ainda não adicionado, porque travar conta; e as linhas das dobras acompanham o que se digita dentro delas
        await t.js("async()=>{ await tap([...document.querySelectorAll('[data-act=\"rm-aval\"]')].pop()); setv('#fAval','Carla'); await w(); }"); v = await ve(); t.ok('nome digitado e não adicionado não é falta', 'avaliadores' not in v['falta'], v['falta'])
        await t.js("async()=>{ await tap(btn(/^Preparador dedicado/)); setv('#fPreparador','Carla'); await w(); }"); v = await ve(); t.ok('quem prepara com o nome de quem prova é falta antes de travar', 'quem prepara' in v['falta'], v['falta'])
        await t.js("async()=>{ setv('#fPreparador',''); await tap([...document.querySelectorAll('[data-act=\"rm-aval\"]')].pop()); await tap(btn(/^Revezamento/)); setv('#fAval','Bruno'); await tap('#btnAddAval'); setv('#p_dose','9 g'); await w(); }"); r = await t.js("document.querySelector('[data-key=\"setup-preparo\"] summary small').textContent"); t.ok('a linha do preparo acompanha o que se digita', r.startswith('9 g'.replace(' ', '\u00a0')), r); await t.js("setv('#p_dose','8,25 g')")
        await t.js(CONFERE); v = await ve(); t.ok('nada falta: o botão diz só o que faz', v['falta'] == '' and await t.js("document.querySelector('#btnTravar').textContent.trim()") == 'Travar plano e começar', v['falta'])
        lembrete = lambda: t.js("[...document.querySelectorAll('.bench label')].map(e=>[e.textContent.trim(),e.querySelector('input').checked])"); l1 = await lembrete(); await t.js("tap(btn(/^Só triângulo/))"); l2 = await lembrete()
        t.ok('o lembrete fala das posições deste modo, e o que mudou nele volta a pedir conferência', l1[0] == ['Posições 1 e 2 marcadas na mesa', True] and l2[0] == ['Posições 1, 2 e 3 marcadas na mesa', False] and l1[1:] == l2[1:], [l1[0], l2[0]]); await t.js(r"tap(btn(/^Comparação cega A\/B/))"); await t.js(CONFERE)
        await t.js("tap('#btnTravar')"); v = await ve(); t.ok('com mais gente, a ficha pergunta quem preenche', v['h1'] == 'Ficha descritiva cega', v['h1'])
        barra = await t.js("()=>({alto:document.querySelector('#topbar').offsetHeight, etapas:[...document.querySelectorAll('#stages li')].filter(e=>e.checkVisibility()).length, inicio:document.querySelector('#btnHome').checkVisibility(), ajuda:document.querySelector('#helpBtn').checkVisibility()})")
        t.ok('a barra do topo é uma linha só, com as quatro etapas, o início e a ajuda', barra['alto'] <= 65 and barra['etapas'] == 4 and barra['inicio'] and barra['ajuda'], barra)

        # a segunda vez: o que se repete chega recolhido, com o valor à vista
        await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"nova\"]'); }"); v = await ve()
        t.ok('o que veio da última sessão chega recolhido, com o que vale escrito', v['quem'] == {'aberta': False, 'resumo': 'Ana e Bruno · revezamento'} and not (v['comparar'] or {'aberta': 1})['aberta'] and v['comparar']['resumo'].startswith('Comparação cega A/B · '), [v['quem'], v['comparar']])
        t.ok('a configuração repetida tem %d px e %d palavras' % (v['alto'], v['palavras']), v['alto'] <= alto and v['palavras'] <= 230, 'limites: %d px e 230 palavras' % alto)
        await t.js("async()=>{ await dobras(); await tap(btn(/^Embaralhar/)); }"); v = await ve(); t.ok('mudar dentro da dobra não a fecha, e o resumo acompanha', v['quem'] == {'aberta': True, 'resumo': 'Ana e Bruno · embaralhar sem olhar'}, v['quem'])
        await t.js("""async()=>{ await tap(btn(/^Revezamento/)); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); setv('#fA','OCR 803'); setv('#fB','OCR 804'); setv('#fObjetivo','x'); const d=document.querySelector('[data-key="setup-quem"]'); if(d) d.open=false; await w(); await tap('#btnTravar'); }"""); v = await ve()
        t.ok('a recusa fala do que está recolhido', v['recusa'].startswith('No revezamento são precisos') and not (v['quem'] or {'aberta': 1})['aberta'], v); await t.js("tap('[data-act=\"ir-falta\"]')"); v = await ve(); t.ok('e "Ir para" abre a dobra', (v['quem'] or {}).get('aberta') and v['foco'] == 'fAval' and v['focoLivre'], v)

        # a opção que a recusa recomenda aparece junto do campo, fora da barra; e a linha da dobra acompanha o nome de quem prepara
        r = await t.js("()=>{ const e=document.querySelector('[data-modo=solo]').getBoundingClientRect(), b=document.querySelector('.acts-fixas').getBoundingClientRect(); return [Math.round(e.top), Math.round(e.bottom), Math.round(b.top)]; }"); t.ok('"Ir para" mostra também a opção que a recusa recomenda', r[0] >= 0 and r[1] <= r[2] + 1, r)
        await t.js("async()=>{ await tap(btn(/^Preparador dedicado/)); setv('#fPreparador','Carla'); await w(); }"); v = await ve(); t.ok('a linha da dobra diz quem prepara enquanto se digita', v['quem']['resumo'].endswith('Carla prepara'), v['quem']); await t.js("async()=>{ setv('#fPreparador','Carla \"Cá\"'); await w(); }"); v = await ve(); t.ok('com as aspas da tela, como no resto', v['quem']['resumo'].endswith('Carla “Cá” prepara'), v['quem']); await t.js("async()=>{ setv('#fPreparador','Carla'); await w(); }"); await t.js("async()=>{ setv('#fPreparador',''); await tap(btn(/^Revezamento/)); }")

        # com triângulo, o plano é escolha de cada sessão: a dobra dele já chega aberta e não se fecha ao escolher
        await t.js("""async()=>{ for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Só triângulo/)); await tap(document.querySelector('[data-nset]')); }"""); await t.js(CONFERE); await t.js("tap('#btnTravar')")
        await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"nova\"]'); }"); v = await ve(); t.ok('com triângulo, a dobra do plano chega aberta', not v['quem']['aberta'] and v['comparar']['aberta'] and 'escolha o plano' in v['comparar']['resumo'], [v['quem'], v['comparar']])
        await t.js("async()=>{ await tap(document.querySelector('[data-nset]')); }"); v = await ve(); t.ok('escolher o plano não a fecha', v['comparar']['aberta'] and 'escolha' not in v['comparar']['resumo'], v['comparar'])

        # sozinho: travar abre a montagem direto, com saída, e recarregar volta a ela sem sortear de novo
        await t.js("tap('[data-act=\"home\"]')"); await t.js(NOVA, ['OCR 805', 'OCR 806']); await t.js("""async()=>{ await dobras(); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega A\\/B/)); }"""); await t.js(CONFERE); await t.js("tap('#btnTravar')")
        s = (await t.store())['sessoes'][-1]; v = await ve(); f = s['desc']['fichas']
        t.ok('sozinho: travar abre a montagem direto', v['h1'] == 'Monte as duas xícaras' and len(f) == 1 and f[0]['avaliador'] == 'Você' and f[0]['montadaPor'] == 'embaralhada sem olhar' and len(s['desc']['sorteios']) == 1, [v['h1'], f])
        t.ok('com saída: apagar a sessão', await t.js("!!document.querySelector('#btnApagar')"))
        await t.abre(); s2 = (await t.store())['sessoes'][-1]; v = await ve(); t.ok('recarregar volta à montagem, com o mesmo sorteio', v['h1'] == 'Monte as duas xícaras' and s2['desc']['alocacao'] == s['desc']['alocacao'] and len(s2['desc']['fichas']) == 1 and len(s2['desc']['sorteios']) == 1, [v['h1'], len(s2['desc']['fichas'])])

        # "Criar próximo A/B" também repete quem prova e o modo: a mesma dobra, dizendo de onde veio
        await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"demo\"]'); await tap('#btnProximoAB'); }"); v = await ve(); de = await t.js("(document.querySelector('[data-key=\"setup-quem\"]')||document.body).closest('section,body').textContent")
        t.ok('o próximo A/B recolhe o que repete e diz de qual comparação', v['h1'] == 'Nova comparação' and v['quem'] and not v['quem']['aberta'] and ' × ' in de[:120], [v['quem'], de[:120]])
        # o mesmo nome escrito com outra caixa, ou sem o acento, não vira outra pessoa: quem monta não prova, e a conta de pessoas divide as rodadas
        r = await t.js("""async()=>{ await dobras(); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); for(const n of ['Zoé','zoe ','ZOÉ','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } const nomes=[...document.querySelectorAll('#app .chip')].map(e=>e.firstChild.textContent.trim());
          await tap(btn(/^Preparador dedicado/)); setv('#fPreparador','bruno'); setv('#fB','OCR 990'); await tap('#btnTravar'); const e=document.querySelector('#setupErr'); return { nomes, recusa:e?e.textContent:'', tela:document.querySelector('#app h1').textContent }; }""")
        t.ok('o mesmo nome com outra caixa ou sem acento é a mesma pessoa', r['nomes'] == ['Zoé', 'Bruno'], r); t.ok('e quem prova não entra como quem prepara por causa da caixa', r['tela'] == 'Nova comparação' and 'não pode estar entre' in r['recusa'], r)
        t.ok('console sem erros', not t.erros, t.erros)
    async with rodar.Tela(nav, url, l, a) as p:
        p.saida = t.saida   # se este trecho parar no meio, o que já passou continua no relato
        # quem está no campo e ainda não foi adicionado conta também nos planos do triângulo: travado, o número de rodadas não muda mais
        nomes = lambda: p.js("[...document.querySelectorAll('#app .chip')].map(c=>c.textContent.trim())"); planos = lambda: p.js("[...document.querySelectorAll('[data-nset]')].map(e=>Number(e.dataset.nset))")
        await p.abre(); await p.js(NOVA, ['OCR 807', 'OCR 808']); await p.js("async()=>{ setv('#fAval','Ana'); await tap('#btnAddAval'); setv('#fAval','Bruno'); await tap(btn(/^Só triângulo/)); }"); r = await planos()
        p.ok('dois nomes, um ainda no campo: os planos são para duas pessoas', len(r) > 2 and all(n % 2 == 0 for n in r), r)
        await p.js("async()=>{ while(document.querySelector('[data-act=\"rm-aval\"]')) await tap('[data-act=\"rm-aval\"]'); setv('#fAval','Ana'); await tap('#btnAddAval'); await tap('[data-nset=\"9\"]'); }"); await p.js(CONFERE)
        await p.pg.locator('#fAval').fill('Bruno'); y = await p.js('scrollY'); await p.pg.mouse.click(4, a // 2); await p.pg.wait_for_timeout(700); r = [await nomes(), await p.js("document.querySelector('#fAval').value"), abs(await p.js('scrollY') - y) < 2]
        p.ok('sair do campo põe o nome na lista, sem mover a página', r == [['Ana', 'Bruno'], '', True], r)
        await p.js("async()=>{ await tap([...document.querySelectorAll('[data-act=\"rm-aval\"]')].pop()); setv('#fAval','Bruno'); await tap('#btnTravar'); }"); v = await p.js(VE)
        p.ok('nome novo depois do plano: a recusa diz que 9 tríades não se dividem por dois', v['h1'] == 'Nova comparação' and v['recusa'].startswith('Com 2 avaliadores, 9 tríades dão rodadas desiguais. Use 10,') and v['recusaLivre'], [v['h1'], v['recusa']])
        await p.js("async()=>{ if(document.querySelector('#btnTravar')) await tap('#btnTravar'); }"); s = (await p.store())['sessoes'][-1]; p.ok('e travar de novo segue assim', s['tri']['nPlanejado'] == 9 and s['avaliadores'] == ['Ana', 'Bruno'], [s['tri']['nPlanejado'], s['avaliadores']])
        p.ok('console sem erros', not p.erros, p.erros)
    return p.saida

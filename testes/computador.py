"""O app no computador (v2.35): arquivo solto em cima da página e os detalhes do relatório em lista ao lado do conteúdo.

O primeiro arrasto é o do navegador, com arquivos do disco (Input.dispatchDragEvent): sem o app cuidar dele, o arquivo se abre como texto em outra aba. Os outros são imitados por eventos, com o conteúdo dos arquivos dentro.
"""
import asyncio, json, os, pathlib

CAIXA = "()=>{ const b=document.querySelector('.modal .box'); return b?b.innerText.replace(/\\xa0/g,' '):''; }"
AVISO = "()=>document.querySelector('#toastRoot').innerText.replace(/\\xa0/g,' ')"
TELA = "()=>document.querySelector('#app h1').innerText.replace(/\\s+/g,' ')"
RASCUNHO = "()=>{ dispatchEvent(new Event('pagehide')); const d=(JSON.parse(localStorage.getItem('triangulo_ocr_v3_ui'))||{}).draft; return d&&{ A:d.A, B:d.B, a:((d.torra.A.importado||{}).arquivo||''), b:((d.torra.B.importado||{}).arquivo||'') }; }"
RA, RB = 'registros_painel/OCR_371_25-12-2026-1.md', 'registros_painel/OCR_372_25-12-2026-1.md'

async def arrasta(t, caminhos, x, y):
    """arquivos do disco arrastados para dentro da janela e soltos em (x, y), como faz o navegador; devolve o que a tela mostrava com eles em cima"""
    c = await t.ctx.new_cdp_session(t.pg); d = {'items': [], 'files': caminhos, 'dragOperationsMask': 1}; ev = lambda tipo: c.send('Input.dispatchDragEvent', {'type': tipo, 'x': x, 'y': y, 'data': d})
    await ev('dragEnter'); await ev('dragOver'); q = await t.js("()=>{ const e=document.querySelector('#solta'); return e?e.innerText.trim():''; }"); await ev('drop'); await t.pg.wait_for_timeout(900); return q

async def soltar(nav, url, Tela, gerado, logs):
    """arquivo da torra ou backup solto na página: o app lê onde cabe e, onde não cabe, não deixa o navegador sair dele"""
    async with Tela(nav, url, 1366, 768) as t:
        await t.abre(); onde = t.pg.url; q = await arrasta(t, [str(pathlib.Path(logs) / n) for n in ('OCR 372.alog', 'OCR 371.alog')], 600, 400)
        if not t.ok('arquivos do disco soltos no início: o navegador não abre outra coisa no lugar do app', t.pg.url == onde and len(t.ctx.pages) == 1, [p.url for p in t.ctx.pages]): return t.saida
        a = await t.js(CAIXA); t.ok('e as duas torras começam uma comparação', 'OCR 371.alog' in a, a[:200]); t.ok('o quadro aparece enquanto se arrasta e some ao soltar', 'Solte' in q and not await t.js("!!document.querySelector('#solta')"), q)
        await t.js("tap('#alogAplicar')"); await t.js('w(300)'); await t.js("tap('#alogAplicar')"); await t.js('w(300)'); d = await t.js(RASCUNHO); t.ok('a mais antiga em A, a outra em B', d and [d['a'], d['b']] == ['OCR 371.alog', 'OCR 372.alog'] and '371' in d['A'] and '372' in d['B'], d)
        # na configuração: um arquivo só vai para o lado do código já escrito, onde quer que se solte
        await t.js("solta(%s)" % json.dumps([RB])); a = await t.js(CAIXA); t.ok('o registro do painel solto na configuração vai para a torra dele', 'OCR 372.alog' in a and 'com o registro' in a, a[:300]); await t.js("tap('.modal [data-act=\"fechar\"]')")
        await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap(btn(/^Descartar/)); await tap('[data-act=\"nova\"]'); setv('#fA','OCR 370'); setv('#fB','OCR 369'); }"); await t.js("solta('OCR 369.alog')"); a = await t.js(CAIXA)
        t.ok('com os códigos escritos, o arquivo vai para o lado do código dele', 'OCR 369.alog' in a and ' B' in a.split('\n')[0], a[:200]); await t.js("tap('#alogAplicar')"); d = await t.js(RASCUNHO); t.ok('e entra só ali', d['b'] == 'OCR 369.alog' and not d['a'], d)
        await t.js("solta('OCR 370.alog')"); await t.js("tap('#alogAplicar')"); d = await t.js(RASCUNHO); t.ok('o segundo arquivo ocupa o lado que faltava', [d['a'], d['b']] == ['OCR 370.alog', 'OCR 369.alog'], d)
        # um arquivo que não é de torra: o recado de sempre, sem sair do app
        r = await t.js("()=>solta('foto.png','#app',{'foto.png':'x'})"); a = await t.js(CAIXA); t.ok('arquivo que não é de torra: o app explica e nada muda', r['solto'] and 'Não deu para ler' in a, [r, a[:200]]); await t.js("tap('.modal [data-act=\"fechar\"]')"); t.ok('os dados continuam', await t.js(RASCUNHO) == d)
        # texto arrastado para dentro de um campo é do navegador
        r = await t.js("()=>{ const dt=new DataTransfer(); dt.setData('text/plain','mel'); const e=new DragEvent('dragover',{bubbles:true,cancelable:true,dataTransfer:dt}); document.querySelector('#fObjetivo').dispatchEvent(e); return e.defaultPrevented; }"); t.ok('arrastar um texto para um campo continua como no navegador', r is False, r)
        # o backup solto no início ou no Histórico abre a prévia da restauração
        await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap(btn(/^Descartar/)); }"); n = len(json.loads(gerado)['sessoes'])
        await t.js("g=>solta('triangulo.json','#app',{'triangulo.json':g})", gerado); a = await t.js(CAIXA); t.ok('o backup solto no início abre a prévia da restauração, sem gravar nada', '(entram)\t%d' % n in a and await t.js("!!document.querySelector('#restOk')") and not (await t.store())['sessoes'], a[:300]); await t.js("tap('#restOk')"); await t.js('w(400)')
        t.ok('e restaura', len((await t.store())['sessoes']) == n); await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); }"); await t.js("g=>solta('b.json','#app',{'b.json':g})", gerado); a = await t.js(CAIXA); t.ok('no Histórico também', 'backup' in a.lower(), a[:200]); await t.js("tap('.modal .actions button:last-child')")
        # no relatório, pelo código da sessão
        await t.js("tap('[data-act=\"abrir\"]')"); cod = await t.js("()=>{ const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes, u=JSON.parse(localStorage.getItem('triangulo_ocr_v3_ui')); const x=s.find(x=>x.id===u.cur); return [x.par.A.ocr,x.par.B.ocr]; }")
        await t.js("async n=>solta(n+'.alog','#app',{[n+'.alog']:await (await fetch('/logs/OCR%20371.alog')).text()})", cod[1]); a = await t.js(CAIXA); t.ok('no relatório, o arquivo vai para a torra dele', cod[1] + '.alog' in a and ' B' in a.split('\n')[0], [cod, a[:200]]); await t.js("tap('.modal [data-act=\"fechar\"]')"); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
    # no meio da prova, nada: nem o arquivo entra, nem a tela muda, nem o aviso diz o que há no arquivo
    async with Tela(nav, url, 1366, 768) as t:
        import toques
        await t.abre(); await t.js(toques.PREPARA); await t.js("passo1()"); antes = [await t.js(TELA), await t.store()]
        r = await t.js("()=>solta('OCR 371.alog')"); a = await t.js(AVISO); t.ok('no meio da prova, o arquivo não entra e o app não sai do lugar', r['sobre'] and r['solto'] and not r['quadro'] and [await t.js(TELA), await t.store()] == antes, r)
        t.ok('e o app diz onde ele entra, sem falar da torra', 'configuração' in a and '371' not in a, a); await t.js("tap('#helpBtn')"); r = await t.js("()=>solta('OCR 371.alog','.modal .box')"); t.ok('com uma janela aberta, idem', r['solto'] and 'Ajuda' not in await t.js(AVISO) and await t.js("document.querySelectorAll('.modal').length") == 1, r)
        t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

# o relatório largo: a lista dos detalhes ao lado do conteúdo
LE_LISTA = """()=>{ const n=document.querySelector('#relLista'), x=e=>e.textContent.replace(/\\s+/g,' ').trim(), l=[...document.querySelectorAll('.rel-detalhes details.x')].filter(d=>!d.parentElement.closest('details')), ve=e=>!!e&&e.checkVisibility()&&e.getBoundingClientRect().height>0;
  return { larga:ve(n), itens:n?[...n.querySelectorAll('button')].map(b=>({ k:b.dataset.k, nome:x(b), on:b.getAttribute('aria-expanded')==='true' })):[], partes:l.map(d=>({ k:d.dataset.key, nome:x(d.querySelector('summary')), titulo:ve(d.querySelector('summary')), conteudo:d.open&&ve(d.querySelector('.in')) })),
    bloco:Math.round((document.querySelector('.rel-partes')||document.body).getBoundingClientRect().top), topo:parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))||0, y:Math.round(scrollY), foco:document.activeElement.dataset.k||document.activeElement.tagName, alto:document.documentElement.scrollHeight }; }"""
RELATO = "async id=>{ const h=document.querySelector('#topbar [data-act=\"home\"]'); h.click(); await w(300); await tap('[data-act=\"historico\"]'); const m=[...document.querySelectorAll('details[data-mes]')]; m.forEach(d=>d.open=true); if(m.length) await w(80); await tap('[data-act=\"abrir\"][data-id=\"'+id+'\"]'); await w(300); }"

async def lista(nav, url, Tela, gerado, pares, logs):
    """no computador e no tablet deitado, os detalhes viram uma lista ao lado do conteúdo; no resto, continuam em dobras"""
    G, P = json.loads(gerado), json.loads(pares); ab = next(s['id'] for s in G['sessoes'] if not s['modulos']['tri'] and s['desc']['fichas']); tri = next(s['id'] for s in G['sessoes'] if s['modulos']['tri']); par = next(s['id'] for s in P['sessoes'] if (s['modulos'].get('dir') and s['status'] == 'revelada')); so = json.loads(json.dumps(next(s for s in G['sessoes'] if s['modulos']['tri'])))
    so.update(id='sotri'); so['modulos'] = {'tri': True, 'desc': False}; so['desc'].update(fichas=[]); G['sessoes'] += [so, next(s for s in P['sessoes'] if s['id'] == par)]; tudo = json.dumps(G); vez = asyncio.Semaphore(5)

    async def larga(l, a, nome, sid, prim):
        async with vez, Tela(nav, url, l, a) as t:
            await t.guarda(tudo); await t.abre(); q = '%d×%d, %s' % (l, a, nome); await t.js(RELATO, sid); e = await t.js(LE_LISTA)
            if not t.ok('%s: a lista dos detalhes está à vista, com os mesmos nomes das dobras' % q, e['larga'] and [(i['k'], i['nome']) for i in e['itens']] == [(p['k'], p['nome']) for p in e['partes']] and len(e['itens']) > 4, e): return t.saida
            t.ok('%s: chega com a parte que mais diz já aberta, e só ela' % q, [p['k'] for p in e['partes'] if p['conteudo']] == [prim] == [i['k'] for i in e['itens'] if i['on']], e); t.ok('%s: nenhum título de dobra para tocar' % q, not any(p['titulo'] for p in e['partes']), e['partes']); ruins = []
            for i in e['itens']:
                await t.js("k=>{ document.querySelector('#relLista [data-k=\"'+k+'\"]').focus(); return tap('#relLista [data-k=\"'+k+'\"]'); }", i['k']); await t.js('w(120)'); d = await t.js(LE_LISTA); x = await t.js("k=>audit('relatório, '+k)", i['k'])
                if [p['k'] for p in d['partes'] if p['conteudo']] != [i['k']] or [z['k'] for z in d['itens'] if z['on']] != [i['k']] or d['foco'] != i['k'] or not x.endswith(': ok'): ruins.append([i['k'], d['foco'], [p['k'] for p in d['partes'] if p['conteudo']], x])
            t.ok('%s: cada nome abre a sua parte, fecha a outra, guarda o foco e passa na auditoria' % q, not ruins, ruins); t.ok('%s: console sem erros' % q, not t.erros, t.erros); return t.saida

    async def lugar():
        async with vez, Tela(nav, url, 1366, 768) as t:
            await t.guarda(tudo); await t.abre(); await t.js(RELATO, ab); await t.js("async()=>{ await tap('#relLista [data-k=\"rel-torra\"]'); await w(100); const i=[...document.querySelectorAll('.rel-detalhes details[open] > .in')].pop(); scrollTo(0, i.getBoundingClientRect().bottom+scrollY-500); await w(200); }")
            v = await t.js("()=>{ const r=document.querySelector('#relLista').getBoundingClientRect(); return [Math.round(r.top),Math.round(r.bottom),innerHeight,parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--topo'))]; }"); t.ok('no fim de uma parte comprida, a lista continua à vista', v[0] >= v[3] and v[1] <= v[2], v)
            await t.js("tap('#relLista [data-k=\"rel-exp\"]')"); await t.js('w(200)'); d = await t.js(LE_LISTA); t.ok('a parte nova começa no alto: ninguém cai no meio dela', d['topo'] <= d['bloco'] <= d['topo'] + 80, d)
            await t.js("()=>scrollTo(0, document.querySelector('.rel-partes').getBoundingClientRect().top+scrollY-400)"); await t.js('w(100)'); y = (await t.js(LE_LISTA))['y']; await t.js("tap('#relLista [data-k=\"rel-prox\"]')"); await t.js('w(100)'); d = await t.js(LE_LISTA); t.ok('com o começo já à vista, a página não anda', d['y'] == y, [y, d['y']])
            # mexer num campo redesenha o relatório: a parte continua aberta
            await t.js("async()=>{ const e=document.querySelector('#nxMud'); e.focus(); e.value='carga 5 °C menor'; e.dispatchEvent(new Event('input',{bubbles:true})); e.dispatchEvent(new Event('change',{bubbles:true})); await w(500); }"); d = await t.js(LE_LISTA); t.ok('editar um campo redesenha sem trocar de parte', [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-prox'] == [i['k'] for i in d['itens'] if i['on']] and await t.js("document.querySelector('#nxMud').value") == 'carga 5 °C menor', d)
            # o navegador abre a dobra quando acha nela o que se procura na página: a lista acompanha
            await t.js("async()=>{ document.querySelector('[data-key=\"rel-diag\"]').open=true; await w(200); }"); d = await t.js(LE_LISTA); t.ok('aberta por outro caminho (procurar na página), a lista diz', sorted(i['k'] for i in d['itens'] if i['on']) == ['rel-diag', 'rel-prox'], d['itens']); await t.js("tap('#relLista [data-k=\"rel-diag\"]')"); await t.js('w(100)'); d = await t.js(LE_LISTA); t.ok('e o toque seguinte deixa uma só', [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-diag'], d['partes'])
            # teclado
            await t.js("()=>document.querySelector('#relLista [data-k=\"rel-como\"]').focus()"); await t.pg.keyboard.press('Enter'); await t.js('w(100)'); d = await t.js(LE_LISTA); t.ok('pelo teclado também', [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-como'] and d['foco'] == 'rel-como', d)
            # papel: todas as partes, sem a lista
            await t.pg.emulate_media(media='print'); await t.js("async()=>{ dispatchEvent(new Event('beforeprint')); await w(300); }"); d = await t.js(LE_LISTA); t.ok('no papel vão todas as partes, com o título de cada uma, e a lista não', not d['larga'] and all(p['conteudo'] and p['titulo'] for p in d['partes']), d)
            await t.js("async()=>{ dispatchEvent(new Event('afterprint')); await w(300); }"); await t.pg.emulate_media(media='screen'); await t.js('w(200)'); d = await t.js(LE_LISTA); t.ok('depois de imprimir, volta a parte que estava', [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-como'], d['partes']); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def estreita():
        async with vez, Tela(nav, url, 768, 1024) as t:
            await t.guarda(tudo); await t.abre(); await t.js(RELATO, ab); d = await t.js(LE_LISTA); t.ok('em pé, continuam as dobras: fechadas, e a lista não aparece', not d['larga'] and all(p['titulo'] and not p['conteudo'] for p in d['partes']), d)
            await t.pg.set_viewport_size({'width': 1366, 'height': 768}); await t.js('w(500)'); d = await t.js(LE_LISTA); t.ok('alargar a janela traz a lista, com uma parte aberta', d['larga'] and [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-senso'], d); await t.js("tap('#relLista [data-k=\"rel-pref\"]')")
            await t.pg.set_viewport_size({'width': 768, 'height': 1024}); await t.js('w(500)'); d = await t.js(LE_LISTA); t.ok('estreitar devolve as dobras, com a mesma parte aberta', not d['larga'] and [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-pref'] and all(p['titulo'] for p in d['partes']), d)
            await t.js("tap('[data-key=\"rel-exp\"] > summary')"); await t.js('w(200)'); d = await t.js(LE_LISTA); t.ok('nas dobras, duas partes abertas ao mesmo tempo continuam podendo', [p['k'] for p in d['partes'] if p['conteudo']] == ['rel-exp', 'rel-pref'], d['partes']); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        async with type('T', (Tela,), {'fonte': 32})(nav, url, 1366, 768) as t:
            await t.guarda(tudo); await t.abre(); await t.js(RELATO, ab); d = await t.js(LE_LISTA); t.ok('com a letra do aparelho a 200 %, as dobras: a lista não caberia ao lado', not d['larga'] and all(p['titulo'] for p in d['partes']), d); return saida + t.saida

    async def treino():
        async def um(l, a, fonte, duas):
            async with vez, (type('T', (Tela,), {'fonte': fonte}) if fonte else Tela)(nav, url, l, a) as t:
                await t.guarda(tudo); await t.abre(); await t.js("async()=>{ document.querySelector('#topbar [data-act=\"home\"]').click(); await w(300); await tap('#btnTreino'); await w(200); }")
                h = await t.js("()=>[...document.querySelectorAll('#app .treino > .secao')].map(e=>{ const r=e.getBoundingClientRect(); return [e.querySelector('h2').textContent.slice(0,12), Math.round(r.left), Math.round(r.top+scrollY)]; })"); x, y = [q[1] for q in h], [q[2] for q in h]
                t.ok('treino a %d×%d%s: %s' % (l, a, ', letra a 200 %' if fonte else '', 'o que fazer agora e as palavras na primeira linha, as duas listas lado a lado na segunda' if duas else 'uma embaixo da outra, na mesma ordem'), len(h) == 4 and (x[0] == x[2] < x[1] == x[3] and y[0] == y[1] < y[2] == y[3] if duas else len(set(x)) == 1 and y == sorted(set(y))), h); return t.saida
        return sum(await asyncio.gather(um(1366, 768, None, True), um(1024, 768, None, True), um(768, 1024, None, False), um(1366, 768, 32, False)), [])

    AB, TRI, SO, PAR = ('A/B', ab, 'rel-senso'), ('A/B e triângulo', tri, 'rel-senso'), ('só triângulo', 'sotri', 'rel-tri'), ('pares', par, 'rel-pares')
    return sum(await asyncio.gather(lugar(), estreita(), treino(), *[larga(1366, 768, *x) for x in (TRI, SO, PAR)], *[larga(1024, 768, *x) for x in (AB, PAR)], larga(1920, 1080, *AB)), [])

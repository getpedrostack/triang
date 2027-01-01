"""Que torra estava em cada xícara (desde a v2.37): do código escrito no fundo ao relatório e às exportações.

identidade: quem prova sozinho escreve no fundo o que a tela da montagem mandar (ou o código que cadastrou, se ela não mandar nada), embaralha, prova e, no fim, levanta a xícara da esquerda e procura na tela o
que está escrito nela. O roteiro sabe que torra estava em cada lado e dá a cada torra notas, palavras, sinal e retrogosto diferentes; no relatório, em cada exportação, no backup e na próxima batelada, tudo tem de estar
na torra certa, nos dois cenários (A: esquerda 369; B: esquerda 370), no celular e no tablet, e o relatório dos dois tem de ser o mesmo.
Também: marcas próprias e as que se recusam, correção, recarga e retomada, "Não consigo identificar a xícara", duas pessoas no mesmo par, sessões de antes da v2.37 e arquivo restaurado.
IDENTIDADE=cenarios,marcas roda só essas partes. PAGINA=versoes/index_vX.html roda contra outra versão (é assim que se vê o defeito da v2.36).
"""
import asyncio, csv, io, json, os, re
from toques import PREPARA
from relato import LE, MOMENTOS, chave, confere, escrito, momentos

PAG = '/' + os.environ.get('PAGINA', 'index.html')   # sem a barra na frente: o Git Bash trocaria o caminho
# da nova comparação à montagem, sozinho; devolve o que se escreve no fundo de cada xícara: o que a tela mandar ou, sem isso, o código cadastrado
MONTA = r"""async o=>{ await tap('[data-act="nova"]'); setv('#fA',o.a); setv('#fB',o.b); setv('#fObjetivo','Mais doçura no coado'); await dobras(); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
  for(const n of o.nomes||[]){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega/)); confere(); await w(); await tap('#btnTravar'); const v=document.querySelector('#btnDescVerMapa'); if(v) await tap(v);
  if(o.marcas){ await tap('#btnMarcas'); setv('#fMarcaA',o.marcas.A); setv('#fMarcaB',o.marcas.B); } await w();
  const le=L=>{ const e=document.querySelector('#marca'+L); return e?e.textContent.replace(/\u00a0/g,' ').trim():''; }; return { A:le('A')||o.a, B:le('B')||o.b }; }"""
# a prova inteira, pela xícara que está em cada lado. Devolve o que se podia ver em cada tela, para conferir a prova cega
PROVA = r"""async ({esq,notas})=>{ const L=[esq,esq==='A'?'B':'A'], n=p=>notas[L[p]], vistas=[], ve=()=>{ const d=document.documentElement.cloneNode(true); d.querySelectorAll('script,style').forEach(e=>e.remove()); vistas.push([document.querySelector('#app h1').textContent.trim(), document.title+' '+d.outerHTML]); };
  await aProva(); if(aVista('#btnAromas')){ await tap('#btnAromas'); for(const p of [0,1]) for(const k of ['seco','crosta','quebra']) setv('#'+k+p,n(p)[k]); ve(); } for(const p of [0,1]) setv('#livre'+p,n(p).livre); if(document.querySelector('#nariz0')) for(const p of [0,1]) setv('#nariz'+p,n(p).nariz); ve(); await tap('#btnLivreOk'); if(aVista('#btnNada')) await tap('#btnNada');
  for(let k=0;k<2;k++){ for(const e of [...document.querySelectorAll('#app input[data-axis]')]){ e.value=n(+e.dataset.pos).eixos[e.dataset.axis]; e.dispatchEvent(new Event('input',{bubbles:true})); }
    if(k){ await tap('#btnRetro'); for(const p of [0,1]){ const s=document.querySelector('.modal [data-rpos="'+p+'"]'); if(s) await tap(s); await tap('.modal [data-rk="limpeza"][data-rv="'+n(p).limpeza+'"]'); if(n(p).fica) await tap('.modal [data-rk="fica"][data-rv="'+n(p).fica+'"]'); } ve(); await tap('.modal [data-act="fechar"]'); } ve(); await tap(prox()); }
  for(const p of [0,1]) for(const b of [...document.querySelectorAll('[data-livresug][data-pos="'+p+'"]')].map(b=>b.dataset.livresug)) await tap([...document.querySelectorAll('[data-livresug][data-pos="'+p+'"]')].find(x=>x.dataset.livresug===b));
  for(const p of [0,1]) setv('#esfriar'+p,n(p).esfriar); if(aVista('[data-frio="fria"]')){ await tap('[data-frio="fria"]'); for(const p of [0,1]) setv('#fria'+p,n(p).fria); } ve(); await tap(prox());
  for(const p of [0,1]){ if(n(p).sinal){ await tap('[data-sinalest="registrado"][data-pos="'+p+'"]'); await tap('[data-sinal="'+n(p).sinal+'"][data-pos="'+p+'"]'); } else await tap('[data-sinalest="nenhum"][data-pos="'+p+'"]'); } ve(); await tap('#btnFichaOk');
  await tap('[data-pref="'+L.indexOf('B')+'"]'); setv('#prefJust','a mais doce das duas'); ve(); await tap('#btnTravarFicha'); return vistas; }"""
NOTAS = {'A': {'seco': 'feno', 'crosta': 'terra molhada', 'quebra': 'milho', 'livre': 'limão, meio curta', 'nariz': 'grama', 'esfriar': 'azedou ao esfriar', 'fria': 'seca a boca', 'eixos': {'acidez': 8, 'docura': 3, 'corpo': 4, 'finalizacao': 3, 'complexidade': 5, 'limpeza': 6}, 'limpeza': 1, 'fica': 'secura', 'sinal': 'secura no final'},
         'B': {'seco': 'castanha', 'crosta': 'pão doce', 'quebra': 'flor', 'livre': 'caramelo, mel', 'nariz': 'baunilha', 'esfriar': 'ficou mais doce', 'fria': 'ainda doce', 'eixos': {'acidez': 5, 'docura': 8, 'corpo': 6, 'finalizacao': 7, 'complexidade': 5, 'limpeza': 8}, 'limpeza': 3, 'fica': 'doçura', 'sinal': ''}}
# levanta a xícara da esquerda, lê a marca e procura na tela o botão que diz exatamente isso
ACHA = r"""m=>{ const l=[...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()), t=b=>(b.querySelector('b,.cod')||b).textContent.replace(/\u00a0/g,' ').trim(), i=l.findIndex(b=>t(b)===m); if(i<0) return { achou:false, titulo:document.querySelector('#app h1').textContent, ha:l.map(t) }; l[i].setAttribute('data-aqui','1'); return { achou:true }; }"""
LIDO = r"""()=>{ const t=s=>{ const e=document.querySelector(s); return e?e.textContent.replace(/\s+/g,' ').trim():''; }; return [t('#ladoLido [data-xic="0"]'),t('#ladoLido [data-xic="1"]'),t('#btnLadoOk'),!!document.querySelector('#btnLadoOk')&&document.querySelector('#btnLadoOk').disabled]; }"""
H1 = "()=>document.querySelector('#app h1').textContent.replace(/\\s+/g,' ').trim()"
TELA = r"""()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); const r=document.querySelector('#app').cloneNode(true); r.querySelectorAll('#rIdent,.i-d,#rTempo,#rTempos').forEach(e=>e.remove()); const c=r.querySelector('#rDescr tbody'); if(c) c.replaceChildren(...[...c.rows].sort((a,b)=>a.textContent<b.textContent?-1:1)); return r.textContent.replace(/\s+/g,' '); }"""
outra = {'A': 'B', 'B': 'A'}
# o que muda de uma sessão para outra sem ter a ver com o lado: hora, duração e o nome interno
SEM_HORA = lambda x: re.sub(r'(?m)^(?:bancada|tempo_na_ficha),.*\n?|(?:menos de )?\b\d+ (?:min|s)\b|\b\d{1,2}:\d\d(?::\d\d)?\b|\bs_?[a-z0-9]{6,}\b|sessão \S+', '#', x)


async def identidade(nav, url, Tela, captura, gerado):
    async def abre(l=390, a=844):
        t = Tela(nav, url, l, a); await t.__aenter__(); await t.abre(PAG); await t.js(PREPARA); return t
    ultima = lambda st: st['sessoes'][-1]

    async def cenario(l, a, esq, marcas=None, cods=('OCR 369', 'OCR 370')):
        """da montagem ao relatório, com a torra esq na xícara da esquerda"""
        async with Tela(nav, url, l, a) as t:
            nome = '%d×%d, esquerda %s%s: ' % (l, a, cods['AB'.index(esq)], ' (marcas %s e %s)' % (marcas['A'], marcas['B']) if marcas else ''); await t.abre(PAG); await t.js(PREPARA); m = await t.js(MONTA, {'a': cods[0], 'b': cods[1], 'marcas': marcas})
            t.ok(nome + 'a montagem diz o que escrever em cada fundo', m == (marcas or dict(zip('AB', cods))) and await t.js("['A','B'].every(L=>!!document.querySelector('#marca'+L))"), m); await t.js("tap('#btnDescMontado')"); v = await t.js(PROVA, {'esq': esq, 'notas': NOTAS})
            pista = [[h, x] for h, html in v for x in {*cods, *m.values()} if x in html.replace('\xa0', ' ')]; t.ok(nome + 'nada na prova diz o que está escrito no fundo (%d telas)' % len(v), len(v) > 5 and not pista, pista)
            r = await t.js(ACHA, m[esq]); t.ok(nome + 'a revelação mostra o que está escrito na xícara', r['achou'], r)
            if not r['achou']: return t.saida, None
            antes = ultima(await t.store()); t.ok(nome + 'até aqui o app não diz que torra é qual', not antes['desc']['fichas'][0].get('alocacao') and antes['desc']['fichas'][0]['ladoPendente'] is True, antes['desc']['fichas'][0].get('alocacao'))
            await t.js("tap('[data-aqui]')"); d = [x.replace('\xa0', ' ') for x in (await t.js(LIDO))[:3]]; t.ok(nome + 'as duas aparecem, cada uma no seu lado', m[esq] in d[0] and 'esquerda' in d[0].lower() and m[outra[esq]] in d[1] and 'direita' in d[1].lower() and m[outra[esq]] not in d[0].replace(m[esq], ''), d)
            await t.js("tap('#btnLadoOk')"); await t.js("w(500)"); await t.js("revela()"); s = ultima(await t.store()); f = s['desc']['fichas'][0]
            t.ok(nome + 'fica gravada a torra que estava em cada lado', f['alocacao'] == [esq, outra[esq]] and s['status'] == 'revelada', [f['alocacao'], s['status']])
            if not s['desc'].get('revelada'): return t.saida, None
            d = await t.js(LE); cap = await captura(nav, url, '/index.html', json.dumps(await t.store())); x = cap['sess'][s['id']]; ruins = confere(s, d, x)
            t.ok(nome + 'descritores, retrogosto e textos na torra certa, na tela e nas exportações', not ruins, ruins[:4])
            tem = {(k, L): escrito(f, k, f['alocacao'].index(L)) for k, _ in MOMENTOS for L in 'AB'}; t.ok(nome + 'do pó ao frio, os sete momentos ficam separados na ficha', tem == {(k, L): NOTAS[L].get(k, '') for k, _ in MOMENTOS for L in 'AB'} and len(momentos(s)) == 7, tem)
            h = list(csv.DictReader(io.StringIO(cap['csvHistorico'].lstrip('\ufeff'))))[-1]; tem = {(k, L): h.get(chave(q).replace(' ', '_') + '_' + L) for k, q in MOMENTOS for L in 'AB'}; t.ok(nome + 'e na coluna da torra certa no CSV do histórico', tem == {(k, L): NOTAS[L].get(k, '') for k, _ in MOMENTOS for L in 'AB'}, tem)
            j = json.loads(x['json']); p = j['analise']['perfil']; tem = {L: {k: p[L][k]['mean'] for k in NOTAS[L]['eixos']} for L in 'AB'}; t.ok(nome + 'intensidades na torra certa', tem == {L: NOTAS[L]['eixos'] for L in 'AB'}, tem)
            lin = [y.split(',') for y in x['csv'].split('\n')]; tem = {(y[2], y[3], y[4]): y[6] for y in lin if y[0] == 'ficha' and y[1] != 'avaliador'}; quer = {(L, cods['AB'.index(L)], n): str(NOTAS[L]['eixos'][k]) for L in 'AB' for k, n in (('acidez', 'Acidez'), ('docura', 'Doçura'), ('corpo', 'Corpo'), ('finalizacao', 'Finalização'), ('complexidade', 'Complexidade'), ('limpeza', 'Limpeza'))}; t.ok(nome + 'e no CSV', tem == quer, [tem, quer])
            t.ok(nome + 'preferência, sinal e próxima batelada na torra certa', j['analise']['preferencia']['B'] == 1 and j['analise']['preferencia']['A'] == 0 and 'secura no final' in j['analise']['sinais']['A'] and 'secura no final' not in j['analise']['sinais']['B'] and s['conclusao']['chave'].startswith('obs-B') and cods[1] in s['conclusao']['partes']['acao'], [j['analise']['preferencia'], s['conclusao']['chave'], s['conclusao']['partes']['acao']])
            i = (await t.js("s=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); const e=document.querySelector(s); return e?e.innerText.replace(/\\s+/g,' '):''; }", '#rIdent')).replace('\xa0', ' '); e, q = i.lower().find('esquerda'), i.lower().find('direita'); t.ok(nome + 'o relatório guarda qual xícara era qual', -1 < e < i.find(m[esq], e) < q < i.find(m[outra[esq]], q), i)
            t.ok(nome + 'console sem erros', not t.erros, t.erros); return t.saida, {'tela': SEM_HORA(await t.js(TELA)), 'csv': '\n'.join(sorted(SEM_HORA(x['csv']).split('\n'))), **{k: SEM_HORA(x[k]) for k in ('resumo', 'md')}}   # a planilha traz as linhas na ordem da mesa

    async def cenarios():
        """os dois lados, no celular e no tablet, com os códigos e com marcas próprias: mesmo relatório, letra por letra"""
        casos = [(393, 791, 'A', None), (393, 791, 'B', None), (768, 1024, 'A', None), (768, 1024, 'B', None), (393, 791, 'A', {'A': '0742', 'B': 'k-583'}), (393, 791, 'B', {'A': '0742', 'B': 'k-583'})]
        async def um(c):
            try: return await cenario(*c)
            except Exception as e: return getattr(e, 'saida', []) + ['FALHA  %s: %s' % (c, str(e)[:300])], None
        res = await asyncio.gather(*[um(c) for c in casos]); s = [y for r, _ in res for y in r]; t = Tela(nav, url, 1, 1)
        for i in (0, 2, 4):
            x, y = res[i][1], res[i + 1][1]
            if not x or not y: t.ok('relatório dos dois cenários', False, 'a revelação não chegou ao fim'); continue
            dif = [(k, next((x[k][max(0, n - 60):n + 60], y[k][max(0, n - 60):n + 60]) for n in range(max(len(x[k]), len(y[k]))) if x[k][n:n + 1] != y[k][n:n + 1])) for k in x if x[k] != y[k]]
            t.ok('%d×%d%s: trocar as xícaras de lado não muda nada no relatório nem nas exportações' % (*casos[i][:2], ' com marcas próprias' if casos[i][3] else ''), not dif, dif[:2])
        return s + t.saida

    async def marcas():
        """a marca que a pessoa escolhe: o que se recusa, onde o foco vai, o zero à esquerda, voltar ao código e a próxima sessão"""
        async with Tela(nav, url, 393, 791) as t:
            await t.abre(PAG); await t.js(PREPARA); m = await t.js(MONTA, {'a': '0369', 'b': 'Lote Ω 7b'}); t.ok('o código vai para o fundo como foi digitado', m == {'A': '0369', 'B': 'Lote Ω 7b'}, m); t.ok('a montagem cabe e lê bem', (await t.js("audit('marcas')")).endswith(': ok'), await t.js("audit('marcas')"))
            await t.js("tap('#btnMarcas')"); t.ok('os campos cabem e leem bem', (await t.js("audit('campos')")).endswith(': ok'), await t.js("audit('campos')")); ruim = []
            for a, b, foco in (('K7', 'k 7', 'fMarcaB'), ('7', 'OCR 7', 'fMarcaB'), ('Lote Ω 7b', 'x', 'fMarcaA'), ('y', '0369', 'fMarcaB'), ('A1', '1', 'fMarcaB')):
                await t.js("async([a,b])=>{ setv('#fMarcaA',a); setv('#fMarcaB',b); await tap('#btnDescMontado'); }", [a, b]); r = await t.js("()=>[document.querySelector('#app h1').textContent.trim(), document.activeElement.id, (document.querySelector('#campoErr')||{textContent:''}).textContent.trim()]")
                if r[1] != foco or not r[2] or 'Monte' not in r[0]: ruim.append([a, b, r])
            t.ok('marcas que se confundem não passam: o foco vai ao campo e o motivo aparece', not ruim, ruim); await t.js("async()=>{ setv('#fMarcaA','966'); setv('#fMarcaB','996'); await w(80); }"); av = await t.js("()=>(document.querySelector('#marcaAviso')||{textContent:''}).textContent"); t.ok('966 e 996: avisa que de cabeça para baixo uma vira a outra', 'sublinh' in av.lower(), av)
            await t.js("async()=>{ setv('#fMarcaA','007'); setv('#fMarcaB',''); await w(); }"); m = await t.js("()=>['A','B'].map(L=>document.querySelector('#marca'+L).textContent.trim())"); t.ok('campo vazio volta ao código da torra, e o zero à esquerda fica', m == ['007', 'Lote Ω 7b'], m)
            await t.js("tap('#btnDescMontado')"); s = ultima(await t.store()); t.ok('fica gravado o que está em cada fundo', s['desc']['sorteios'][-1]['marcas'] == {'A': '007', 'B': 'Lote Ω 7b'}, s['desc']['sorteios'])
            await t.abre(PAG); await t.js(PREPARA); t.ok('recarregar não perde a marca', ultima(await t.store())['desc']['sorteios'][-1]['marcas']['A'] == '007'); t.ok('console sem erros', not t.erros, t.erros)
        async with Tela(nav, url, 393, 791) as u:
            await u.abre(PAG); await u.js(PREPARA); m = await u.js(MONTA, {'a': 'OCR 369', 'b': 'ocr-369'}); u.ok('dois códigos iguais: a tela manda escrever A e B', m['A'] == 'OCR 369 A' and m['B'] == 'ocr-369 B', m); await u.js("tap('#btnDescMontado')"); u.ok('e deixa seguir', 'Monte' not in await u.js(H1), await u.js(H1)); u.ok('console sem erros', not u.erros, u.erros)
        async with Tela(nav, url, 320, 640) as x:   # a tela mais estreita: as duas xícaras escritas do mesmo jeito
            await x.abre(PAG); await x.js(PREPARA); await x.js(MONTA, {'a': 'OCR 369', 'b': 'OCR 370'}); r = await x.js("audit('mesa a 320')"); x.ok('a 320 px as duas xícaras são iguais, e o código fica numa linha só', r.endswith(': ok') and await x.js("['A','B'].every(L=>{ const e=document.querySelector('#marca'+L); return e.offsetHeight<1.6*parseFloat(getComputedStyle(e).lineHeight); })"), r); return t.saida + u.saida + x.saida

    async def correcao():
        """escolher errado, corrigir, recarregar e retomar antes de confirmar; e corrigir depois, no relatório"""
        async with Tela(nav, url, 393, 791) as t:
            await t.abre(PAG); await t.js(PREPARA); m = await t.js(MONTA, {'a': 'OCR 369', 'b': 'OCR 370'}); await t.js("tap('#btnDescMontado')"); await t.js(PROVA, {'esq': 'B', 'notas': NOTAS}); t.ok('sem escolher, não dá para confirmar', (await t.js(LIDO))[3] is True); t.ok('a revelação cabe e lê bem', (await t.js("audit('revelação')")).endswith(': ok'), await t.js("audit('revelação')"))
            await t.js("tap('[data-lado=\"A\"]')"); d = await t.js(LIDO); await t.js("tap('[data-lado=\"B\"]')"); e = await t.js(LIDO); t.ok('tocar na outra corrige os dois lados', '369' in d[0] and '370' in d[1] and '370' in e[0] and '369' in e[1], [d, e]); t.ok('com as duas identificadas, cabe e lê bem', (await t.js("audit('identificadas')")).endswith(': ok'), await t.js("audit('identificadas')"))
            await t.js("tap('#btnLadoCorrige')"); d = await t.js(LIDO); t.ok('"Corrigir identificação" limpa a escolha', d[3] is True and not re.search('369|370', d[0] + d[1]), d); f = ultima(await t.store())['desc']['fichas'][0]; t.ok('nada foi gravado antes de confirmar', f['ladoPendente'] is True and not f.get('alocacao'), f.get('alocacao'))
            await t.js("tap('[data-lado=\"A\"]')"); d = await t.js(LIDO); t.ok('e dá para escolher de novo', '369' in d[0] and '370' in d[1] and d[3] is False, d); await t.abre(PAG); await t.js(PREPARA); h = await t.js(H1); t.ok('recarregar volta à mesma pergunta', 'esquerda' in h.lower(), h); await t.js("async()=>{ await tap('#btnHome'); await tap(document.querySelector('[data-act=\"retomar\"],[data-act=\"retomar-lista\"]')); const r=document.querySelector('[role=dialog] [data-act=\"retomar\"]'); if(r) await tap(r); }"); h = await t.js(H1); t.ok('retomar pelo início também', 'esquerda' in h.lower(), h)
            await t.js("esquerda('A')"); await t.js("revela()"); s = ultima(await t.store()); t.ok('confirmado errado, de propósito: o relatório diz A preferida', s['conclusao']['chave'].startswith('obs-A') and s['desc']['fichas'][0]['alocacao'] == ['A', 'B'], s['conclusao']['chave'])
            await t.js("async()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); await tap('#rIdent [data-act=\"ident-corrigir\"]'); await tap('.modal [data-act=\"ident-trocado\"]'); }"); s = ultima(await t.store()); r = await t.js("()=>{ const t=s=>(document.querySelector(s)||{textContent:''}).textContent.replace(/\\s+/g,' ').trim(); return [t('#rDecisao'),t('#rRevista'),t('#rIdent')]; }")
            t.ok('corrigir no relatório troca tudo de lado e refaz a decisão', s['desc']['fichas'][0]['alocacao'] == ['B', 'A'] and s['conclusao']['chave'].startswith('obs-B') and 'OCR 370' in r[0], [s['conclusao']['chave'], r]); t.ok('e diz o que mudou e por quê', 'identificação das xícaras' in r[1].lower() and 'corrigid' in r[2].lower(), r); x = (await captura(nav, url, '/index.html', json.dumps(await t.store())))['sess'][s['id']]; await t.js("w(100)"); ruins = confere(s, await t.js(LE), x); t.ok('as exportações acompanham', not ruins, ruins[:3]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def naosei():
        """a marca apagou ou ninguém consegue ler: o registro fica, a torra não é inventada, e dá para dizer depois"""
        async with Tela(nav, url, 393, 791) as t:
            await t.abre(PAG); await t.js(PREPARA); await t.js(MONTA, {'a': 'OCR 369', 'b': 'OCR 370'}); await t.js("tap('#btnDescMontado')"); await t.js(PROVA, {'esq': 'B', 'notas': NOTAS}); await t.js("async()=>{ await tap('#btnLadoNaoSei'); await tap('.modal [data-act=\"lado-naosei-ok\"]'); await w(500); await revela(); }"); s = ultima(await t.store()); f = s['desc']['fichas'][0]
            t.ok('o que se escreveu fica guardado, sem torra atribuída', f['livre'] == {'0': NOTAS['B']['livre'], '1': NOTAS['A']['livre']} and f['ladoPendente'] is True and f.get('semLado') is True and not f.get('alocacao'), f); r = (await t.js(TELA)).replace('\xa0', ' '); i = (await t.js("()=>{ const e=document.querySelector('#rIdent'); return e?e.textContent.replace(/\\s+/g,' '):''; }")).replace('\xa0', ' ')
            t.ok('o relatório diz que não dá para saber, sem escolher torra', s['conclusao']['chave'].startswith('obs-sem-ficha') and 'indeterminad' in i and not re.search(r'esquerda:? OCR', i), [s['conclusao']['chave'], i[:300]]); t.ok('e mostra o que se escreveu, pela posição', NOTAS['B']['livre'] in i and NOTAS['A']['livre'] in i, i[:400]); x = (await captura(nav, url, '/index.html', json.dumps(await t.store())))['sess'][s['id']]
            t.ok('nas exportações nenhuma nota ganha torra', '\nficha,' + 'Você' not in x['csv'] and json.loads(x['json'])['analise']['perfil']['nFichas'] == 0, x['csv'][:300]); await t.js("async()=>{ await tap('#rIdent [data-act=\"ident-saber\"]'); await tap('.modal [data-ident=\"B\"]'); await tap('.modal [data-act=\"ident-gravar\"]'); }"); s = ultima(await t.store()); f = s['desc']['fichas'][0]
            t.ok('identificada depois, entra na análise com a torra certa', f['alocacao'] == ['B', 'A'] and f['ladoPendente'] is False and 'semLado' not in f and s['conclusao']['chave'].startswith('obs-B'), [f.get('alocacao'), s['conclusao']['chave']]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def dupla():
        """duas pessoas no mesmo par embaralhado: uma leitura do fundo vale para as duas fichas"""
        async with Tela(nav, url, 768, 1024) as t:
            await t.abre(PAG); await t.js(PREPARA); await t.js(MONTA, {'a': 'OCR 369', 'b': 'OCR 370', 'nomes': ['Ana', 'Bruno']}); await t.js("tap('#btnDescMontado')"); await t.js("async()=>{ const p=document.querySelector('#btnDescPronto'); if(p) await tap(p); }"); await t.js(PROVA, {'esq': 'B', 'notas': NOTAS}); h = await t.js(H1); t.ok('antes da segunda pessoa, nada de virar', '369' not in h and not await t.js("!!document.querySelector('[data-lado]')"), h)
            await t.js("tap('#btnVirarJa')"); v = await t.js("!!aVista('#btnLadoVoltar')"); await t.js("async()=>{ if(aVista('#btnLadoVoltar')) await tap('#btnLadoVoltar'); }"); t.ok('quem foi identificar cedo demais volta sem levantar nada', v and await t.js(H1) == h and not ultima(await t.store())['desc']['fichas'][0].get('alocacao'), [v, await t.js(H1)])
            await t.js("async()=>{ await tap('#btnMesmoPar'); const p=document.querySelector('#btnDescPronto'); if(p) await tap(p); }"); await t.js(PROVA, {'esq': 'B', 'notas': NOTAS}); await t.js("esquerda('B')"); await t.js("revela()"); s = ultima(await t.store()); t.ok('as duas fichas ficam com a mesma torra à esquerda', [f['alocacao'] for f in s['desc']['fichas']] == [['B', 'A']] * 2 and s['status'] == 'revelada', [[f.get('alocacao') for f in s['desc']['fichas']], s['status']]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def antigas():
        """sessões de antes da v2.37: a que ficou aberta na pergunta do fundo, e a que já foi revelada com o fundo 1 sorteado para a segunda torra"""
        o = json.loads(gerado); base = next(s for s in o['sessoes'] if not s['modulos']['tri'] and s['desc']['fichas'] and s['desc']['fichas'][0]['travada'] and s['desc']['fichas'][0]['preferencia']['escolha'] in ('0', '1')); T0 = base['criadaEm']
        def velha(i, **k):
            s = json.loads(json.dumps(base)); s.update(id=i, modo='solo', avaliadores=['Você'], **k); s.pop('conclusao', None); s.pop('adocao', None); s['desc'].update(alocacao=['B', 'A'], sorteios=[{'t': T0, 'alocacao': ['B', 'A']}]); f = s['desc']['fichas'][0]; f.update(avaliador='Você', alocacao=['B', 'A'], ladoPendente=False, criadaEm=T0 + 5, montadaPor='embaralhada sem olhar'); s['desc']['fichas'] = [f]; return s
        aberta = velha('aberta', status='descritiva'); aberta['desc']['fichas'][0]['ladoPendente'] = True; aberta['desc'].update(revelada=False, etapa={'fase': 'lado', 'fichaIdx': 0}); feita = velha('feita'); boa = velha('boa'); boa['desc'].update(alocacao=['A', 'B'], sorteios=[{'t': T0, 'alocacao': ['A', 'B']}]); boa['desc']['fichas'][0]['alocacao'] = ['A', 'B']
        async with Tela(nav, url, 393, 791) as t:
            await t.guarda(json.dumps({'schema': 3, 'sessoes': [boa, feita, aberta]})); await t.abre(PAG); await t.js(PREPARA); await t.js("async()=>{ await tap(document.querySelector('[data-act=\"retomar\"],[data-act=\"retomar-lista\"]')); const r=document.querySelector('[role=dialog] [data-act=\"retomar\"]'); if(r) await tap(r); }"); a, b = aberta['par']['A']['ocr'], aberta['par']['B']['ocr']
            r = (await t.js("()=>[...document.querySelectorAll('[data-lado]')].map(b=>[b.dataset.lado,b.textContent.replace(/\\s+/g,' ').trim()])")); r = {k: v.replace('\xa0', ' ') for k, v in r}; t.ok('a que estava aberta mostra o código e o número do fundo que o app tinha sorteado', set(r) == {'A', 'B'} and a in r['A'] and 'fundo 2' in r['A'].lower() and b in r['B'] and 'fundo 1' in r['B'].lower(), r)
            await t.js("esquerda('B')"); await t.js("revela()"); s = {x['id']: x for x in (await t.store())['sessoes']}; t.ok('e grava a torra que se leu', s['aberta']['desc']['fichas'][0]['alocacao'] == ['B', 'A'], s['aberta']['desc']['fichas'][0]['alocacao'])
            await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); }"); h = (await t.js("()=>document.querySelector('#app').textContent.replace(/\\s+/g,' ')")).replace('\xa0', ' '); t.ok('o Histórico diz quantas pedem conferência', re.search(r'1 sess\S+ .{0,80}confer', h), h[:500])
            abre = "async id=>{ if(!document.querySelector('[data-act=\"abrir\"]')){ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); } await tap('[data-act=\"abrir\"][data-id=\"'+id+'\"]'); return !!document.querySelector('#rIdentVelha'); }"; t.ok('a que tinha o fundo 1 na primeira torra não pede nada', not await t.js(abre, 'boa')); t.ok('a que tinha o fundo 1 na segunda pede conferência', await t.js(abre, 'feita')); av = (await t.js("()=>document.querySelector('#rIdentVelha').textContent.replace(/\\s+/g,' ')")).replace('\xa0', ' '); t.ok('e diz o que o app entendeu', a in av and b in av and 'fundo' in av.lower(), av); t.ok('o aviso cabe e lê bem', (await t.js("audit('conferir')")).endswith(': ok'), await t.js("audit('conferir')"))
            antes = s['feita']; ch = (await t.store())['sessoes'][1]['conclusao']['chave']; await t.js("tap('#rIdentVelha [data-act=\"ident-trocado\"]')"); d = (await t.store())['sessoes'][1]; t.ok('"Estava trocado" troca os lados, refaz a conclusão e guarda a de antes', d['desc']['fichas'][0]['alocacao'] == ['A', 'B'] and d['conclusao']['chave'] != ch and d['conclusao']['original']['chave'] == ch and d['atualizadaEm'] > antes['atualizadaEm'] and not await t.js("!!document.querySelector('#rIdentVelha')"), [d['desc']['fichas'][0]['alocacao'], ch, d['conclusao']['chave']])
            await t.guarda(json.dumps({'schema': 3, 'sessoes': [feita]})); await t.abre(PAG); await t.js(PREPARA); await t.js(abre, 'feita'); await t.js("tap('#rIdentVelha [data-act=\"ident-certo\"]')"); d = (await t.store())['sessoes'][0]; t.ok('"Está certo" não muda nada e não pede de novo', d['desc']['fichas'][0]['alocacao'] == ['B', 'A'] and not await t.js("!!document.querySelector('#rIdentVelha')") and 'original' not in d['conclusao'], d['desc']['sorteios'])
            await t.abre(PAG); await t.js(PREPARA); await t.js(abre, 'feita'); t.ok('nem depois de recarregar', not await t.js("!!document.querySelector('#rIdentVelha')")); await t.guarda(json.dumps({'schema': 3, 'sessoes': [feita]})); await t.abre(PAG); await t.js(PREPARA); await t.js(abre, 'feita'); await t.js("tap('#rIdentVelha [data-act=\"ident-naosei\"]')"); d = (await t.store())['sessoes'][0]; f = d['desc']['fichas'][0]
            t.ok('"Não sei dizer" guarda a ficha fora da conclusão', f['semLado'] is True and not f.get('alocacao') and f['livre'] == feita['desc']['fichas'][0]['livre'] and d['conclusao']['chave'].startswith('obs-sem-ficha'), [f.get('alocacao'), d['conclusao']['chave']]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def arquivo():
        """a sessão identificada vai e volta pelo backup; o arquivo com a identificação estragada não inventa torra nem vira código"""
        async with Tela(nav, url, 393, 791) as t:
            await t.abre(PAG); await t.js(PREPARA); await t.js(MONTA, {'a': 'OCR 369', 'b': 'OCR 370', 'marcas': {'A': '007', 'B': 'K7'}}); await t.js("tap('#btnDescMontado')"); await t.js(PROVA, {'esq': 'B', 'notas': NOTAS}); await t.js("esquerda('B')"); await t.js("revela()"); g = await t.store(); s = ultima(g); ruim = json.loads(json.dumps(s)); ruim['id'] = 'ruim'; ruim['desc']['sorteios'][0].update(marcas={'A': '<img src=x onerror="window.__xss=1">', 'B': 5}, lido={'esq': 'Z'}); ruim['desc']['fichas'][0]['alocacao'] = ['B', 'B']; ruim.pop('conclusao')
        async with Tela(nav, url, 393, 791) as u:
            await u.abre(PAG); await u.js(PREPARA); await u.js("""async txt=>{ await tap('[data-act="historico"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([txt],'b.json',{type:'application/json'})); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(400); await tap('[data-act="restaurar-ok"]'); await w(100); }""", json.dumps({'schema': 3, 'sessoes': [s, ruim]})); d = {x['id']: x for x in (await u.store())['sessoes']}
            u.ok('restaurada, a sessão é a mesma', {k: v for k, v in d[s['id']].items() if k != 'conclusao'} == {k: v for k, v in s.items() if k != 'conclusao'} and d[s['id']]['desc']['sorteios'][0]['marcas'] == {'A': '007', 'B': 'K7'}, [k for k in s if d[s['id']].get(k) != s[k]]); await u.js("async()=>{ await tap('[data-act=\"abrir\"][data-id=\"ruim\"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(200); }"); f = {x['id']: x for x in (await u.store())['sessoes']}['ruim']
            u.ok('a estragada abre sem torra inventada', f['conclusao']['chave'].startswith('obs-sem-ficha') and not f['desc']['fichas'][0].get('alocacao'), [f['conclusao']['chave'], f['desc']['fichas'][0].get('alocacao')]); u.ok('e nada vira código', not await u.js('window.__xss')); u.ok('console sem erros', not u.erros, u.erros); return t.saida + u.saida

    partes = {'cenarios': cenarios, 'marcas': marcas, 'correcao': correcao, 'naosei': naosei, 'dupla': dupla, 'antigas': antigas, 'arquivo': arquivo}; quais = [p for p in os.environ.get('IDENTIDADE', '').split(',') if p] or list(partes)
    async def uma(p):
        try: return await partes[p]()
        except Exception as e: return getattr(e, 'saida', []) + ['FALHA  %s: %s: %s' % (p, type(e).__name__, str(e)[:600])]
    return [x for r in await asyncio.gather(*[uma(p) for p in quais]) for x in r]

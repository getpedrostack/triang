"""O treino que pergunta (v2.34): o que se fez às cegas fica guardado como aconteceu, volta no dia certo, sobrevive à recarga e ao backup, e um toque dobrado não responde por ninguém.

A conta das voltas e das perguntas está em testes/treino.js (Node). Aqui é a tela: o que se toca, o que se lê e o que fica gravado.
"""
import asyncio, json, re, time
from primeirouso import todos
from toques import toca_em

DIA = 864e5
TX = "()=>document.querySelector('#app').innerText.replace(/\\xa0/g,' ')"
H1 = "()=>document.querySelector('#app h1').textContent.replace(/\\xa0/g,' ')"
ABRE = "async id=>{ await tap('[data-act=\"home\"]'); await tap('#btnTreino'); await tap(document.querySelector('#trLista [data-id=\"'+id+'\"]')); }"
# em cada lugar, o nome marcado. Um de cada, sempre: é o que há na mesa
MARCADO = "()=>[...document.querySelectorAll('#trLugares .seg')].map(g=>[...g.children].filter(b=>b.getAttribute('aria-pressed')==='true').map(b=>b.textContent).join('+'))"
FIM = ['Secura', 'Amargor', 'Acidez']

def ha(dias, era=None, ident='fim', quis=FIM):
    """uma rodada feita há tantos dias, ao meio-dia"""
    t = time.localtime(time.time() - dias * 86400); return {'t': int(time.mktime((t.tm_year, t.tm_mon, t.tm_mday, 12, 0, 0, 0, 0, -1)) * 1000), 'id': ident, 'quis': quis, 'era': era or quis}

async def treino(nav, url, Tela, sessoes):
    ses = json.loads(sessoes)
    async def ciclo():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('#btnTreino')"); b = await t.js("()=>document.querySelector('#btnTreinar').textContent"); t.ok('o primeiro uso começa pelo que mais se confunde no fim do gole', 'Secura × amargor × acidez' in b, b)
            await t.js("tap('#btnTreinar')"); tx = await t.js(TX); r = await t.js("()=>({ refs:document.querySelectorAll('.trio > div').length, ordem:[...document.querySelectorAll('.passos b')].map(e=>e.textContent) })")
            t.ok('as três referências, a ordem combinada e o que iguala os copos', r == {'refs': 3, 'ordem': [' · '.join(FIM)]} and 'perder o gás' in tx, r); await t.js("tap('#btnTreinoVirar')")
            t.ok('chega marcado como se tudo tivesse dado certo', await t.js(MARCADO) == FIM and await t.js("()=>document.querySelector('#btnTreinoOk').textContent") == 'Tudo certo', await t.js(MARCADO)); ruim = []
            for i, j in ((0, 1), (2, 1), (1, 1), (0, 2), (2, 2), (2, 0), (1, 0), (0, 0), (1, 2), (1, 2)):
                await t.js("s=>tap(s)", '[data-trlugar="%d:%d"]' % (i, j)); m = await t.js(MARCADO); b = await t.js("()=>document.querySelector('#btnTreinoOk').textContent"); n = sum(x == y for x, y in zip(m, FIM))
                if sorted(m) != sorted(FIM) or m[i] != FIM[j] or b != ('Tudo certo' if n == 3 else 'Guardar: %d de 3 no lugar' % n): ruim.append([i, j, m, b])
            t.ok('em qualquer ordem de toques, um copo de cada na mesa, e o botão diz quantos no lugar', not ruim, ruim); era = await t.js(MARCADO)
            t.ok('nada gravado antes de guardar', not (await t.store()).get('treino') if await t.js("()=>!!localStorage.getItem('triangulo_ocr_v3')") else True); await t.js("tap('#btnTreinoOk')"); await t.js('w(600)'); reg = (await t.store())['treino']
            t.ok('guarda o que aconteceu, e só', len(reg) == 1 and reg[0]['id'] == 'fim' and reg[0]['quis'] == FIM and reg[0]['era'] == era and sorted(reg[0]) == ['era', 'id', 'quis', 't'], reg); tx = await t.js(TX)
            t.ok('o erro diz o que trocou e quando volta', 'Você trocou' in tx and 'amanhã' in tx and 'Compare de novo' in tx, tx[:200]); await t.js("tap('#btnTreinoCorrigir')"); t.ok('corrigir volta com as mesmas marcas', await t.js(MARCADO) == era, await t.js(MARCADO))
            for i in range(3): await t.js("s=>tap(s)", '[data-trlugar="%d:%d"]' % (i, i))
            await t.js("tap('#btnTreinoOk')"); await t.js('w(600)'); reg = (await t.store())['treino']; tx = await t.js(TX); t.ok('a rodada corrigida fica no lugar da errada', len(reg) == 1 and reg[0]['era'] == FIM, reg)
            t.ok('o acerto vem com a chance de ser sorte', '1 vez em 6' in tx and 'A volta é amanhã' in tx, tx[:200]); await t.js("tap('#btnTreinoDeNovo')"); await t.js("tap('#btnTreinoVirar')"); await t.js("tap('[data-trlugar=\"0:1\"]')"); await t.js("tap('#btnTreinoOk')"); await t.js("tap('#btnTreinoParar')"); await t.js('w(600)'); tx = await t.js(TX)
            t.ok('a segunda rodada do dia entra na conta e não mexe na volta', len((await t.store())['treino']) == 2 and 'Tudo certo · volta amanhã' in tx, tx[:300]); t.ok('feito um hoje, basta', 'Por hoje, basta. A próxima volta é amanhã: Secura × amargor × acidez.' in tx and not await t.js("()=>!!document.querySelector('#btnTreinar')"), tx[:200])
            await t.js("tap('[data-act=\"home\"]')"); t.ok('no início, sem nada para hoje, só o convite', 'Às cegas, com o que há na cozinha' in await t.js("()=>document.querySelector('#btnTreino').textContent")); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def volta():
        async with Tela(nav, url, 390, 844) as t:
            async def com(*reg): await t.guarda(json.dumps({'schema': 3, 'sessoes': ses['sessoes'][:1], 'treino': list(reg)})); await t.abre(); await t.js("tap('[data-act=\"home\"]')")
            await com(ha(1)); i = await t.js("()=>document.querySelector('#btnTreino').textContent"); t.ok('o início avisa que está na hora de repetir', 'Para agora: Secura × amargor × acidez' in i, i); await t.js("tap('#btnTreino')"); tx = await t.js(TX)
            t.ok('e a lista diz por quê', 'Você acertou tudo há 1 dia. Acertar outra vez agora é o que mostra memória.' in tx and 'Hora de repetir' in tx, tx[:300]); await t.js("async()=>{ await tap('#btnTreinar'); await tap('#btnTreinoVirar'); await tap('#btnTreinoOk'); }"); tx = await t.js(TX)
            t.ok('certo depois do intervalo: o próximo é maior', 'Certo depois de 1 dia de intervalo. A próxima volta é em 3 dias.' in tx, tx[:200])
            await com(ha(4), ha(3), ha(0)); await t.js("tap('#btnTreino')"); tx = await t.js(TX); t.ok('a lista guarda o maior intervalo lembrado', 'Certo depois de 3 dias · volta em 7 dias' in tx, tx[:400])
            await com(ha(2, ['Amargor', 'Secura', 'Acidez'])); await t.js("tap('#btnTreino')"); tx = await t.js(TX); t.ok('o erro volta primeiro, dizendo o que trocou', 'Na última vez, você trocou secura e amargor. Depois de uma noite, vale tentar de novo.' in tx and 'Trocou secura e amargor · hora de tentar de novo' in tx, tx[:400])
            await com(ha(1, ['Mel', 'Rapadura'], 'par:Mel|Rapadura', ['Mel', 'Rapadura'])); await t.js("tap('#btnTreino')"); l = await t.js("()=>[...document.querySelectorAll('#trLista .i-t')].map(e=>e.firstChild.textContent)"); t.ok('um par feito às cegas entra na lista, antes dos dez', l[0] == 'Mel × rapadura' and len(l) == 11, l[:3])
            await t.js("async()=>{ await tap('#btnTreinar'); await tap('#btnTreinoVirar'); }"); t.ok('com dois copos, esquerda e direita', await t.js("()=>[...document.querySelectorAll('#trLugares .pn')].map(e=>e.textContent)") == ['Esquerda', 'Direita']); await t.js("tap('#btnTreinoOk')")
            tx = await t.js(TX); t.ok('e a volta conta igual', 'Certo depois de 1 dia de intervalo' in tx, tx[:200]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def duvida():
        async with Tela(nav, url, 390, 844) as t:
            st = json.loads(sessoes); s = next(x for x in st['sessoes'] if x.get('status') == 'revelada' and x.get('desc', {}).get('fichas') and not x.get('demo')); f = next(f for f in s['desc']['fichas'] if f['travada'] and not f.get('ladoPendente'))
            f['descritores'] = [{'pos': 0, 'familia': 'Doce e caramelo', 'termo': 'Caramelo', 'origem': 'guia', 'certeza': 'dúvida'}]; await t.guarda(json.dumps({'schema': 3, 'sessoes': [s]})); await t.abre(); await t.js("tap('[data-act=\"home\"]')"); await t.js("tap('#btnTreino')")
            b = (await t.js("()=>document.querySelector('#btnTreinar').textContent")).replace('\xa0', ' '); par = '%s × %s' % (s['par']['A']['ocr'], s['par']['B']['ocr']); t.ok('a dúvida de uma prova vira o exercício de agora, e diz qual prova', par in b and 'em dúvida sobre caramelo' in b and 'Mel × caramelo' in b, b)
            await t.js("()=>document.querySelectorAll('#app details').forEach(d=>d.open=true)"); tx = await t.js(TX); t.ok('famílias anotadas: em quantas provas, e se foi com ajuda', re.search(r'Doce e caramelo em 1 prova, só com ajuda', tx) and 'e não o quanto acerta' in tx, tx[-900:]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def palavras():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('#btnTreino')"); await t.js("tap('#btnPalavras')"); ruim = []; disse = []
            for i in range(6):
                q = await t.js("()=>({ h1:document.querySelector('#app h1').textContent, dica:document.querySelector('.lead b').textContent.replace(/\\.$/,''), ops:[...document.querySelectorAll('[data-trdisse]')].map(b=>b.dataset.trdisse), prox:document.querySelector('#btnTreinoProx').disabled })")
                # a resposta certa, refeita da biblioteca: a característica é de uma das duas
                certa = await t.js("([a,b,q,d])=>{ const l=OCRLEX.separa(a,b).find(x=>x[0]===q), n=x=>x.replace(/\\xa0/g,' ').toLowerCase(); return l?(n(l[1])===n(d)?a:n(l[2])===n(d)?b:null):null; }", [*q['ops'], q['h1'].replace('\xa0', ' '), q['dica']]); diz = q['ops'][i % 2]; disse.append([certa, [x for x in q['ops'] if x != certa][0], int(diz == certa)])
                await t.js("n=>tap(document.querySelector('[data-trdisse=\"'+n+'\"]'))", diz); a = await t.js("()=>document.querySelector('#trPorque').innerText"); outra = [x for x in q['ops'] if x != diz][0]
                await t.js("n=>tap(document.querySelector('[data-trdisse=\"'+n+'\"]'))", outra); b = await t.js("()=>[document.querySelector('#trPorque').innerText, document.querySelector('[data-trdisse][aria-pressed=true]').dataset.trdisse, document.querySelector('#btnTreinoProx').disabled]")
                if not certa or not q['prox'] or not a.startswith('Certo.' if diz == certa else 'É ') or b != [a, diz, False]: ruim.append([q, certa, diz, a, b])
                if i == 2: await t.js('w(600)'); meio = (await t.store())['treino'][-1]['r']
                await t.js("tap('#btnTreinoProx')")
            t.ok('seis perguntas: a primeira resposta vale, a segunda não muda, e o certo é o da biblioteca', not ruim, ruim[:1]); await t.js('w(600)'); reg = (await t.store())['treino']; t.ok('o que se respondeu está gravado, já no meio', len(reg) == 1 and reg[0]['r'] == disse and meio == disse[:3], [reg, disse])
            n = sum(x[2] for x in disse); tx = await t.js(TX); t.ok('no fim, quantas certas e quantas seriam por sorte', '%d de 6 certas' % n in tx and 'Por sorte, seriam 3.' in tx, tx[:120]); l = await t.js("()=>[...document.querySelectorAll('.lista [data-act=\"treino-abrir\"]')].map(b=>b.dataset.id)")
            t.ok('cada errada leva ao mesmo par, às cegas', len(l) == 6 - n and all(set(i[4:].split('|')) == set(x[:2]) for i, x in zip(l, [x for x in disse if not x[2]])), [l, disse]);
            if l: await t.js("tap('.lista [data-act=\"treino-abrir\"]')"); t.ok('que abre com as duas referências', await t.js("()=>document.querySelectorAll('.trio > div').length") == 2)
            await t.js("tap('[data-act=\"treino\"]')"); tx = await t.js(TX); t.ok('a lista soma as respostas', 'Até aqui, %d de 6 certas; por sorte, seria a metade.' % n in tx, tx[:500]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def recarga():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(ABRE, 'cacau'); await t.abre(); t.ok('recarregado com os copos na mesa: as instruções do mesmo exercício', (await t.js(H1)).startswith('Cacau ×') and await t.js("()=>!!document.querySelector('#btnTreinoVirar')"), await t.js(H1))
            await t.js("tap('#btnTreinoVirar')"); await t.js("tap('[data-trlugar=\"0:1\"]')"); await t.abre(); t.ok('e quem recarrega na conferência também não perde o exercício', (await t.js(H1)).startswith('Cacau ×'), await t.js(H1)); st = await t.js("()=>JSON.parse(localStorage.getItem('triangulo_ocr_v3')||'{}').treino||[]"); t.ok('sem guardar o que ninguém confirmou', st == [], st)
            await t.js("tap('[data-act=\"treino\"]')"); await t.js('w(500)'); await t.abre(); t.ok('sem exercício aberto, recarregar volta ao início', await t.js("()=>!!document.querySelector('#btnTreino')")); await t.js("async()=>{ await tap('#btnTreino'); await tap('#btnPalavras'); await tap('[data-trdisse]'); }"); await t.abre(); st = (await t.store())['treino']
            t.ok('as palavras respondidas ficam, mesmo saindo no meio', len(st) == 1 and len(st[0]['r']) == 1, st); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def dobrado():
        """o botão da tela seguinte cai no mesmo lugar: três toques em “Virei os copos” não podem dizer “Tudo certo”"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(ABRE, 'fim'); await t.js('w(900)'); c = await t.ctx.new_cdp_session(t.pg); p = "s=>{ const r=document.querySelector(s).getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }"; x, y = await t.js(p, '#btnTreinoVirar'); h = time.time() + .2
            for k in range(3): await toca_em(c, h + k * .18, x, y)
            await t.js('w(500)'); st = await t.js("()=>JSON.parse(localStorage.getItem('triangulo_ocr_v3')||'{}').treino||[]"); t.ok('três toques seguidos param na conferência', await t.js("()=>!!document.querySelector('#trLugares')") and st == [], [await t.js(H1), st])
            await t.js("tap('[data-act=\"treino\"]')"); await t.js("tap('#btnPalavras')"); await t.js("tap('[data-trdisse]')"); await t.js('w(900)'); x, y = await t.js(p, '#btnTreinoProx'); h = time.time() + .2
            for k in range(3): await toca_em(c, h + k * .18, x, y)
            await t.js('w(500)'); tx = await t.js(TX); t.ok('e em “Próxima”, uma pergunta de cada vez', 'Palavras 2 de 6' in tx, tx[:60]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def backup():
        reg = [ha(5), ha(1), {'t': ha(1)['t'] + 9, 'id': 'palavras', 'r': [['Mel', 'Caramelo', 1], ['Jasmim', 'Rosa', 0]]}]; so = {'schema': 3, 'sessoes': ses['sessoes'][:3], 'treino': reg}
        async def poe(t, o): await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); }"); await t.pg.set_input_files('#fileRestaurar', files=[{'name': 'b.json', 'mimeType': 'application/json', 'buffer': json.dumps(o).encode('utf-8')}]); await t.pg.wait_for_selector('.modal'); return (await t.js("()=>document.querySelector('.modal').innerText")).replace('\xa0', ' ')
        async with Tela(nav, url, 390, 844) as t:
            await t.guarda(json.dumps(so)); await t.abre(); await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); }")
            async with t.pg.expect_download() as d: await t.js("tap(btn(/Baixar backup/))")
            arq = json.loads(open(await (await d.value).path(), encoding='utf-8').read()); t.ok('o backup leva o treino', arq.get('treino') == reg, arq.get('treino'))
        async with Tela(nav, url, 390, 844) as u:
            await u.abre(); tx = await poe(u, arq); t.ok('num aparelho novo, a prévia conta as rodadas', re.search(r'Rodadas de treino \(entram\)\s*3', tx) and 'Restaurar 3' in tx, tx); await u.js("tap('#restOk')"); await u.js('w(600)'); st = await u.store(); t.ok('e elas entram inteiras', st.get('treino') == reg and len(st['sessoes']) == 3, st.get('treino'))
            tx = await poe(u, arq); t.ok('de novo: nada para entrar', 'treino' not in tx and not await u.js("()=>!!document.querySelector('#restOk')"), tx); await u.js("tap(btn(/Cancelar|Nada|Fechar/))"); mais = dict(arq, treino=reg + [ha(0)] + [{'t': 'x'}, None, {'t': 1, 'id': 'fim', 'quis': FIM, 'era': ['<img src=x>'] * 3}]); tx = await poe(u, mais)
            t.ok('só treino novo: o botão diz isso, e o que veio estragado fica de fora', re.search(r'entram\)\s*1\b', tx) and 'Restaurar o treino' in tx, tx); await u.js("tap('#restOk')"); await u.js('w(600)'); st = (await u.store())['treino']; t.ok('entra só o que está inteiro', st == reg + [ha(0)], st)
            await u.js("()=>{ const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')); delete s.ultimoBackupEm; localStorage.setItem('triangulo_ocr_v3', JSON.stringify(s)); }"); await u.abre(); await poe(u, dict(arq, sessoes=arq['sessoes'] + [dict(arq['sessoes'][0], id='nova')])); await u.js("tap('#restOk')"); await u.js('w(600)')
            t.ok('um arquivo sem todas as rodadas daqui não conta como backup', not (await u.store()).get('ultimoBackupEm'), (await u.store()).get('ultimoBackupEm')); t.ok('console sem erros', not t.erros + u.erros, t.erros + u.erros); return t.saida
    async def leitura():
        async with Tela(nav, url, 390, 844) as t:
            await t.guarda(json.dumps({'schema': 9, 'sessoes': []})); await t.abre(); await t.js(ABRE, 'fim'); await t.js("tap('#btnTreinoVirar')"); await t.js("tap('#btnTreinoOk')"); tx = await t.js(TX); await t.js('w(600)')
            t.ok('só leitura: a conta aparece, com o aviso de que não ficou guardada', 'Tudo no lugar' in tx and 'não foi guardada' in tx and await t.store() == {'schema': 9, 'sessoes': []}, tx[:300]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def antiga():
        """uma versão arquivada usa a mesma chave: abrir e mexer nela não pode apagar o treino que ela não conhece"""
        async with Tela(nav, url, 390, 844) as t:
            reg = [ha(5), ha(1)]; await t.guarda(json.dumps({'schema': 3, 'sessoes': ses['sessoes'][:2], 'treino': reg})); await t.abre('/versoes/index_v2-33_e103207f.html'); await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"abrir\"]'); await dobras(); const f=document.querySelector('[data-bind=\"proximo.criterio\"]'); f.value+=' x'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(700); }")
            st = await t.store(); t.ok('a v2.33 grava a sessão e devolve o treino intacto', st.get('treino') == reg and st['sessoes'] != ses['sessoes'][:2], st.get('treino')); return t.saida
    return await todos(ciclo(), volta(), duvida(), palavras(), recarga(), dobrado(), backup(), leitura(), antiga())

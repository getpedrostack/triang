"""O primeiro uso: cada tela explicada pela própria ajuda, as opções ditas antes de tocar nelas, o relatório de exemplo, e a sessão apagada por engano.

ajuda390, ajuda768: nas 50 telas do caminho (55 menos as janelas), o botão de ajuda explica a tela em que a pessoa está; cabe sem rolar; não traz código nem nome, porque abre
também nas telas de prova; e devolve o foco. Que toda tela tenha a sua, testes/desenho.js confere no código.
primeirouso: o relatório de exemplo a um toque do início, completo; toda opção da configuração com uma linha que a explica; a regra do triângulo só onde há triângulo;
Enter passa ao campo seguinte; "Sua ficha" para quem prova sozinho; e o Histórico vazio sem o que ainda não serve.
apagar: a sessão apagada volta inteira, no mesmo lugar da lista e na tela de onde saiu, por um toque ou Ctrl+Z; e o app não diz que apagou quando não pode gravar.
Até a v2.28 a ajuda era a mesma em todas as telas, e apagar uma sessão não tinha volta.
"""
import asyncio, json, pathlib
from rodar import TELAS
from toques import PREPARA

async def todos(*partes):
    """as partes ao mesmo tempo; a que quebra não esconde o resultado das outras"""
    async def uma(p):
        try: return await p
        except Exception as e: return getattr(e, 'saida', []) + ['FALHA  %s: %s' % (type(e).__name__, str(e)[:300])]
    return sum(await asyncio.gather(*map(uma, partes)), [])

# o mesmo grupo de telas, a mesma ajuda; grupos diferentes, ajudas diferentes (o mapa de quem prova sozinho tem a sua: ali é a pessoa que monta e prova)
GRUPO = {'mapa com marcas': 'mapa', 'bancada pó': 'livre', 'bancada infusão': 'livre', 'bancada quebra': 'livre', 'bancada aroma': 'livre', 'lado conferido': 'lado', 'par água': 'par espera', 'par sem relógio': 'par espera', 'par escolhida': 'par prova', 'setup dedicado': 'setup', 'setup semelhança': 'setup', 'setup A/B embaralhar aberto': 'setup', 'setup com .alog': 'setup', 'passo1': 'notas', 'passo2': 'notas',
         'relatório A/B fechado': 'relatório', 'relatório A/B aberto': 'relatório', 'demonstração aberta': 'relatório',
         'configuração em pares': 'setup', 'relatório em pares fechado': 'relatório', 'relatório em pares aberto': 'relatório', 'par entrega': 'tri entrega', 'par guardadas': 'par registrada', 'par descanso': 'par registrada', 'início com série à espera': 'home', 'treino no lugar': 'treino com troca', 'treino palavra respondida': 'treino palavra', 'histórico com pares': 'histórico'}
VE_AJUDA = r"""()=>{ const a=window.audit; window.audit=async n=>{ if(!document.querySelector('.modal')){
    await tap('#helpBtn'); const b=document.querySelector('.modal .box'), t=e=>e?e.textContent.replace(/\s+/g,' ').trim():'', aj=b.querySelector('.ajuda');
    const r={ titulo:t(b.querySelector('h2')), tela:t(aj), itens:aj?aj.children.length:0, dobras:[...b.querySelectorAll('details')].map(d=>[t(d.querySelector('summary')),d.open]), rola:b.scrollHeight-b.clientHeight, vaza:(b.textContent.match(/\b(?:349|350|701|702|Ana|Bruno)\b/)||[''])[0], focoDentro:b.contains(document.activeElement) };
    await tap([...b.querySelectorAll('button')].find(x=>/^Entendi$/.test(x.textContent.trim()))); r.foco=document.activeElement.id; r.fechou=!document.querySelector('.modal'); await window.anota(n,r); }
  return a(n); }; }"""

async def ajuda(nav, url, Tela, l, a):
    async with Tela(nav, url, l, a) as t:
        V = {}
        async def anota(_, nome, r): V[nome] = r
        await t.ctx.expose_binding('anota', anota); await t.abre(); await t.js(VE_AJUDA); r = await t.roda('walk.js'); t.ok(' · '.join(r), len(r) == 2)
        t.ok('a ajuda abre em todas as telas do caminho', list(V) == [n for n in TELAS if not n.startswith('janela')] and all(v['fechou'] for v in V.values()), len(V))
        sem = [n for n, v in V.items() if not (60 <= len(v['tela']) <= 520 and 2 <= v['itens'] <= 4)]; t.ok('e começa pelo que a pessoa tem na frente, em 2 a 4 frases', not sem, sem)
        por = {}; [por.setdefault(v['tela'], set()).add(GRUPO.get(n, n)) for n, v in V.items()]; mist = [sorted(g) for g in por.values() if len(g) > 1]
        t.ok('cada tela tem a sua: %d textos para %d telas diferentes' % (len(por), len({GRUPO.get(n, n) for n in V})), not mist and len(por) == len({GRUPO.get(n, n) for n in V}), mist)
        t.ok('nenhum código nem nome na ajuda, que abre também nas telas de prova', not any(v['vaza'] for v in V.values()), {n: v['vaza'] for n, v in V.items() if v['vaza']})
        rola = {n: v['rola'] for n, v in V.items() if v['rola'] > 1}; t.ok('cabe na janela sem rolar', not rola, rola)
        t.ok('o resto fica a um toque: as palavras do app e o porquê do método', all(v['dobras'] == [['Palavras do app', False], ['Por que este método', False]] for v in V.values()), next(iter(V.values()))['dobras'])
        t.ok('o foco entra na janela e volta ao botão', all(v['focoDentro'] and v['foco'] == 'helpBtn' for v in V.values()), {n: v['foco'] for n, v in V.items() if v['foco'] != 'helpBtn'})
        await t.js("tap('#helpBtn')"); k = t.pg.keyboard; onde = "()=>{ const e=document.activeElement; return e.closest('.modal')?e.textContent.replace(/\\s+/g,' ').trim():'fora da janela'; }"; L = []
        for tecla in ('Tab', 'Tab', 'Tab', 'Tab', 'Shift+Tab', 'Shift+Tab', 'Shift+Tab'): await k.press(tecla); L.append(await t.js(onde))
        t.ok('o teclado chega às duas dobras e não sai da janela', L == ['Palavras do app', 'Por que este método', 'Preferências', 'Entendi', 'Preferências', 'Por que este método', 'Palavras do app'], L)
        p = await t.js("""async()=>{ document.querySelectorAll('.modal details').forEach(d=>d.open=true); const t=e=>e.textContent.replace(/\\s+/g,' ').trim(); return { dt:[...document.querySelectorAll('.modal dt')].map(t), dd:[...document.querySelectorAll('.modal dd')].map(e=>t(e).length), porque:document.querySelectorAll('.modal .prosa > p').length, audit:await audit('ajuda aberta') }; }""")
        falta = [x for x in ('Controle', 'Variante', 'Travar', 'Tríade', 'Limiar', 'pd', 'Semelhança', 'Sustentada', 'Sinal', 'Descritor') if not any(x.lower() in d.lower() for d in p['dt'])]
        t.ok('as palavras que o app usa estão explicadas, cada uma em uma ou duas linhas', not falta and len(p['dt']) == len(p['dd']) and all(20 <= n <= 230 for n in p['dd']), [falta, p['dd']]); t.ok('o porquê do método continua inteiro', p['porque'] == 15, p['porque'])
        t.ok('com tudo aberto, nada passa da borda', p['audit'].endswith(': ok'), p['audit']); t.ok('console sem erros', not t.erros, t.erros); return t.saida

VISTO = "s=>{ const e=document.querySelector(s); return !!e&&e.checkVisibility(); }"
TEXTO = "()=>document.querySelector('#app').innerText.replace(/\\xa0/g,' ')"
MARCAS = """()=>[...document.querySelectorAll('.pl')].filter(e=>e.checkVisibility()).map(l=>{ const b=l.getBoundingClientRect(); return [...l.querySelectorAll('b')].map(m=>{ const r=m.getBoundingClientRect(); return Math.round((r.left+r.width/2-b.left)/b.width*100)/10; }); })"""

ESCALA = """()=>{ const cx=e=>{ const r=e.getBoundingClientRect(); return r.left+r.width/2; }, n=[...document.querySelectorAll('.perfil thead .pl-n b')].filter(e=>e.checkVisibility()), m=[...(document.querySelector('.perfil .pl')||document.createElement('i')).querySelectorAll('b')]; return [n.map(e=>e.textContent), n.length===m.length?Math.max(0,...n.map((e,i)=>Math.abs(cx(e)-cx(m[i])))):99]; }"""

async def primeirouso(nav, url, Tela, tres):
    async def exemplo():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); t.ok('sem sessão nenhuma, o início leva ao relatório de exemplo', await t.js(VISTO, '#btnExemplo')); nome = await t.js("document.querySelector('#btnExemplo').textContent"); await t.js("tap('[data-act=\"historico\"]')"); no_hist = await t.js("document.querySelector('#btnDemo').textContent"); t.ok('com o mesmo nome no início e no Histórico', nome == no_hist and 'demonstração' in nome, [nome, no_hist]); await t.js("tap('[data-act=\"home\"]')"); await t.js("tap('#btnExemplo')"); tx = await t.js(TEXTO)
            t.ok('o exemplo é um relatório, marcado como demonstração', 'O que percebi na xícara' in tx and 'emonstração' in tx, tx[:160]); await t.js('dobras()'); tx = await t.js(TEXTO)
            t.ok('com fichas cegas e hora da prova, como numa sessão de verdade', '2 fichas cegas' in tx and 'sem registro' not in tx and 'não cronometrad' not in tx, [x for x in ('sem registro', 'não cronometrad') if x in tx])
            x = await t.js("[...document.querySelectorAll('#rSintese li:first-child .am-txt')].map(e=>e.textContent.replace(/\\s+/g,' '))"); t.ok('a primeira coisa que se lê é o que há em cada xícara', len(x) == 2 and x[0].startswith('ACaramelo') and x[1].startswith('BPêssego (aroma)') and all('retrogosto: ' in y for y in x), x)
            m = await t.js(MARCAS); t.ok('a régua do perfil mostra onde ficam o 0, o 5 e o 10', len(m) == 6 and all(x == [0, 5, 10] for x in m), m[:2])
            L = [await t.js(ESCALA)]; await t.pg.set_viewport_size({'width': 768, 'height': 1024}); await t.js('w(400)'); L.append(await t.js(ESCALA)); await t.pg.set_viewport_size({'width': 390, 'height': 844}); await t.js('w(400)')
            t.ok('com o número em cima de cada marca, no celular e no tablet', all(n == ['0', '5', '10'] and d <= 1 for n, d in L), L)
            await t.js("tap('[data-act=\"home\"]')"); t.ok('ver o exemplo não conta como sessão: o convite continua', await t.js(VISTO, '#btnExemplo')); await t.js("tap('#btnExemplo')"); s = (await t.store())['sessoes']; t.ok('e não se acumula', [bool(x.get('demo')) for x in s] == [True], len(s))
            t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def opcoes():
        async with Tela(nav, url, 390, 844) as t:
            mudas = "()=>[...document.querySelectorAll('.opcoes button')].filter(b=>b.checkVisibility()&&!(b.querySelector('small')||{textContent:''}).textContent.trim()).map(b=>b.textContent.trim())"
            await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); tx = await t.js(TEXTO); m = await t.js(mudas); t.ok('toda opção tem uma linha que a explica, sem precisar tocar', not m and await t.js("document.querySelectorAll('.opcoes button').length") == 7, m)
            t.ok('quem chega sabe o que é controle e o que é variante', await t.js("[...document.querySelectorAll('#app .secao')][0].innerText.includes('já usa')"), await t.js("[...document.querySelectorAll('#app .secao')][0].innerText"))
            t.ok('na A/B não há regra de teste, e a tela não fala dela', 'regra de análise' not in tx.lower() and not await t.js("!!document.querySelector('[data-key=\"setup-avancado\"]')"), [x for x in tx.split('\n') if 'regra de an' in x.lower()])
            lead = "document.querySelector('#app .lead').textContent"; t.ok('o que não muda depois de travar é o plano', await t.js(lead) == 'Depois de travar, o plano não muda.', await t.js(lead))
            await t.js("tap(btn(/^Só triângulo/))"); m = await t.js(mudas); t.ok('com triângulo, a regra aparece, com o limiar', await t.js("!!document.querySelector('[data-key=\"setup-avancado\"]')") and 'regra de análise' in await t.js(lead), await t.js(lead)); t.ok('e a pergunta do triângulo também explica as duas respostas', not m, m)
            await t.js("tap(btn(/^Semelhança/))"); m = await t.js(mudas); t.ok('com semelhança também', not m, m); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def teclado():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); k = t.pg.keyboard; L = []; foco = "()=>document.activeElement.id"
            await t.js("document.querySelector('#fA').focus()")
            for txt in ('OCR 901', 'OCR 902', 'Arara P17', 'mais doçura'): await k.type(txt); await k.press('Enter'); L.append(await t.js(foco))
            t.ok('Enter passa ao campo seguinte, na ordem da tela', L == ['fB', 'fLote', 'fObjetivo', 'fMudancas'], L)
            v = await t.js("['fA','fB','fLote','fObjetivo'].map(i=>document.getElementById(i).value)"); t.ok('sem mexer no que se escreveu', v == ['OCR 901', 'OCR 902', 'Arara P17', 'mais doçura'], v)
            await k.type('gás'); await k.press('Enter'); await k.type('ar'); r = await t.js("[document.activeElement.id, document.querySelector('#fMudancas').value]"); t.ok('no campo de várias linhas, Enter continua sendo linha nova', r == ['fMudancas', 'gás\nar'], r)
            d = await t.js("['fA','fB','fLote','fObjetivo'].map(i=>document.getElementById(i).enterKeyHint)"); t.ok('e o teclado do celular mostra "próximo"', d == ['next'] * 4, d)
            await t.js("(async()=>{ await dobras(); const c=[...document.querySelectorAll('#app input[type=text]')].filter(e=>e.checkVisibility()&&!e.dataset.enter).pop(); c.focus(); window.ult=c; })()"); await k.press('Enter'); t.ok('no último campo, Enter fecha o teclado', await t.js("document.activeElement!==ult&&!document.activeElement.matches('input,textarea')"), await t.js(foco))
            t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def sozinho():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); T = []; ve = lambda: t.js(TEXTO)
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); })()"); T.append(await ve()); await t.js("aFicha()"); T.append(await ve()); falta = "()=>document.querySelector('#fichaFalta').textContent"
            L = [await t.js(falta)]; marca = "n=>{ [...document.querySelectorAll('#app input[type=range]')].slice(0,n).forEach(e=>{ e.value=5; e.dispatchEvent(new Event('input',{bubbles:true})); }); return w(); }"; await t.js(marca, 5); L.append(await t.js(falta)); await t.js(marca, 6); L.append(await t.js(falta))
            t.ok('o botão conta as notas que ficaram em branco', L == ['6 notas em branco', '1 nota em branco', ''], L)
            for _ in range(3): await t.js('tap(prox())'); T.append(await ve())
            await t.js("tap('[data-act=\"ficha-ok\"]')"); T.append(await ve()); sua = [x.split('\n') for x in T]; t.ok('sozinho, a ficha é "Sua ficha" em todos os passos', len(T) == 6 and all(any(l.startswith('Sua ficha') for l in x) for x in sua) and not any('Ficha de Você' in x for x in T), [x[:3] for x in sua])
            await t.js("(async()=>{ await tap('[data-pref=\"0\"]'); await tap('#btnTravarFicha'); await esquerda('A'); await revela(); await tap('[data-act=\"home\"]'); })()")
            t.ok('com uma sessão de verdade, o convite ao exemplo sai do início', not await t.js("!!document.querySelector('#btnExemplo')")); await t.js("tap('[data-act=\"nova\"]')"); t.ok('e a explicação de controle e variante, da configuração', not await t.js("[...document.querySelectorAll('#app .secao')][0].innerText.includes('já usa')")); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def modos():
        """a ajuda diz o que a tela pede no modo em uso: sozinho, quem monta também prova, e a xícara é levantada na hora de responder"""
        AJ = "async()=>{ await tap('#helpBtn'); const x=document.querySelector('.modal .ajuda').innerText.replace(/\\s+/g,' '); await tap([...document.querySelectorAll('.modal button')].find(b=>/^Entendi$/.test(b.textContent.trim()))); return x; }"
        async def anda(modo, mod, nomes, passos):
            async with Tela(nav, url, 390, 844) as t:
                await t.abre(); await t.js(PREPARA); await t.js("async([a,b,n])=>{ await nova(new RegExp(a),new RegExp(b),n); await tap('#btnTravar'); }", [modo, mod, nomes]); L = [await t.js(AJ)]
                for p in passos: await t.js("async s=>{ for(const x of s.split(' > ')) await (x==='prova'?aProva():tap(x)); }", p); L.append(await t.js(AJ))
                return L
        sos, sod, rev, dup = await asyncio.gather(anda('^Embaralhar', '^Só triângulo', [], ['#btnPreparar', '#btnMontado', 'prova']), anda('^Embaralhar', '^Comparação cega', ['Ana', 'Bruno'], ['#btnDescVerMapa']),
            anda('^Revezamento', '^Só triângulo', ['Ana', 'Bruno'], ['#btnPreparar', '#btnMontado', '#btnProntoProvar', 'prova']), anda('^Revezamento', '^Comparação cega', ['Ana', 'Bruno'], ['#btnDescVerMapa']))
        async with Tela(nav, url, 390, 844) as t:
            outro = [x for x in sos + sod if any(p in x for p in ('quem prepara', 'só essa pessoa', 'não preenche ficha', 'não prova este par', 'Entregue o aparelho'))]
            t.ok('embaralhando sem olhar, a ajuda não manda chamar outra pessoa para montar', not outro and any('também monta' in x for x in sod[:1]), outro or sod[:1]); t.ok('e diz para levantar a xícara escolhida, como a tela', 'levante só essa' in sos[3] and 'número embaixo' in sos[3], sos[3]); t.ok('antes da hora, a ajuda diz por que a pergunta não aparece', all('só aparece aos 8 min' in x and 'levante' not in x for x in (sos[2], rev[3])), [sos[2], rev[3]])
            t.ok('com outra pessoa montando, diz quem vê o mapa, e quem prova não levanta xícara', 'só essa pessoa vê o mapa' in rev[0] and 'Só quem prepara' in rev[1] and 'Marque a que parece diferente' in rev[4] and 'levante' not in rev[4] and 'não preenche ficha' in dup[0] and 'não prova este par' in dup[1], [rev, dup]); return t.saida
    async def vazio():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); tx = await t.js(TEXTO); r = [await t.js(VISTO, x) for x in ('#btnBackup', '#btnExportCaderno', '#btnRestaurar', '#btnDemo')]
            t.ok('histórico vazio: só o que já serve, restaurar e ver o exemplo', r == [False, False, True, True], r); t.ok('sem conselho sobre muitas sessões', 'estatística' not in tx, tx[:200])
            await t.guarda(tres); await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); r = [await t.js(VISTO, x) for x in ('#btnBackup', '#btnExportCaderno', '#btnRestaurar', '#btnDemo')]; t.ok('com sessões, tudo volta', r == [True] * 4 and 'estatística' in await t.js(TEXTO), r); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        async with Tela(nav, url, 390, 844) as t:   # dados gravados por uma versão mais nova: esta não os lê, e o que ela baixasse como backup sairia vazio
            await t.guarda(json.dumps({'schema': 9, 'sessoes': [{'id': 'x1'}, {'id': 'x2'}]})); await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); tx = await t.js(TEXTO); r = [await t.js(VISTO, x) for x in ('#btnBackup', '#btnExportCaderno', '[data-act="baixar-bruto"]')]
            t.ok('com dados de uma versão mais nova, não oferece um backup vazio nem manda restaurar com o botão desligado: aponta para o aviso que baixa os dados', r == [False, False, True] and 'restaure o arquivo aqui' not in tx and 'Baixar os dados como estão' in tx.split('Backup deste aparelho')[1], [r, tx.split('Backup deste aparelho')[1][:200]]); return saida + t.saida
    return await todos(exemplo(), opcoes(), teclado(), sozinho(), modos(), vazio())

APAGA = "async()=>{ await tap('#btnApagar'); const txt=document.querySelector('.modal').textContent; await tap('#rmConfirm'); return txt; }"
AVISO = "()=>{ const e=document.querySelector('.toast'); return e?e.textContent.replace(/\\xa0/g,' '):''; }"

async def apagar(nav, url, Tela, tres):
    ids = [s['id'] for s in json.loads(tres)['sessoes']]; h1 = "()=>document.querySelector('#app h1').textContent.replace(/\\s+/g,' ').trim()"
    async def aberto(t, i=1):
        await t.guarda(tres); await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); await t.js("i=>tap(document.querySelector('[data-act=\"abrir\"][data-id=\"'+i+'\"]'))", ids[i]); await t.js('w(500)'); return await t.store(), await t.js(h1)
    async def relatorio():
        async with Tela(nav, url, 390, 844) as t:
            antes, tit = await aberto(t); txt = await t.js(APAGA); dep = await t.store()
            t.ok('apagar grava na hora', [s['id'] for s in dep['sessoes']] == [ids[0], ids[2]], [s['id'] for s in dep['sessoes']]); t.ok('a janela diz se a sessão está em backup, e não que não tem volta', 'backup' in txt and 'Não dá para desfazer' not in txt, txt)
            av = await t.js(AVISO); t.ok('no início, o aviso diz qual sessão saiu e oferece desfazer', 'Sessão apagada' in av and 'Desfazer' in av and '×' in av and await t.js("!!document.querySelector('.inicio')"), av)
            if 'Desfazer' not in av: return t.saida
            await t.js("tap('#btnDesfazer')"); volta = await t.store(); t.ok('desfazer devolve a sessão inteira, no mesmo lugar da lista', volta == antes, [s['id'] for s in volta['sessoes']]); t.ok('e volta ao relatório de onde ela saiu', await t.js(h1) == tit and await t.js("!!document.querySelector('.relatorio')"), await t.js(h1))
            t.ok('com a saída para o Histórico, de onde ele foi aberto', await t.js("!!document.querySelector('.relatorio [data-act=\"historico\"]')")); await t.abre(); t.ok('recarregar mostra a mesma coisa', await t.store() == antes and await t.js(h1) == tit, await t.js(h1))
            await t.js(APAGA); await t.pg.keyboard.press('Control+z'); await t.js('w()'); t.ok('Ctrl+Z também devolve', await t.store() == antes and await t.js(h1) == tit); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def prazo():
        async with Tela(nav, url, 390, 844) as t:
            await aberto(t); await t.js(APAGA); await t.js('w(8000)'); a = await t.js(AVISO); await t.js('w(3500)'); b = await t.js(AVISO); t.ok('dá 10 segundos para perceber o engano', 'Desfazer' in a and b == '', [a, b])
            await t.js("i=>{ document.querySelector('[data-act=\"historico\"]').click(); return w().then(()=>tap(document.querySelector('[data-act=\"abrir\"]'))); }"); await t.js(APAGA); await t.js("tap('[data-act=\"historico\"]')"); t.ok('sair do início encerra a oferta, e a sessão fica apagada', await t.js(AVISO) == '' and len((await t.store())['sessoes']) == 1, await t.js(AVISO)); return t.saida
    async def rodada():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ await nova(/^Revezamento/,/^Só triângulo/,['Ana','Bruno']); await tap('#btnTravar'); document.querySelectorAll('#app details').forEach(d=>d.open=true); })()"); antes = await t.store(); tit = await t.js(h1); await t.js(APAGA); a = len((await t.store())['sessoes']); await t.js("document.querySelector('#btnDesfazer')?tap('#btnDesfazer'):0")
            t.ok('no meio da série, volta à mesma rodada', [a, await t.store() == antes, await t.js(h1)] == [0, True, tit], [a, tit, await t.js(h1)]); return t.saida
    async def legado():
        async with Tela(nav, url, 390, 844) as t:
            v1 = json.loads(pathlib.Path(__file__).with_name('legado_v1.json').read_text(encoding='utf-8')); await t.pg.goto(url + '/icon.svg'); await t.js("o=>Object.entries(o).forEach(([k,v])=>localStorage.setItem(k,v))", v1); await t.abre(); st = await t.store(); mig = [s for s in st['sessoes'] if s.get('legadoChave')]
            if not mig: t.ok('sessão migrada da v1', False, [s.get('origem') for s in st['sessoes']]); return t.saida
            await t.js("tap('[data-act=\"historico\"]')"); await t.js("i=>tap(document.querySelector('[data-act=\"abrir\"][data-id=\"'+i+'\"]'))", mig[0]['id']); await t.js("(async()=>{ await tap('[data-act=\"legado-encerrar\"]'); await tap('.modal .btn.danger, .modal .btn.primary'); await w(500); })()"); antes = await t.store(); await t.js(APAGA); dep = await t.store(); await t.js("document.querySelector('#btnDesfazer')?tap('#btnDesfazer'):0")
            t.ok('sessão da v1: apagada, não volta sozinha; desfeita, deixa de ser ignorada', mig[0]['legadoChave'] in dep['legadoIgnorado'] and await t.store() == antes, [dep['legadoIgnorado'], (await t.store())['legadoIgnorado']]); return t.saida
    async def soleitura():
        async with Tela(nav, url, 390, 844) as t:
            _, tit = await aberto(t); await t.js("async()=>{ const k='triangulo_ocr_v3', o=JSON.parse(localStorage.getItem(k)); o.outra=1; localStorage.setItem(k,JSON.stringify(o)); document.querySelector('#pDestoou').closest('details').open=true; await tap('#pDestoou'); await w(700); }"); b = await t.js("!!document.querySelector('#syncBanner')")
            await t.js("async()=>{ await tap('#btnApagar'); const c=document.querySelector('#rmConfirm'); if(c) await tap(c); }"); av = await t.js("()=>(document.querySelector('.toast')||document.querySelector('.modal')||{textContent:''}).textContent"); n = len((await t.store())['sessoes'])
            t.ok('com outra janela gravando, não diz que apagou o que continua guardado', b and n == 3 and 'Sessão apagada' not in av and 'só leitura' in av and await t.js(h1) == tit, [b, n, av, await t.js(h1)]); return t.saida
    async def corrida():
        """a outra janela grava com a pergunta já aberta; e o aparelho que não consegue gravar"""
        async with Tela(nav, url, 390, 844) as t:
            _, tit = await aberto(t); await t.js("async()=>{ await tap('#btnApagar'); const k='triangulo_ocr_v3', o=JSON.parse(localStorage.getItem(k)); o.outra=1; localStorage.setItem(k,JSON.stringify(o)); await tap('#rmConfirm'); }"); av = await t.js(AVISO); n = len((await t.store())['sessoes'])
            t.ok('se ela grava com a pergunta aberta, também', n == 3 and 'só leitura' in av and await t.js(h1) == tit and await t.js("!!document.querySelector('#syncBanner')"), [n, av, await t.js(h1)]); saida = t.saida
        async with Tela(nav, url, 390, 844) as t:
            _, tit = await aberto(t); await t.js("async()=>{ const g=Storage.prototype.setItem; Storage.prototype.setItem=function(k,v){ if(k==='triangulo_ocr_v3') throw new DOMException('cheio','QuotaExceededError'); return g.call(this,k,v); }; await tap('#btnApagar'); await tap('#rmConfirm'); }"); av = await t.js(AVISO); tela = await t.js(h1); await t.js("tap('[data-act=\"historico\"]')")
            t.ok('sem conseguir gravar, a sessão continua na lista e o app diz que não apagou', 'não foi apagada' in av and tela == tit and await t.js("document.querySelectorAll('[data-act=\"abrir\"]').length") == 3, [av, tela]); saida += t.saida
        async with Tela(nav, url, 390, 844) as t:
            _, tit = await aberto(t); await t.js("async()=>{ await tap('#btnApagar'); await tap('#rmConfirm'); const k='triangulo_ocr_v3', o=JSON.parse(localStorage.getItem(k)); o.outra=1; localStorage.setItem(k,JSON.stringify(o)); await tap('#btnDesfazer'); }")
            b = await t.js("()=>{ const b=document.querySelector('#syncBanner'); return b?b.innerText:''; }"); g = await t.store(); tela = await t.js(h1)
            t.ok('se ela grava antes do desfazer, a sessão volta à tela, e o app diz que falta gravar e oferece baixar', tela == tit and 'Falta gravar' in b and 'Baixar' in b and g.get('outra') == 1 and len(g['sessoes']) == 2, [tela, b, len(g['sessoes'])]); return saida + t.saida
    return await todos(relatorio(), prazo(), rodada(), legado(), soleitura(), corrida())

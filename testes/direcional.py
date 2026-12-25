"""A prova em pares (desde a v2.32), do objetivo ao relatório, e o que fica dela no aparelho.

pares: sozinho, com duas pessoas e com preparador dedicado. O atributo é lido do objetivo e nenhum plano vem marcado; o mapa é o que foi sorteado; nenhuma tela de quem prova traz código, objetivo nem direção esperada; recarregar
em qualquer passo não perde nem repete resposta; o placar não aparece antes de revelar; a segunda mesa do dia pede outro dia; mesa invalidada é reposta para a mesma pessoa; e a resposta gravada é a da xícara escolhida.
paresdados: em séries geradas (testes/app.js), o que está gravado é contado de novo aqui e comparado com o relatório, o resumo, o CSV, a nota .md, o JSON e o Histórico; backup e restauração, arquivo estragado, a data da nota
tarde da noite, o que leva de uma sessão à outra e a série aberta numa versão antiga e trazida de volta.
"""
import asyncio, collections, csv, datetime, io, json, math, re
from toques import PREPARA

# o relógio do aparelho adiantado (em ms): chega-se aos 9 min da água, ou ao dia seguinte, sem esperar
RELOGIO = "(()=>{ const D=Date, s=()=>{ try{ return Number(localStorage.getItem('teste_salto')||0); }catch(e){ return 0; } }; window.Date=class extends D{ constructor(...a){ if(a.length) super(...a); else super(D.now()+s()); } static now(){ return D.now()+s(); } }; })()"
MIN = 60000; DIA = 1440 * MIN
JEITO = r"""()=>{ window.monta=async(modo,nomes,n,objetivo)=>{ const h=document.querySelector('.cab [data-act="home"],[data-act="home"]'); if(!document.querySelector('[data-act="nova"]')&&h) await tap(h); await tap('[data-act="nova"]'); setv('#fA','ZQA1'); setv('#fB','ZQB2'); setv('#fObjetivo',objetivo); await dobras(); setv('#fMudancas','carga mais quente');
    for(const x of nomes){ setv('#fAval',x); await tap('#btnAddAval'); } await tap(btn(modo)); await tap('[data-mod="dir"]'); if(n) await tap('[data-parset="'+n+'"]'); confere(); await w(); };
  window.escolhe=async i=>{ await tap(document.querySelectorAll('.cup')[i]); await tap('#btnConfirmar'); };
  window.titulo=()=>document.querySelector('#app h1').textContent.replace(/\s+/g,' ').trim();
  window.motivo=async m=>{ await tap('[data-invm="'+m+'"]'); await tap('#invOk'); };
  window.tudoAberto=()=>document.querySelectorAll('#app details').forEach(d=>d.open=true);
  window.config=()=>({ a:document.querySelector('#fA').value, b:document.querySelector('#fB').value, mud:document.querySelector('#fMudancas').value, alvo:[...document.querySelectorAll('[data-atributo][aria-pressed=true],[data-alvodir][aria-pressed=true]')].map(b=>b.textContent.trim()), termo:(document.querySelector('#fAlvoTermo')||{}).value||'', mod:document.querySelector('[data-mod][aria-pressed=true]').dataset.mod, plano:document.querySelectorAll('[data-parset][aria-pressed=true]').length }); }"""
MAPA = "()=>[...document.querySelectorAll('.par-m')].map(p=>[...p.querySelectorAll('.lugar')].map(l=>[l.classList.contains('A')?'A':'B', l.querySelector('.disc').textContent.replace(/\\D+/g,''), l.querySelector('.quebra').textContent.trim()]))"
# o que a pessoa que prova pode ver ou ouvir: tudo o que está na página, sem os scripts, e o nome da aba
PAGINA = "()=>{ const d=document.documentElement.cloneNode(true); d.querySelectorAll('script,style').forEach(e=>e.remove()); return document.title+' '+d.outerHTML; }"
PISTA = re.compile(r'ZQA1|ZQB2|controle|variante|esperad|Mais doçura|mais doçura|menos doçura|Menos amargor|menos amargo|no coado', re.I)

lado = lambda m, j: 'BA' if m['ordem'][j] else 'AB'
def conta(s):
    """a série contada de novo, só a partir do que está gravado"""
    quer = 'B' if s['par']['alvo']['dir'] == 'mais' else 'A'; boas = [m for m in s['dir']['mesas'] if not m.get('inval')]; r = [(m, x) for m in boas for x in m['resp'] if x.get('letra')]
    n, h, plano = len(r), sum(x['letra'] == quer for _, x in r), s['dir']['nPares']; cauda = lambda n, k: sum(math.comb(n, j) for j in range(k, n + 1)); crit = next(k for k in range(plano + 2) if cauda(plano, k) * 20 <= 2 ** plano)
    dias = {}
    for m, x in r: d = dias.setdefault(datetime.datetime.fromtimestamp((m['aguaEm'] or m['ini'] or m['fim']) / 1000).strftime('%Y-%m-%d'), [0, 0]); d[0] += x['letra'] == quer; d[1] += 1
    fim = not s['dir'].get('interrompida') and n >= plano
    return {'n': n, 'h': h, 'plano': plano, 'crit': crit, 'p': cauda(n, h) / 2 ** n if fim else None, 'fim': fim, 'sig': fim and h >= crit, 'contra': fim and n - h >= crit, 'dias': dias, 'fora': sum(bool(x.get('fora')) for _, x in r), 'pessoas': collections.Counter(m['quem'] for m, _ in r), 'inval': len(s['dir']['mesas']) - len(boas)}
NOMES = {'docura': 'doçura', 'finalizacao': 'finalização'}
def nome(al, oposto=False): return ('mais ' if (al['dir'] == 'mais') != oposto else 'menos ') + (al['termo'] if al['eixo'] == 'outro' else NOMES.get(al['eixo'], al['eixo']))
def frase(s, c): return '%s em %d de %d pares' % (nome(s['par']['alvo'], c['contra']), c['n'] - c['h'] if c['contra'] else c['h'], c['n'])
porDia = lambda c: ' · '.join('%d de %d' % (n - h if c['contra'] else h, n) for h, n in c['dias'].values())
limpo = lambda x: re.sub(r'\s+', ' ', x.replace('\xa0', ' ').replace('\u200b', '').replace('\u2060', '').replace('“', '"').replace('”', '"')).strip()


async def junta(*partes):
    """as partes ao mesmo tempo; a que quebra diz o que já tinha passado e não esconde as outras"""
    saida = []
    for x in await asyncio.gather(*partes, return_exceptions=True): saida += x if isinstance(x, list) else getattr(x, 'saida', []) + ['FALHA  %s: %s' % (type(x).__name__, str(x)[:700])]
    return saida

async def pares(nav, url, Tela):
    async def prepara(t):
        await t.ctx.add_init_script(RELOGIO); await t.abre(); await t.js(PREPARA); await t.js(JEITO); await t.js("()=>{ const d=new Date(); d.setHours(10,0,0,0); localStorage.setItem('teste_salto', d-Date.now()); }")   # às dez da manhã: a prova não pode atravessar a meia-noite do computador
        t.viu = []
        async def sessao(): return (await t.store())['sessoes'][-1]
        async def anda(ms): await t.js("ms=>localStorage.setItem('teste_salto',Number(localStorage.getItem('teste_salto')||0)+ms)", ms)
        async def ve(onde):
            x = PISTA.search(await t.js(PAGINA)); t.viu.append(onde + (': ' + x[0] if x else ''))
        async def volta(quer, h1=None):
            """recarrega: a sessão gravada é a mesma e a tela é a que se espera"""
            antes = await sessao(); await t.abre(); await t.js(PREPARA); await t.js(JEITO); depois = await sessao(); tira = lambda s: {k: ({q: w for q, w in v.items() if q != 'etapa'} if k == 'dir' else v) for k, v in s.items()}; h = await t.js('()=>titulo()')
            t.ok('recarregar em "%s" não muda nada e volta %s' % (quer, 'à mesma tela' if h1 is None else 'a "%s"' % h1), tira(antes) == tira(depois) and h == (h1 or quer), [h, [k for k in antes if tira(antes)[k] != tira(depois).get(k)]])
        return sessao, anda, ve, volta

    async def sozinho():
        """uma pessoa, seis pares em dois dias, no celular"""
        async with Tela(nav, url, 390, 844) as t:
            sessao, anda, ve, volta = await prepara(t); await t.js("()=>monta(/^Embaralhar/,[],0,'Café mais doce no coado')")
            r = await t.js("""async()=>{ const m=q=>[...document.querySelectorAll(q+'[aria-pressed=true]')].map(b=>b.textContent.trim()), o={ alvo:m('[data-atributo]'), dir:m('[data-alvodir]'), lido:/Lido do objetivo/.test(document.querySelector('#alvoBox').textContent), planos:[...document.querySelectorAll('[data-parset]')].map(b=>b.textContent.replace(/\\s+/g,' ')), marcados:m('[data-parset]').length };
              await tap('#btnTravar'); o.erro=document.querySelector('#setupErr').textContent; o.gravou=/ZQA1/.test(localStorage.getItem('triangulo_ocr_v3')||''); o.avisa=!!document.activeElement.closest('#setupErr'); await tap([...document.querySelectorAll('#setupErr button')].pop()); o.foco=document.activeElement.matches('[data-parset]'); return o; }""")
            t.ok('o atributo e a direção vêm do objetivo, e a tela diz que leu', r['alvo'] == ['doçura'] and r['dir'] == ['mais doçura'] and r['lido'], r); t.ok('nenhum plano vem marcado, e travar sem escolher é recusado, com o caminho até ele', not r['marcados'] and 'Escolha quantos pares' in r['erro'] and not r['gravou'] and r['avisa'] and r['foco'], [r['marcados'], r['erro'], r['gravou'], r['avisa'], r['foco']])
            t.ok('cada plano diz xícaras, café, dias, chance e regra', len(r['planos']) == 4 and all(re.search(p, x) for x in r['planos'] for p in (r'\d+ xícaras', r'\d+ g', r'\d+ dias?', r'\d+ %', r'\d+')), r['planos'])
            await t.js("async()=>{ await tap('[data-parset=\"6\"]'); await tap('#btnTravar'); }"); s = await sessao(); t.ok('o plano fica travado: 6 pares, 2 mesas, uma moeda por par', s['dir']['nPares'] == 6 and len(s['dir']['mesas']) == 2 and s['par']['alvo'] == {'eixo': 'docura', 'dir': 'mais'} and s['modulos'] == {'tri': False, 'desc': False, 'dir': True} and s['status'] == 'pares', s['dir'])
            for k, quer in enumerate((['B', 'A', 'B'], ['B', 'B', 'B'])):
                await volta('Monte a mesa'); await t.js("()=>tap('#btnPreparar')"); m = (await sessao())['dir']['mesas'][k]; mapa = await t.js(MAPA)
                t.ok('mesa %d: o mapa mostra o que foi sorteado, com os fundos de 1 a 6' % (k + 1), [''.join(x[0] for x in p) for p in mapa] == [lado(m, j) for j in range(3)] and [x[1] for p in mapa for x in p] == list('123456') and all(x[2] == ('ZQA1' if x[0] == 'A' else 'ZQB2') for p in mapa for x in p), [mapa, m['ordem']])
                await volta('Marque e sirva as seis'); await t.js("()=>tap('#btnAgua')"); await anda((9 if not k else 16) * MIN); await t.js("()=>tap('#btnMontado')")
                for j in range(3):
                    await ve('par %d' % (j + 1))
                    if j == 1: await volta('Par 2 de 3: qual é a mais doce?')
                    await t.js('i=>escolhe(i)', [1, 0, 0][j] if not k else j % 2)
                s = await sessao(); r = s['dir']['mesas'][k]['resp']; await ve('fundos'); t.ok('mesa %d: três respostas, sem letra até virar as xícaras' % (k + 1), len(r) == 3 and all(x['letra'] is None for x in r) and [x['pos'] for x in r] == ([1, 0, 0] if not k else [0, 1, 0]), r)
                # quem vira a xícara lê o número que marcou: o da torra que está ali
                fundo = [next(i for i, x in enumerate(mapa[j]) if x[0] == quer[j]) for j in range(3)]
                await volta('Vire as três escolhidas'); t.ok('não confirma com um fundo faltando', await t.js("async v=>{ for(const j of [0,1]) await tap('[data-fundo=\"'+j+':'+v[j]+'\"]'); return document.querySelector('#btnFundosOk').disabled; }", fundo)); await t.js("async v=>{ await tap('[data-fundo=\"2:'+v[2]+'\"]'); await tap('#btnFundosOk'); }", fundo)
                s = await sessao(); r = s['dir']['mesas'][k]['resp']; t.ok('mesa %d: o fundo diz a torra que se escolheu' % (k + 1), [x['letra'] for x in r] == quer, [r, quer, mapa]); t.ok('e o tempo desde a água', all((9 if not k else 16) <= x['min'] < (10 if not k else 17) and x['fora'] == bool(k) for x in r), r)
                if k: break
                await ve('guardadas'); r = await t.js("async()=>({ tx:document.querySelector('#app').innerText, principal:[...document.querySelectorAll('#app .btn.primary')].map(b=>b.textContent.trim()) })"); t.ok('acabada a mesa do dia, o caminho principal é parar', r['principal'] == ['Parar por hoje'] and 'outro dia' in r['tx'], r); await t.js("()=>tap('#btnParar')")
                r = await t.js("""async()=>{ const v=()=>document.querySelector('#app').innerText.replace(/\\s+/g,' '), o={ inicio:v() }; await tap('[data-act="historico"]'); o.historico=v(); let b=null; const oc=URL.createObjectURL, ac=HTMLAnchorElement.prototype.click; URL.createObjectURL=x=>{ b=x; return oc.call(URL,x); }; HTMLAnchorElement.prototype.click=function(){}; await tap('[data-act="exp-caderno"]'); URL.createObjectURL=oc; HTMLAnchorElement.prototype.click=ac; o.csv=await b.text(); await tap('[data-act="home"]'); return o; }""")
                linha = next(csv.DictReader(io.StringIO(r['csv'].lstrip('\ufeff')))); placar = re.compile(r'\b[0-6] (?:de|em) 3\b|\b[0-6]/[36]\b|doçura em|direção'); t.ok('nem o início, nem o Histórico, nem o CSV dele dizem como vai a série', not placar.search(r['inicio']) and not placar.search(r['historico']) and 'oculto' in str(linha) and not placar.search(str(list(linha.values()))), [r['inicio'][:300], r['historico'][:300], linha])
                await t.js("()=>tap('[data-act=\"retomar\"]')"); r = await t.js("()=>document.querySelector('#app').innerText"); t.ok('voltar no mesmo dia: avisa que a mesa de hoje já foi', 'já provou uma mesa hoje' in r, r[:300]); await anda(DIA); await t.abre(); await t.js(PREPARA); await t.js(JEITO); r = await t.js("()=>document.querySelector('#app').innerText"); t.ok('no dia seguinte, não', 'já provou uma mesa hoje' not in r and 'Monte a mesa' in r, r[:300])
            t.ok('nenhuma tela da prova traz código, objetivo nem direção esperada (%d vistas)' % len(t.viu), len(t.viu) == 9 and not [v for v in t.viu if ': ' in v], t.viu)
            await volta('Mesas concluídas'); t.ok('antes de revelar não há conclusão gravada', not (await sessao()).get('conclusao')); await t.js("async()=>{ await tap('#btnRevelar'); await tap(btn(/^Revelar$/)); tudoAberto(); }"); s = await sessao(); c = conta(s); x = limpo(await t.js("()=>document.querySelector('#app').innerText"))
            t.ok('5 de 6 não chega ao limiar, que é 6: a direção não se confirmou', (c['h'], c['n'], c['crit'], c['sig']) == (5, 6, 6, False) and s['conclusao']['chave'].startswith('dir-nula') and 'com mais doçura em 5 de 6 pares' in x and 'Isso não mostra que são iguais' in x, [c, s.get('conclusao', {}).get('chave')])
            t.ok('dia a dia, e os três pares fora da janela', porDia(c) == '2 de 3 · 3 de 3' and porDia(c) in x and '3 fora da janela' in x and s['conclusao']['confianca']['nivel'] != 'sustentada', [porDia(c), s['conclusao'].get('confianca')])
            r = await t.js("async()=>{ await tap('#btnRepetirAB'); await dobras(); return config(); }"); t.ok('direção não confirmada: a próxima é a A/B, mas "Repetir pares" repete os pares', 'próxima A/B' in s['conclusao']['chave'] and (r['a'], r['b'], r['mod'], r['alvo'], r['plano']) == ('ZQA1', 'ZQB2', 'dir', ['doçura', 'mais doçura'], 0), [s['conclusao']['chave'], r]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def dupla():
        """duas pessoas em revezamento: quem monta não prova; mesa invalidada volta para a mesma pessoa; 6 de 6 confirma"""
        async with Tela(nav, url, 768, 1024) as t:
            sessao, anda, ve, volta = await prepara(t); await t.js("()=>monta(/^Embaralhar/,['Ana','Bruno'],6,'Menos amargor no coado')"); r = await t.js("async()=>{ await tap('#btnTravar'); return document.querySelector('#setupErr').textContent; }")
            t.ok('sozinho e em pares é para uma pessoa: com duas, recusa', 'uma pessoa só' in r and not await t.js("()=>/ZQA1/.test(localStorage.getItem('triangulo_ocr_v3')||'')"), r); await t.js("async()=>{ await tap(btn(/^Revezamento/)); if(!document.querySelector('[data-parset][aria-pressed=true]')) await tap('[data-parset=\"6\"]'); confere(); await tap('#btnTravar'); }")
            s = await sessao(); M = s['dir']['mesas']; t.ok('uma mesa para cada, e quem monta não prova', [(m['quem'], m['prepara']) for m in M] == [('Ana', 'Bruno'), ('Bruno', 'Ana')] and s['par']['alvo'] == {'eixo': 'amargor', 'dir': 'menos'}, M)
            k = 0; feitas = 0
            while True:
                s = await sessao(); m = s['dir']['mesas'][s['dir']['etapa']['mesa']]; k += 1; quem = await t.js("()=>[...document.querySelectorAll('.quem dd')].map(e=>e.textContent.trim())"); t.ok('mesa %d: a tela diz quem prepara e quem prova' % k, quem == [m['prepara'], m['quem']] and m['prepara'] != m['quem'], quem); await t.js("()=>tap('#btnPreparar')"); mapa = await t.js(MAPA)
                t.ok('mesa %d: esquerda e direita são as que foram sorteadas, sem número' % k, [''.join(x[0] for x in p) for p in mapa] == [lado(m, j) for j in range(3)] and not any(x[1] for p in mapa for x in p), [mapa, m['ordem']]); await volta('Monte a mesa assim', 'Quem faz o quê'); await t.js("async()=>{ await tap('#btnPreparar'); await tap('#btnAgua'); }"); await anda(9 * MIN); await t.js("()=>tap('#btnMontado')"); await ve('entrega')
                await t.js("()=>tap('#btnProntoProvar')")
                for j in range(3):
                    await ve('par %d' % (j + 1))
                    if j == 1: await volta('Par 2 de 3: qual é a mais amarga?', 'Entregue o aparelho para ' + m['quem']); await ve('entrega no meio'); await t.js("()=>tap('#btnProntoProvar')")
                    # quem prova acha A a mais amarga em todos os pares, que é o que se espera de B com menos amargor. Na primeira mesa, que vai ser invalidada, o contrário
                    await t.js('i=>escolhe(i)', lado(m, j).index('B' if k == 1 else 'A'))
                await ve('guardadas'); s = await sessao(); r = next(x for x in s['dir']['mesas'] if x['fim'] and x['ini'] == s['dir']['mesas'][s['dir']['etapa']['mesa']]['ini'])['resp'] if s['dir']['etapa'].get('mesa') is not None else s['dir']['mesas'][-1]['resp']; t.ok('mesa %d: a letra gravada é a da xícara escolhida' % k, ''.join(x['letra'] for x in r) == ('BBB' if k == 1 else 'AAA'), r)
                if await t.js('()=>titulo()') == 'Mesas concluídas': break
                await t.js("()=>tap('#btnProxima')")
                if k == 1:
                    await t.js("async()=>{ document.querySelector('.sess-more').open=true; await tap('#btnInvalidar'); await motivo('posicao'); }"); s = await sessao(); M = s['dir']['mesas']; t.ok('mesa invalidada: sai da conta e volta no fim, para a mesma pessoa, com quem não provou montando', len(M) == 3 and M[0]['inval'] and (M[2]['quem'], M[2]['prepara'], M[2]['repoe']) == ('Ana', 'Bruno', 0) and not M[2]['resp'], M)
                    r = await t.js("()=>document.querySelector('.sess-more').innerText+[...document.querySelectorAll('#btnInvalidar')].length"); t.ok('a mesma mesa não se invalida duas vezes', r.endswith('0'), r); await t.js("async()=>{ document.querySelector('.sess-more').open=true; await tap('#btnDesvio'); setv('#desvioTxt','porta aberta'); await tap('#desvioOk'); }")
            t.ok('três mesas montadas, seis pares que valem', k == 3 and conta(s)['n'] == 6 and conta(s)['inval'] == 1, [k, conta(s)]); t.ok('nenhuma tela da prova nem da entrega traz código, objetivo nem direção esperada (%d vistas)' % len(t.viu), len(t.viu) == 18 and not [v for v in t.viu if ': ' in v], t.viu)
            await t.js("async()=>{ await tap('#btnRevelar'); await tap(btn(/^Revelar$/)); tudoAberto(); }"); s = await sessao(); c = conta(s); x = limpo(await t.js("()=>document.querySelector('#app').innerText"))
            t.ok('6 de 6 confirma a direção: B com menos amargor', c['sig'] and s['conclusao']['chave'].startswith('dir-B') and 'com menos amargor em 6 de 6 pares' in x and 'Torrar ZQB2 de novo, na mesma posição do dia' in x, [c, s['conclusao']['chave']]); t.ok('com mesa invalidada e desvio, a confiança é indicativa, e o relatório diz por quê', s['conclusao']['confianca']['nivel'] == 'indicativa' and all(q in s['conclusao']['confianca']['porque'] and q in x for q in ('desvio registrado', 'mesas invalidadas')), s['conclusao']['confianca'])
            # a próxima parte do que esta deixou: o mesmo par e o mesmo atributo, sem a idade pós-torra nem o plano
            r = await t.js("""async()=>{ await tap('#btnRepetirAB'); await dobras(); const o={ repetir:config() }; await tap('.cab [data-act="home"]'); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); await tap('#btnProximoAB'); await dobras(); o.proxima=config(); return o; }""")
            t.ok('repetir os pares: o mesmo par, o mesmo atributo e o plano por escolher', (r['repetir']['a'], r['repetir']['b'], r['repetir']['mod'], r['repetir']['plano']) == ('ZQA1', 'ZQB2', 'dir', 0) and r['repetir']['alvo'] == ['amargor', 'menos amargor'], r['repetir']); t.ok('a próxima confirma B numa batelada nova, em pares, com a mesma mudança', r['proxima']['a'] == 'ZQA1' and r['proxima']['mod'] == 'dir' and r['proxima']['b'] == 'ZQB2' and r['proxima']['mud'] == 'carga mais quente' and r['proxima']['alvo'] == ['amargor', 'menos amargor'], r['proxima']); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def dedicado():
        """quem prepara é sempre o mesmo e não prova; parar no meio deixa a série sem conclusão; a mesa das xícaras trocadas, sozinho, se refaz"""
        async with Tela(nav, url, 390, 844) as t:
            sessao, anda, ve, volta = await prepara(t); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); setv('#fA','ZQA1'); setv('#fB','ZQB2'); setv('#fObjetivo','Comparação prévia'); for(const x of ['Ana','Bruno']){ setv('#fAval',x); await tap('#btnAddAval'); } await tap(btn(/^Preparador dedicado/)); setv('#fPreparador','Davi'); await tap('[data-mod=\"dir\"]'); await tap('[data-parset=\"6\"]'); confere(); await tap('#btnTravar'); }")
            r = await t.js("()=>document.querySelector('#setupErr').textContent"); t.ok('objetivo sem atributo: pede qual importa antes de travar', 'atributo' in r.lower(), r); await t.js("async()=>{ await tap('[data-atributo=\"outro\"]'); setv('#fAlvoTermo','sabor de cacau'); document.querySelector('#fAlvoTermo').dispatchEvent(new Event('change',{bubbles:true})); await tap('[data-alvodir=\"mais\"]'); await tap('#btnTravar'); }")
            s = await sessao(); t.ok('Davi monta as duas mesas, e o atributo escrito entra na pergunta', [(m['quem'], m['prepara']) for m in s['dir']['mesas']] == [('Ana', 'Davi'), ('Bruno', 'Davi')] and s['par']['alvo'] == {'eixo': 'outro', 'dir': 'mais', 'termo': 'sabor de cacau'}, s['dir']['mesas'])
            await t.js("async()=>{ await tap('#btnPreparar'); await tap('#btnMontado'); await tap('#btnProntoProvar'); }"); t.ok('a pergunta usa as palavras de quem escreveu', await t.js('()=>titulo()') == 'Par 1 de 3: qual tem mais sabor de cacau?', await t.js('()=>titulo()')); await t.js("async()=>{ for(const i of [0,1,0]) await escolhe(i); }"); r = await t.js("()=>[...document.querySelectorAll('#app .btn.primary')].map(b=>b.textContent.trim())"); t.ok('a próxima mesa é de outra pessoa: seguir é o caminho principal', r == ['Próxima mesa'], r)
            s = await sessao(); t.ok('sem o relógio, a resposta fica sem tempo, e não fora da janela', all(x['min'] is None and not x['fora'] for x in s['dir']['mesas'][0]['resp']), s['dir']['mesas'][0]['resp']); await t.js("async()=>{ await tap('#btnProxima'); document.querySelector('.sess-more').open=true; await tap('#btnInterromper'); await tap('#intOk'); tudoAberto(); }"); s = await sessao(); x = limpo(await t.js("()=>document.querySelector('#app').innerText"))
            t.ok('série interrompida: sem conclusão e sem p', s['status'] == 'interrompida' and s['conclusao']['chave'].startswith('incompleta') and 'a série parou em 3 de 6 pares' in x and 'não aplicável — série incompleta' in x and not re.search(r'p = 0', x), s['conclusao']['chave'])
            r = await t.js("async()=>{ await tap('#btnProximoAB'); await dobras(); return config(); }"); t.ok('a próxima leva o atributo escrito à mão, que o objetivo não diz', (r['mod'], r['termo'], r['plano']) == ('dir', 'sabor de cacau', 0) and len(r['alvo']) == 2 and r['alvo'][1].startswith('mais'), r); await t.js("async()=>{ await tap('.cab [data-act=\"home\"]'); const d=btn(/^Descartar/); if(d) await tap(d); }")
            # sozinho, as xícaras saíram do lugar antes de virar: a mesa se refaz, com nova ordem, e as três respostas ficam fora da conta
            await t.js("()=>monta(/^Embaralhar/,[],0,'Mais corpo')"); await t.js("async()=>{ const r=document.querySelector('[data-act=\"rm-aval\"][data-i=\"1\"]'); if(r) await tap(r); await tap('[data-parset=\"6\"]'); confere(); await tap('#btnTravar'); await tap('#btnPreparar'); await tap('#btnMontado'); await escolhe(1); }")
            await t.js("async()=>{ await escolhe(1); await escolhe(0); await tap('#btnRefazer'); await motivo('posicao'); }"); s = await sessao(); M = s['dir']['mesas']; t.ok('refazer a mesa: as três respostas saem, e outra mesa entra', len(M) == 3 and M[0]['inval'] and len(M[0]['resp']) == 3 and M[2]['repoe'] == 0 and s['dir']['etapa'] == {'mesa': 1, 'fase': 'mesa'} and conta(s)['n'] == 0, [M, s['dir']['etapa']]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return await junta(sozinho(), dupla(), dedicado())


ABRE = """async id=>{ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const m=[...document.querySelectorAll('details[data-mes]')]; m.forEach(d=>d.open=true); if(m.length) await w(60); await tap('[data-act="abrir"][data-id="'+id+'"]'); }"""
def confere(s, x):
    """o que o relatório x e as exportações dizem da série s, contra a conta refeita"""
    c, f = conta(s), []; B, al = s['par']['B']['ocr'], s['par']['alvo']; tela = limpo(x['tela']); com = '%s com %s' % (B, frase(s, c)); quer = lambda nome, cond, extra='': None if cond else f.append(nome + ' ' + str(extra)[:260])
    quer('primeira tela', (com if c['fim'] else 'Série incompleta: %d de %d pares' % (c['n'], c['plano'])) in tela, com)
    limpa = not s['preparo'].get('destoou') and len([m for m in s['par']['mudancas'] if m]) < 2; ch = s['conclusao']['chave'] if s.get('conclusao') else json.loads(x['json'])['sessao']['conclusao']['chave']
    ramo = 'incompleta' if not c['fim'] else 'preparo' if s['preparo'].get('destoou') else 'isolar' if not limpa else 'dir-B' if c['sig'] else 'dir-contraria' if c['contra'] else 'dir-nula'; quer('ramo', ch.startswith(ramo), [ch, ramo]); quer('torrar B de novo só com a direção confirmada', ('torrar %s de novo' % B in x['decisao']) == (ramo == 'dir-B'), ramo)
    j = json.loads(x['json'])['analise']; d = j['pares']; quer('JSON', (d['n'], d['hits'], d['crit'], d['complete'], d['nPlanejado']) == (c['n'], c['h'], c['crit'], c['fim'], c['plano']) and (d['p'] is None) == (c['p'] is None) and (c['p'] is None or abs(d['p'] - c['p']) < 1e-9), d); niv = j['confianca']['nivel']
    quer('sozinho, no máximo indicativa', niv != 'sustentada' or s['modo'] != 'solo' and len(c['pessoas']) > 1 and not c['inval'] and not s['dir']['desvios'], niv); quer('incompleta não conclui', c['fim'] or niv == 'sem-conclusao', niv)
    r = limpo(x['resumo']); quer('resumo', 'Prova em pares (cega, direcional, 2-AFC)' in r and com in r and 'limiar %d' % c['crit'] in r and ('· por dia: ' + porDia(c) in r) == (len(c['dias']) > 1), re.search(r'Prova em pares.{0,260}', r))
    m = {k: v.strip('"') for k, v in re.findall(r'^(\w+): (.*)$', x['md'].split('\n---')[0], re.M)}; quer('nota .md', m.get('desenho') == 'pares' and (m['acertos'], m['validas'], m['limiar']) == (str(c['h']), str(c['n']), str(c['crit'])) and m['p'] == ('null' if c['p'] is None else '%.4f' % c['p']) and m['atributo'] == nome(al).replace('"', "'"), m)
    quer('data da nota', m.get('data') == datetime.datetime.fromtimestamp(s['criadaEm'] / 1000).strftime('%Y-%m-%d'), m.get('data')); L = list(csv.reader(io.StringIO(x['csv'].lstrip('\ufeff')))); p = [tuple(l[1:9]) + (l[9], l[10], l[12]) for l in L if l and l[0] == 'pares']
    e = next(l for l in L if l and l[0] == 'estatistica_pares'); e = dict(zip(e[1::2], e[2::2])); alvo = 'B' if al['dir'] == 'mais' else 'A'
    gravadas = [(str(i + 1), str(k + 1), mm['quem'], mm.get('prepara') or '', lado(mm, k), ('esquerda', 'direita')[y['pos']], y['letra'] or '', str(int(y['letra'] == alvo)) if y['letra'] else '', 'invalidada' if mm.get('inval') else 'valida', mm['inval']['motivo'] if mm.get('inval') else '', '' if y['min'] is None else '%g' % y['min']) for i, mm in enumerate(s['dir']['mesas']) for k, y in enumerate(mm['resp'])]
    quer('CSV, uma linha por resposta', p == gravadas, [y for y in zip(p, gravadas) if y[0] != y[1]][:1] or [len(p), len(gravadas)]); quer('CSV, estatística', (e['validos'], e['como_esperado'], e['ao_contrario'], e['limiar'], e['planejados'], e['completa']) == (str(c['n']), str(c['h']), str(c['n'] - c['h']), str(c['crit']), str(c['plano']), 'sim' if c['fim'] else 'nao') and e['p'] == ('' if c['p'] is None else '%.4f' % c['p']), e)
    dia = [tuple(l[1:4]) for l in L if l and l[0] == 'pares_por_dia'][1:]; quer('CSV, por dia', dia == [(k, str(v[1]), str(v[0])) for k, v in c['dias'].items()], [dia, c['dias']])
    quer('mesa a mesa', all(pessoa in tela for pessoa in c['pessoas']) and ('Mesas invalidadas %d' % c['inval'] in tela), c['inval']); return f, ramo

async def paresdados(nav, url, Tela, gerado, captura, base=None):
    o = json.loads(gerado)
    async def recontadas():
        """cada série gerada: o relatório e todas as exportações dizem o que está gravado"""
        ss = {s['id']: s for s in o['sessoes']}; x = await captura(nav, url, '/index.html', gerado); saida = []; ok = lambda n, c, e='': saida.append(('ok     ' if c else 'FALHA  ') + n + ('' if c else ' · ' + str(e)[:700]))
        ruins, ramos = [], collections.Counter()
        for i, s in ss.items():
            f, r = confere(s, x['sess'][i]); ruins += [i + ': ' + y for y in f]; ramos[r] += 1
        ok('%d séries, contadas de novo: tela, resumo, CSV, nota, JSON e Histórico iguais ao que está gravado (%s)' % (len(ss), dict(ramos)), not ruins and len(x['sess']) == len(ss) and len(ramos) == 6, ruins[:5] or ramos)
        tem = sorted((l['validas'], l['acertos'], l['limiar'], l['p'], l['prova'], l['atributo']) for l in csv.DictReader(io.StringIO(x['csvHistorico'].lstrip('\ufeff')))); quer = sorted((str(c['n']), str(c['h']), str(c['crit']), '' if c['p'] is None else '%.4f' % c['p'], 'pares', nome(s['par']['alvo'])) for s in ss.values() for c in [conta(s)])
        ok('o CSV do Histórico leva a conta, o tipo de prova e o atributo de cada uma', tem == quer, [y for y in tem if y not in quer][:3] + [y for y in quer if y not in tem][:3])
        hist = {l.split(' ', 1)[0]: limpo(l.split(' ', 1)[1]) for l in x['linhasHist']}; f = [i for i, s in ss.items() if hist[i].count(frase(s, conta(s))) != 1]; ok('a linha do Histórico diz o resultado, uma vez só', not f, [f[:3], hist[f[0]] if f else '']); return saida

    async def guardar():
        """backup e restauração, arquivo estragado e a nota escrita tarde da noite"""
        async with Tela(nav, url, 390, 844) as t:
            traz = lambda ss: [{'name': 'b.json', 'mimeType': 'application/json', 'buffer': json.dumps({'schema': 3, 'sessoes': ss}).encode('utf-8')}]
            async def restaura(ss):
                """um aparelho limpo, o arquivo restaurado e o que entrou"""
                await t.guarda('{"schema":3,"sessoes":[]}'); await t.js("()=>localStorage.removeItem('triangulo_ocr_v3_ui')"); await t.abre(); await t.js("tap('[data-act=\"historico\"]')"); await t.pg.set_input_files('#fileRestaurar', files=traz(ss)); await t.pg.wait_for_selector('.modal'); aviso = await t.js("()=>document.querySelector('.modal').innerText")
                if await t.js("()=>{ const b=document.querySelector('#restOk'); return !!b&&!b.disabled; }"): await t.js("tap('#restOk')"); await t.js('w(200)')
                return aviso, (await t.store())['sessoes']
            a, ss = await restaura(o['sessoes']); igual = lambda x, y: {k: v for k, v in x.items() if k != 'conclusao'} == {k: v for k, v in y.items() if k != 'conclusao'}; ruins = [s['id'] for s in o['sessoes'] if not any(igual(s, y) for y in ss)]; t.ok('num aparelho limpo, as %d séries voltam inteiras' % len(ss), len(ss) == len(o['sessoes']) and not ruins, [ruins[:4], a[:200]])
            bom = next(s for s in o['sessoes'] if conta(s)['sig']); mau = '<img src=x onerror=window.mal=1>'
            def torta(f): s = json.loads(json.dumps(bom)); s['id'] = 'torta'; f(s); return s
            tortas = {'sem a série': lambda s: s.pop('dir'), 'série que é texto': lambda s: s.update(dir='x'), 'sem atributo': lambda s: s['par'].pop('alvo'), 'direção desconhecida': lambda s: s['par'].update(alvo={'eixo': 'docura', 'dir': 'x'}), 'atributo desconhecido': lambda s: s['par'].update(alvo={'eixo': 'constructor', 'dir': 'mais'}), 'letra C': lambda s: s['dir']['mesas'][0]['resp'][0].update(letra='C'), 'ordem de dois': lambda s: s['dir']['mesas'][0].update(ordem=[0, 1]), 'resposta a mais': lambda s: s['dir']['mesas'][0]['resp'].append(s['dir']['mesas'][0]['resp'][0]), 'menos mesas que o plano': lambda s: s['dir'].update(mesas=s['dir']['mesas'][:1]), 'plano de 7': lambda s: s['dir'].update(nPares=7), 'hora em texto': lambda s: s['dir']['mesas'][0].update(aguaEm='ontem')}
            f = []
            for nome_, m in tortas.items():
                a, ss = await restaura([torta(m), bom])
                if [s['id'] for s in ss] != [bom['id']]: f.append(nome_ + ': ' + str([s['id'] for s in ss]) + ' ' + a[:120])
            t.ok('série ilegível não entra, e a boa ao lado dela entra (%d defeitos)' % len(tortas), not f, f)
            # o texto que vem de um arquivo é só texto, em toda tela: no Histórico, no relatório, na próxima configuração e na prova de quem vai continuar a série
            veneno = lambda s: (s['par'].update(alvo={'eixo': 'outro', 'dir': 'mais', 'termo': mau}, objetivo=mau, mudancas=[mau]), s.update(lote=mau, avaliadores=[mau]), [m.update(quem=mau, prepara=mau) for m in s['dir']['mesas']], s['dir']['desvios'].append({'t': 1, 'texto': mau}), s['dir']['mesas'][0].update(inval={'motivo': mau, 't': 1}), s['dir']['mesas'].append(json.loads(json.dumps(dict(s['dir']['mesas'][0], inval=None)))), s.pop('conclusao', None))
            def em_curso(s): veneno(s); s.update(status='pares'); s['desc']['revelada'] = False; s['dir'].update(interrompida=False, revelado=False, reveladoEm=None, etapa={'mesa': len(s['dir']['mesas']) - 1, 'fase': 'mesa'}); s['dir']['mesas'][-1].update(fim=None, resp=[])
            executou = "()=>[window.mal||0, document.querySelectorAll('#app img,.modal img').length]"; r, visto = {}, []
            await restaura([torta(veneno)]); r['histórico'] = await t.js(executou); await t.js(ABRE, 'torta'); await t.js("()=>document.querySelectorAll('#app details').forEach(d=>d.open=true)"); r['relatório'] = await t.js(executou); visto.append(await t.js("()=>document.querySelector('#app').innerText.includes('onerror')"))
            await t.js("async()=>{ await tap('#btnRepetirAB'); await dobras(); }"); r['configuração'] = await t.js(executou)
            await restaura([torta(em_curso)]); await t.js("tap('[data-act=\"home\"]')"); r['início'] = await t.js(executou)
            for passo in ("tap('[data-act=\"retomar\"]')", "tap('#btnPreparar')", "tap('#btnMontado')", "document.querySelector('#btnProntoProvar')?tap('#btnProntoProvar'):0", "tap('.cup')", "tap('#btnConfirmar')"): await t.js('()=>' + passo); r[await t.js("()=>document.querySelector('#app h1').textContent.slice(0,24)")] = await t.js(executou)
            t.ok('atributo, nomes, objetivo, motivo e desvio com código dentro aparecem como texto em %d telas, e nada é executado' % len(r), all(v == [0, 0] for v in r.values()) and len(r) >= 8 and all(visto), r)
            # 22:30 daqui já é o dia seguinte em Londres: a nota leva o dia de quem provou
            hora = await t.js('()=>new Date(2026,10,5,22,30).getTime()'); y = json.loads(json.dumps(bom)); y.update(id='tarde', criadaEm=hora); await t.guarda(json.dumps({'schema': 3, 'sessoes': [y]})); await t.abre(); await t.js(ABRE, 'tarde')
            md = await t.js("""async()=>{ let b=null; const oc=URL.createObjectURL; URL.createObjectURL=x=>{ b=x; return oc.call(URL,x); }; HTMLAnchorElement.prototype.click=function(){}; await tap('[data-act="exp-md"]'); return await b.text(); }"""); t.ok('a nota escrita às 22:30 leva a data do dia, e não a do dia seguinte', '\ndata: 2026-11-05\n' in md, re.search(r'\ndata: .*', md)); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def confirmar():
        """da comparação A/B à prova em pares: o atributo e a direção vão juntos, sem plano marcado nem resultado de antes"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','ZQA1'); setv('#fB','ZQB2'); setv('#fObjetivo','Mais corpo'); setv('#fMudancas','carga mais quente'); await dobras(); await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega/)); confere(); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); }""")
            s = (await t.store())['sessoes'][-1]; t.ok('na comparação A/B, o atributo lido do objetivo fica guardado', s['par'].get('alvo') == {'eixo': 'corpo', 'dir': 'mais'}, s['par'].get('alvo')); lugar = s['desc']['fichas'][-1]['alocacao']
            # corpo 4 na de A e 7 na de B; a de B é a escolhida. Sozinho, a alocação só vale depois do fundo: 0 é o fundo 1
            await t.js("""async()=>{ const p=(k,i,v)=>{ const e=document.querySelector('input[type=range][data-eixo="'+k+'"][data-pos="'+i+'"]')||[...document.querySelectorAll('#app input[type=range]')].filter(x=>x.checkVisibility())[4+i]; e.value=v; e.dispatchEvent(new Event('input',{bubbles:true})); }; p('corpo',0,4); p('corpo',1,7); await tap(prox()); await tap(prox()); await tap(prox()); await tap('#btnFichaOk'); await tap('[data-pref="1"]'); await tap('#btnTravarFicha'); }""")
            await t.js("async i=>{ await tap('[data-lado=\"'+i+'\"]'); await tap('#btnLadoOk'); await tap('#btnRevelar'); await tap(btn(/^Revelar$/)); }", lugar.index('A')); s = (await t.store())['sessoes'][-1]; x = limpo(await t.js("()=>document.querySelector('#rAlvo')?document.querySelector('#rAlvo').innerText:''")); t.ok('a ficha diz se B foi nessa direção', '+3' in x and 'corpo' in x, [x, s['desc']['fichas'][-1]['eixos']])
            r = await t.js("""async()=>{ const b=document.querySelector('#btnPares').textContent.trim(); await tap('#btnPares'); await dobras(); return { b, a:document.querySelector('#fA').value, v:document.querySelector('#fB').value, mod:document.querySelector('[data-mod][aria-pressed=true]').dataset.mod, alvo:[...document.querySelectorAll('[data-atributo][aria-pressed=true],[data-alvodir][aria-pressed=true]')].map(b=>b.textContent.trim()), plano:document.querySelectorAll('[data-parset][aria-pressed=true]').length, bancada:document.querySelectorAll('[data-bench]:checked').length }; }""")
            t.ok('"Confirmar em pares" leva o par, o atributo e a direção, e nada marcado', 'Qual tem mais corpo?' in r['b'] and (r['a'], r['v'], r['mod'], r['alvo'], r['plano'], r['bancada']) == ('ZQA1', 'ZQB2', 'dir', ['corpo', 'mais corpo'], 0, 0), r); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def ida_e_volta():
        """a série aberta e as fechadas passam por uma versão que não conhece a prova em pares e voltam inteiras"""
        async with Tela(nav, url, 390, 844) as t:
            fechadas = [json.loads(json.dumps(s)) for s in o['sessoes'][:6]]; aberta = json.loads(json.dumps(next(s for s in o['sessoes'] if s['modo'] == 'solo' and conta(s)['fim']))); aberta.update(id='aberta', status='pares'); aberta.pop('conclusao', None); aberta['dir'].update(interrompida=False, revelado=False, reveladoEm=None, etapa={'mesa': 1, 'fase': 'mesa'}, mesas=[dict(m, fim=m['fim'] if not i else None, resp=m['resp'] if not i else [], aguaEm=m['aguaEm'] if not i else None, inval=None) for i, m in enumerate(aberta['dir']['mesas'])]); aberta['desc']['revelada'] = False
            await t.guarda(json.dumps({'schema': 3, 'sessoes': fechadas + [aberta]})); await t.abre(); antes = {s['id']: s for s in (await t.store())['sessoes']}
            passeia = """async()=>{ await tap('[data-act="historico"]'); const ab=()=>document.querySelectorAll('details[data-mes]').forEach(d=>d.open=true); ab(); await w(80); const ids=[...document.querySelectorAll('[data-act="abrir"]')].map(b=>b.dataset.id); for(const id of ids){ await tap('[data-act="abrir"][data-id="'+id+'"]'); await w(60); await tap('[data-act="home"]'); const h=document.querySelector('[data-act="historico"]'); if(h) await tap(h); ab(); await w(60); } window.dispatchEvent(new Event('pagehide')); return ids.length; }"""
            n = await t.js("async()=>{ if(document.querySelector('[data-act=\"home\"]')&&!document.querySelector('[data-act=\"historico\"]')) await tap('[data-act=\"home\"]'); return 1; }"); await t.abre('/' + base); v = await t.js("()=>document.querySelector('meta[name=\"ocr-build\"]').content"); n = await t.js(passeia); t.ok('a %s abre com as séries em pares no aparelho, sem erro' % v, n == 7 and not t.erros, [n, t.erros]); t.erros.clear()
            await t.abre(); depois = {s['id']: s for s in (await t.store())['sessoes']}; ruins = [i for i, s in antes.items() if depois.get(i, {}).get('dir') != s['dir'] or depois[i]['status'] != s['status'] or depois[i]['par'].get('alvo') != s['par']['alvo']]; t.ok('de volta: as respostas, o plano e o atributo de cada série como estavam', len(depois) == 7 and not ruins, ruins)
            t.ok('a série em andamento continua sem conclusão', not depois['aberta'].get('conclusao') and depois['aberta']['status'] == 'pares', depois['aberta'].get('conclusao')); f = []
            for i in antes:
                if i != 'aberta': await t.js(ABRE, i); f += [] if frase(antes[i], conta(antes[i])) in limpo(await t.js("()=>document.querySelector('#rPares').innerText")) or not conta(antes[i])['fim'] else [i]
            depois = {s['id']: s for s in (await t.store())['sessoes']}; f += [i for i in antes if i != 'aberta' and depois[i]['conclusao']['chave'] != antes[i]['conclusao']['chave']]; t.ok('e os relatórios dizem o mesmo que antes', not f, [f, [(depois[i]['conclusao']['chave'], antes[i]['conclusao']['chave']) for i in f[:3]]]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return await junta(recontadas(), guardar(), confirmar(), *([ida_e_volta()] if base else []))

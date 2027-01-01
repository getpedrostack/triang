"""Onde foi o tempo da bancada (desde a v2.38), na tela e nas exportações, com as horas impostas ao relógio do aparelho. A conta, testes/bancada.js confere; aqui, o que se vê e o que se guarda.

bancada: uma prova inteira, sozinho, com cada toque na sua hora (água aos 7 min, primeiro gole aos 15, ficha travada aos 25, revelada aos 26): as etapas no relatório, cada barra no lugar da hora dela e os minutos somando o total; o que se ficou em cada
tela da ficha; resumo, nota .md, CSV, JSON e Histórico contra as mesmas horas. A pausa que se desconta, muda e tira; sessões da v2.37 e de antes, dupla, revezamento, pares e triângulo; o costume no Histórico e na configuração; a montagem, que manda ligar a
chaleira e purgar o moedor, com "Como fazer?", em cada prova; a tela que não apaga enquanto se monta; arquivo restaurado.
BANCADA=mesa,pausa roda só essas partes. PAGINA=versoes/index_vX.html roda contra outra versão. BANCADA_FOTOS=pasta fotografa.
"""
import asyncio, copy, csv, functools, io, json, os, re
from toques import APARELHO, CAPTA, PREPARA
from direcional import RELOGIO
from identidade import MONTA

PAG = '/' + os.environ.get('PAGINA', 'index.html')
JEITO = r"""()=>{ window.lim=t=>String(t||'').replace(/\u00a0/g,' ').replace(/\s+/g,' ').trim(); window.vis=e=>!!e&&e.checkVisibility({visibilityProperty:true});
  window.passa=m=>{ const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], j=Number(localStorage.getItem('teste_salto')||0); localStorage.setItem('teste_salto', String(j+s.criadaEm+m*60000-Date.now())); if(window.tique) window.tique(); };
  /* as etapas de um bloco: nome, minutos escritos, onde cada barra começa e acaba e onde está a marca da meta, em partes da régua */
  window.etapas=q=>[...document.querySelectorAll(q+' .etapas > div')].map(d=>{ const r=d.querySelector('.pc').getBoundingClientRect(), f=x=>Math.round((x-r.left)/r.width*1000)/1000, m=d.querySelector('.pc b').getBoundingClientRect(); return { nome:lim(d.querySelector('dt').textContent), min:lim(d.querySelector('dd').textContent), us:[...d.querySelectorAll('.pc u')].map(u=>{ const g=u.getBoundingClientRect(); return [f(g.left),f(g.right)]; }), meta:f((m.left+m.right)/2) }; });
  /* o número embaixo da marca é um pseudo-elemento: nenhuma auditoria o vê. Tem de caber numa linha */
  window.numeros=()=>[...document.querySelectorAll('.etapas b[data-n]')].map(b=>{ const e=getComputedStyle(b,'::after'); return [b.dataset.n, parseFloat(e.height)<=parseFloat(e.lineHeight)*1.2]; });
  window.tempo=()=>({ txt:lim((document.querySelector('#rTempo')||{innerText:''}).innerText), et:etapas('#rTempo'), pausa:lim((document.querySelector('#btnPausa')||{textContent:''}).textContent) });
  window.modal=()=>lim((document.querySelector('.modal')||{innerText:''}).innerText); }"""
DIA = 864e5
minutos = lambda et: [0 if x['min'].startswith('<') else int(re.search(r'\d+', x['min'])[0]) for x in et]

def com_as_horas(molde, nome, dias, fichas, fim, agua=(7,), **x):
    """a sessão molde['s'] refeita com outras horas, em minutos do plano travado: a água de cada par, (gole, trava) de cada ficha e a revelação"""
    s = copy.deepcopy(molde['s']); ini = s['criadaEm'] - dias * DIA; H = lambda m: ini + m * 6e4; s.update({'id': nome, 'criadaEm': ini, 'atualizadaEm': H(fim)}); f0 = s['desc']['fichas'][0]; s['desc']['fichas'] = []; s['desc']['sorteios'] = []
    for i, g in enumerate(agua): s['desc']['sorteios'].append({'t': H(.1 if not i else fichas[i - 1][1] + .1), 'alocacao': ['A', 'B'], **({'aguaEm': H(g)} if g is not None else {}), 'marcas': {'A': 'OCR 371', 'B': 'OCR 372'}, 'lido': {'esq': 'A', 'em': H(fim), 'como': 'fundo'}})
    s['desc']['aguaEm'] = s['desc']['sorteios'][-1].get('aguaEm')
    for i, (gole, trava) in enumerate(fichas):
        f = copy.deepcopy(f0); f.pop('telas', None); f['criadaEm'] = H(.2 if not i else fichas[i - 1][1] + .2); f['travadaEm'] = H(trava); f['avaliador'] = ['Você', 'Bia'][i]
        if gole is None: f.pop('provaEm', None)
        else: f['provaEm'] = H(gole)
        s['desc']['fichas'].append(f)
    s['desc']['reveladaEm'] = H(fim); s.pop('conclusao', None); s.pop('proximo', None); s.update(x); return s
historico = lambda *l: {'schema': 3, 'sessoes': list(l), 'legadoIgnorado': []}


async def bancada(nav, url, Tela, captura):
    fotos = os.environ.get('BANCADA_FOTOS'); ultima = lambda st: st['sessoes'][-1]
    async def abre_em(minhas, l=393, a=791, store=None, caminho=None, aparelho=False):
        t = Tela(nav, url, l, a); t.dedo = l < 1100; await t.__aenter__(); minhas.append(t)
        for x in (RELOGIO, CAPTA) + ((APARELHO,) if aparelho else ()): await t.ctx.add_init_script(x)
        if store: await t.guarda(json.dumps(store))
        await volta(t, caminho); return t
    async def volta(t, caminho=None): await t.abre(caminho or PAG); await t.js(PREPARA); await t.js(JEITO)
    async def fecha(t): t.ok('console sem erros', not t.erros, t.erros[:2]); await t.__aexit__(None, None, None); return t.saida
    async def foto(t, nome, sel=None):
        if not fotos: return
        os.makedirs(fotos, exist_ok=True)
        if sel: await t.js("s=>document.querySelector(s).scrollIntoView({block:'center'})", sel)
        await t.pg.wait_for_timeout(300); await t.pg.screenshot(path='%s/%dx%d_%s.png' % (fotos, *t.tam, nome))
    async def cabe(t, onde): r = await t.js("n=>audit(n)", onde); t.ok(onde + ' cabe e lê bem', r.endswith(': ok'), r)
    abrir = lambda t, i: t.js("async i=>{ await tap('#btnHome'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"abrir\"][data-id=\"'+i+'\"]'); }", i)

    async def prova(t, horas=(7, 15.2, 17, 19, 20, 23, 24, 25, 26)):
        """uma prova inteira, sozinho, com cada toque na sua hora; devolve a sessão"""
        agua, gole, notas1, notas2, desc, sinais, escolha, trava, fim = horas
        await t.js(MONTA, {'a': 'OCR 371', 'b': 'OCR 372'}); await t.js("m=>passa(m)", agua - .5); await t.js("tap('#btnDescMontado')"); await t.js("m=>passa(m)", agua); await t.js("tap('#btnDescAgua')")
        await t.js("async m=>{ passa(m); await w(60); setv('#livre0','mel'); setv('#livre1','limão'); }", gole); await t.js("async m=>{ passa(m); await tap('#btnLivreOk'); }", notas1)
        for m in (notas2, desc, sinais): await t.js("async m=>{ document.querySelectorAll('#app input[data-axis]').forEach((e,i)=>{ e.value=4+i%4; e.dispatchEvent(new Event('input',{bubbles:true})); }); passa(m); await tap(prox()); }", m)
        await t.js("async m=>{ for(const p of [0,1]) await tap('[data-sinalest=\"nenhum\"][data-pos=\"'+p+'\"]'); passa(m); await tap('#btnFichaOk'); }", escolha); await t.js("async m=>{ await tap('[data-pref=\"0\"]'); passa(m); await tap('#btnTravarFicha'); }", trava)
        await t.js("async m=>{ passa(m); await esquerda('A'); await revela(); await w(500); }", fim); return ultima(await t.store())

    async def mesa(abre, l, a):
        t = await abre(l, a); s = await prova(t); f = s['desc']['fichas'][0]; em = lambda ms: (ms - s['criadaEm']) / 6e4
        t.ok('cada tela da ficha guarda a hora em que apareceu', [k for k, _ in f.get('telas') or []] == [0, 1, 2, 3, 4] and all(abs(em(x) - m) < .1 for (_, x), m in zip(f['telas'], (17, 19, 20, 23, 24))), [[k, round(em(x), 2)] for k, x in f.get('telas') or []])
        r = await t.js("tempo()"); et = r['et']; t.ok('o relatório diz o total e a meta', '26 min do plano travado à revelação' in r['txt'] and 'dentro da meta de 30 min' in r['txt'], r['txt'])
        t.ok('as quatro etapas, na ordem da mesa', [x['nome'] for x in et] == ['montagem', 'espera', 'prova e notas', 'revelação'], et); t.ok('com os minutos de cada uma, que somam o total', minutos(et) == [7, 8, 10, 1], [x['min'] for x in et])
        if len(et) == 4:
            quer = [[0, 7], [7, 15.2], [15.2, 25], [25, 26]]; t.ok('cada barra começa e acaba na hora dela, na mesma régua', all(len(x['us']) == 1 and abs(x['us'][0][0] - q[0] / 30) < .012 and abs(x['us'][0][1] - max(q[1], q[0] + .8) / 30) < .02 for x, q in zip(et, quer)), [x['us'] for x in et])
            t.ok('a meta está marcada no fim da régua', all(abs(x['meta'] - 1) < .012 for x in et), [x['meta'] for x in et])
        n = await t.js("numeros()"); t.ok('o número da meta aparece uma vez, numa linha', len(n) == 1 and n[0][0].replace('\xa0', ' ') == '30 min' and n[0][1], n)
        t.ok('dentro da meta, nenhum conselho', not re.search('Na próxima|depois da hora|encurtar', r['txt']), r['txt']); await cabe(t, 'relatório com as etapas'); await foto(t, '1_relatorio', '#rTempo')
        await t.js("dobras()"); p = await t.js("lim((document.querySelector('#rTempos')||{innerText:''}).innerText)"); t.ok('e dentro da ficha: quanto em cada tela', re.search(r'Primeira impressão 2 min, notas 3, descritores 3, sinais 1 e escolha 1\.', p), p)
        x = (await captura(nav, url, PAG, json.dumps(await t.store()))); o = x['sess'][s['id']]; b = json.loads(o['json'])['analise'].get('bancada') or {}
        t.ok('resumo e nota .md: as etapas, a contagem e a meta', all('26 min do plano travado à revelação (montagem 7 min · espera 8 min · prova e notas 10 min · revelação 1 min) · 1 par, 1 ficha · meta 30 min: dentro' in o[k] for k in ('resumo', 'md')) and '\nmin_bancada: 26\n' in o['md'], re.findall(r'Tempo de bancada.*', o['resumo']))
        t.ok('JSON: os minutos de cada etapa, as horas e a ficha por dentro', [e['k'] for e in b.get('etapas') or []] == ['montar', 'esperar', 'provar', 'revelar'] and abs(sum(e['min'] for e in b['etapas']) - b['total']) < .03 and [q['parte'] for q in b['fichas'][0]['partes']] == ['primeira impressão', 'notas', 'descritores', 'sinais', 'escolha'], b)
        l = [c for c in csv.reader(io.StringIO(o['csv'])) if c and c[0] in ('bancada', 'tempo_na_ficha')]; t.ok('CSV: uma linha por etapa, o total e as partes da ficha', [c[1] for c in l if c[0] == 'bancada'] == ['etapa', 'montagem', 'espera', 'prova e notas', 'revelação', 'total'] and abs(float(l[2][2]) - 8.2) < .11 and len([c for c in l if c[0] == 'tempo_na_ficha']) == 6, l)
        h = list(csv.DictReader(io.StringIO(x['csvHistorico'].lstrip('\ufeff')))); t.ok('CSV do histórico: uma coluna por etapa', h and [h[0].get(k) for k in ('min_montagem', 'min_espera', 'min_prova_e_notas', 'min_revelacao', 'min_pausa')] == ['7', '8', '10', '1', ''] and h[0]['min_bancada'] == '26', h and {k: v for k, v in h[0].items() if 'min_' in k})
        return await fecha(t)

    # as outras partes partem de uma sessão de verdade, com as horas trocadas: [água, gole, trava, fim], em minutos do plano travado; None tira a hora
    base = {}
    com_horas = functools.partial(com_as_horas, base)

    async def pausa(abre):
        """35 min, com 16 de montagem: a pausa sai do total, muda, sai, e nada mais na sessão se mexe"""
        st = historico(com_horas('lenta', 1, [(24.2, 34)], 35, (16,))); t = await abre(store=st); await abrir(t, 'lenta'); r = await t.js("tempo()"); s0 = ultima(await t.store()); fora = lambda s: {k: v for k, v in s.items() if k not in ('pausa', 'atualizadaEm')}
        t.ok('acima da meta: diz quanto, e onde procurar tempo', '35 min do plano' in r['txt'] and '5 min acima da meta' in r['txt'] and 'A montagem levou 16 min.' in r['txt'] and 'chaleira' in r['txt'], r['txt'])
        t.ok('com a régua maior que a meta, a marca fica dentro dela', all(abs(x['meta'] - 30 / 35) < .015 for x in r['et']) and len(r['et']) == 4, r['et']); await foto(t, '2_acima', '#rTempo'); t.ok('e oferece descontar uma pausa', r['pausa'] == 'Descontar uma pausa', r['pausa'])
        await t.js("tap('#btnPausa')"); m = await t.js("modal()"); f = await t.js("[document.activeElement.dataset.pausaem, document.querySelector('.box').scrollTop]"); t.ok('a janela abre na primeira pergunta, sem o teclado por cima', f == ['montar', 0], f); on = "()=>[...document.querySelectorAll('[data-pausaem]')].map(b=>lim(b.textContent)+(b.getAttribute('aria-pressed')==='true'?'*':''))"; o = await t.js(on)
        t.ok('a janela pergunta quando e quanto, e já sugere a etapa que passou', o == ['Montagem*', 'Espera', 'Prova e notas', 'Revelação'] and 'Quantos minutos' in m, [o, m]); await cabe(t, 'janela da pausa'); await foto(t, '3_pausa')
        for v, erro in (('', 'de 1 a 16'), ('0', 'de 1 a 16'), ('17', 'de 1 a 16'), ('2,5', 'de 1 a 16'), ('dez', 'de 1 a 16')):
            await t.js("async v=>{ setv('#fPausa',v); await tap('#btnPausaOk'); }", v); m = await t.js("modal()"); t.ok('"%s" não é uma pausa que caiba na montagem, e a janela diz o que cabe' % v, erro in m and 'pausa' not in ultima(await t.store()), m)
        await t.js("async()=>{ await tap('[data-pausaem=\"esperar\"]'); setv('#fPausa','9'); await tap('#btnPausaOk'); }"); m = await t.js("modal()"); t.ok('trocar a etapa troca o que cabe nela', 'de 1 a 8' in m and (await t.js(on))[1] == 'Espera*', [m, await t.js(on)])
        await t.js("async()=>{ await tap('[data-pausaem=\"montar\"]'); setv('#fPausa','9'); await tap('#btnPausaOk'); await w(500); }"); r = await t.js("tempo()"); s = ultima(await t.store()); foco = await t.js("document.activeElement.id")
        t.ok('descontada: o total e a etapa encolhem, e a frase diz o que saiu', '26 min do plano' in r['txt'] and 'sem a pausa de 9 min na montagem' in r['txt'] and 'dentro da meta' in r['txt'] and minutos(r['et']) == [7, 8, 10, 1], r); t.ok('o conselho some, porque a montagem não foi demorada', 'Na próxima' not in r['txt'], r['txt'])
        t.ok('guarda só os minutos e a etapa; o resto da sessão é o mesmo', s.get('pausa') == {'min': 9, 'onde': 'montar'} and fora(s) == fora(s0) and s['atualizadaEm'] > s0['atualizadaEm'], [s.get('pausa'), [k for k in s if s.get(k) != s0.get(k)]]); t.ok('e o foco volta ao botão', foco == 'btnPausa' and r['pausa'] == 'Mudar a pausa', [foco, r['pausa']]); await foto(t, '4_descontada', '#rTempo')
        x = await captura(nav, url, PAG, json.dumps(await t.store())); o = x['sess']['lenta']; h = list(csv.DictReader(io.StringIO(x['csvHistorico'].lstrip('\ufeff'))))[0]
        t.ok('nas exportações, a pausa aparece com o tempo já sem ela', '26 min do plano travado à revelação, sem a pausa de 9 min na montagem (montagem 7 min' in o['resumo'] and h['min_bancada'] == '26' and h['min_pausa'] == '9' and json.loads(o['json'])['analise']['bancada']['decorrido'] == 35 and ['bancada', 'pausa (montagem)', '9'] in [c[:3] for c in csv.reader(io.StringIO(o['csv']))], [re.findall('Tempo de bancada.*', o['resumo']), h['min_bancada'], h.get('min_pausa')])
        await t.js("tap('#btnPausa')"); v = await t.js("[document.querySelector('#fPausa').value, document.querySelectorAll('#btnPausaTira').length]"); o = await t.js(on); t.ok('de novo na janela, o que se disse está lá', v == ['9', 1] and o[0] == 'Montagem*', [v, o]); await t.js("async()=>{ await tap('#btnPausaTira'); await w(500); }"); r = await t.js("tempo()"); s = ultima(await t.store())
        t.ok('tirada a pausa, tudo volta', '35 min do plano' in r['txt'] and 'pausa' not in s and fora(s) == fora(s0) and r['pausa'] == 'Descontar uma pausa', [r['txt'], s.get('pausa')])
        # pausa no meio da prova: a etapa encolhe, e a linha das telas, que não sabe em qual foi, diz que a pausa está lá
        s = com_horas('telas', 1, [(15.2, 25)], 26, pausa={'min': 3, 'onde': 'provar'}); s['desc']['fichas'][0]['telas'] = [[k, s['criadaEm'] + m * 6e4] for k, m in enumerate((17, 19, 20, 23, 24))]; t3 = await abre(store=historico(s)); await abrir(t3, 'telas'); await t3.js("dobras()"); r = await t3.js("tempo()"); p = await t3.js("lim(document.querySelector('#rTempos').innerText)")
        t3.ok('pausa na prova: a etapa sem ela, e as telas dizem que a têm', minutos(r['et']) == [7, 8, 7, 1] and 'Primeira impressão 2 min, notas 3, descritores 3, sinais 1 e escolha 1.' in p and 'A pausa de 3 min está dentro de uma dessas partes.' in p, [r['et'], p]); await cabe(t3, 'telas com a pausa'); await fecha(t3); t.saida += t3.saida
        # a pausa do tamanho da etapa: ela some da conta, e nenhuma exportação pode depender de ela estar lá
        x = await captura(nav, url, PAG, json.dumps(historico(com_horas('toda', 1, [(24.2, 34)], 35, (16,), pausa={'min': 16, 'onde': 'montar'})))); o = x['sess']['toda']; l = [c[1:3] for c in csv.reader(io.StringIO(o.get('csv') or '')) if c and c[0] == 'bancada'][1:]
        t.ok('a etapa inteira descontada: as exportações saem, com as outras três e a pausa', l == [['espera', '8.2'], ['prova e notas', '9.8'], ['revelação', '1.0'], ['total', '19.0'], ['pausa (montagem)', '16']] and 'sem a pausa de 16 min na montagem (espera 8 min' in (o.get('resumo') or ''), [l, re.findall('Tempo de bancada.*', o.get('resumo') or '')])
        # revelada horas depois: deixa de valer como medida, e volta a valer quando se diz que houve pausa
        t2 = await abre(store=historico(com_horas('longa', 1, [(15.2, 25)], 205))); await abrir(t2, 'longa'); r = await t2.js("tempo()"); t2.ok('revelada horas depois: não serve como medida, e a tela oferece a pausa', 'não serve como medida' in r['txt'] and r['pausa'] == 'Descontar uma pausa', r['txt'])
        await t2.js("tap('#btnPausa')"); o = await t2.js(on); t2.ok('a etapa sugerida é a que passou', o[-1] == 'Revelação*', o); await t2.js("async()=>{ setv('#fPausa','178'); await tap('#btnPausaOk'); await w(500); }"); r = await t2.js("tempo()"); t2.ok('sem a pausa, volta a ser medida', '27 min do plano' in r['txt'] and 'dentro da meta' in r['txt'], r['txt'])
        await t2.js("async()=>{ await tap('#btnHome'); await tap('[data-act=\"historico\"]'); }"); h = await t2.js("lim(document.querySelector('.hist-item').innerText)"); t2.ok('e o Histórico mostra os minutos da bancada', '27 min de bancada' in h, h); return await fecha(t) + await fecha(t2)

    async def antigas(abre):
        """sessões de antes e de outras formas: o que não se guardou não se inventa"""
        duas = com_horas('dupla', 3, [(15.2, 25), (27, 35)], 37); rev = com_horas('revez', 2, [(15.2, 25), (39, 48)], 49, (7, 30), avaliadores=['Ana', 'Bia'], modo='revezamento')
        t = await abre(store=historico(com_horas('v36', 5, [(None, 25)], 26), com_horas('semrel', 4, [(15.2, 25)], 26, (None,), semRelogio=True), duas, rev, com_horas('relampago', 1, [(1.2, 1.9)], 2.5, (.6,)), com_horas('relampago2', .5, [(1.2, 1.9)], 2.5, (.6,), pausa={'min': 5, 'onde': 'montar'})))
        async def ve(i, quer, nomes, frase=''):
            await abrir(t, i); r = await t.js("tempo()"); t.ok('%s: %s' % (i, ', '.join(nomes)), [x['nome'] for x in r['et']] == nomes and minutos(r['et']) == quer and frase in r['txt'], [r['txt'], r['et']]); await cabe(t, 'relatório ' + i); return r
        g = lambda: t.js("lim((document.querySelector('#rGanho')||{textContent:''}).textContent)")
        await ve('v36', [7, 18, 1], ['montagem', 'espera e prova', 'revelação']); await ve('semrel', [15, 10, 1], ['até a primeira prova', 'prova e notas', 'revelação']); r = await ve('dupla', [7, 10, 18, 2], ['montagem', 'espera', 'prova e notas', 'revelação'], '1 par, 2 fichas')
        t.ok('duas fichas: a espera e a prova aparecem nas duas vezes', [len(x['us']) for x in r['et']] == [1, 2, 2, 1], r['et']); t.ok('com duas fichas, a prova mais longa não é problema a resolver', not await g(), await g()); r = await ve('revez', [12, 17, 19, 1], ['montagem', 'espera', 'prova e notas', 'revelação'], '2 pares, 2 fichas'); t.ok('par novo: duas montagens', [len(x['us']) for x in r['et']] == [2, 2, 2, 1], r['et']); await foto(t, '5_revezamento', '#rTempo')
        await abrir(t, 'relampago'); r = await t.js("tempo()"); t.ok('sem nenhuma etapa de 1 min, não há pausa a descontar', len(r['et']) == 4 and not r['pausa'], r); await abrir(t, 'relampago2'); r = await t.js("tempo()"); t.ok('nem a mudar, se um arquivo trouxe uma', len(r['et']) == 3 and not r['pausa'], r); await abrir(t, 'revez')
        await t.js("dobras()"); p = await t.js("lim((document.querySelector('#rTempos')||{innerText:''}).innerText)"); t.ok('sem a hora das telas, não se diz quanto se ficou em cada uma', 'primeira impressão' not in p.lower() and p, p); return await fecha(t)

    async def historicas(abre):
        """o costume: com duas provas medidas ou mais, a mediana de cada etapa no Histórico e na configuração"""
        l = [com_horas('um', 9, [(15.2, 25)], 26), com_horas('dois', 6, [(17.3, 30)], 31, (9,)), com_horas('tres', 2, [(21, 30)], 32, (12,))]; t = await abre(store=historico(*l)); await t.js("tap('[data-act=\"historico\"]')"); await t.js("dobras()")
        d = await t.js("({ et:etapas('#histEtapas'), txt:lim((document.querySelector('#histTempo')||{innerText:''}).innerText) })"); t.ok('Histórico: a mediana de cada etapa', [x['nome'] for x in d['et']] == ['montagem', 'espera', 'prova e notas', 'revelação'] and minutos(d['et']) == [9, 8, 10, 1] and '3 comparações' in d['txt'], d)
        t.ok('e o total de cada prova, da mais antiga à mais nova', [int(x) for x in re.findall(r'(\d+) min\b(?! de)', d['txt'][d['txt'].rfind('Prova a prova'):])] == [26, 31, 32], d['txt']); await cabe(t, 'Histórico com o tempo'); await foto(t, '6_historico', '#histTempo')
        await t.js("async()=>{ await tap('#btnHome'); await tap('[data-act=\"nova\"]'); await dobras(); }"); c = await t.js("lim((document.querySelector('#medidaEtapas')||{textContent:''}).textContent)"); t.ok('na configuração, o costume aparece como medida, e não como estimativa', re.search(r'3 (?:provas|comparações)', c) and 'montagem 9 min, espera 8, prova e notas 10 e revelação 1' in c, c); await cabe(t, 'configuração com as medidas')
        t2 = await abre(store=historico(l[0])); await t2.js("tap('[data-act=\"historico\"]')"); t2.ok('com uma prova só, ainda não há costume', not await t2.js("!!document.querySelector('[data-key=\"hist-tempo\"]')")); return await fecha(t) + await fecha(t2)

    PASSOS = "()=>({ p:[...document.querySelectorAll('.passos li')].map(e=>lim(e.innerText)), como:vis(document.querySelector('#btnComo')), h1:lim(document.querySelector('#app h1').textContent) })"
    async def montagem(abre):
        """a montagem diz a chaleira e a purga, em cada prova, sozinho e com mais gente; e só quando fazem sentido"""
        saida = []; CH, PU = 'Ligue a chaleira', re.compile('^Moa uma torra por vez: um pouco no lixo, depois')
        async def ve(t, nome, chaleira=True):
            r = await t.js(PASSOS); t.ok(nome + (': primeiro a chaleira' if chaleira else ': sem chaleira para ligar'), bool(r['p']) and r['p'][0].startswith(CH) == chaleira and sum(CH in x for x in r['p']) == int(chaleira), r); t.ok(nome + ': antes de cada torra, a purga do moedor', sum(bool(PU.search(x)) for x in r['p']) == 1, r['p'])
            t.ok(nome + ': "Como fazer?" à mão', r['como'], r); await t.js("tap('#btnComo')"); m = await t.js("modal()"); t.ok(nome + ': e ele explica a montagem', 'Montar' in m and 'moedor' in m and 'Por quê' in m and ('chaleira' in m) == chaleira, m); await cabe(t, nome + ', como fazer'); await t.js("tap('.modal [data-act=\"fechar\"]')"); await cabe(t, nome)
        t = await abre(); await t.js(MONTA, {'a': 'OCR 371', 'b': 'OCR 372'}); await ve(t, 'A/B sozinho')
        b = await t.js("async()=>{ window.scrollTo(0,0); await w(200); const y=e=>e.getBoundingClientRect(); return [scrollY, Math.round(y([...document.querySelectorAll('.passos li')].pop()).bottom), Math.round(y(document.querySelector('#btnComo')).bottom), Math.round(y(document.querySelector('#app .acts-fixas')).top)]; }"); await foto(t, '7_montagem')
        t.ok('no celular, sem rolar, os passos da montagem cabem inteiros acima do botão', b[0] == 0 and b[1] <= b[3], b); t.ok('e "Como fazer?" também está à vista', b[2] <= b[3], b); saida += await fecha(t)
        t = await abre(); await t.js("nova(/^Preparador/,/^Comparação cega/,['Ana','Bia'])"); await t.js("async()=>{ setv('#fPreparador','Caio'); await w(60); await tap('#btnTravar'); await tap('#btnDescVerMapa'); }"); await ve(t, 'A/B com quem prepara'); await t.js("tap('#btnDescAgua')"); r = await t.js(PASSOS); t.ok('servida a água, a chaleira sai da lista', not any(CH in x for x in r['p']), r['p']); saida += await fecha(t)
        t = await abre(); await t.js("async()=>{ await nova(/^Embaralhar/,/^Só triângulo/,[]); await tap('#btnTravar'); await tap('#btnPreparar'); }"); await ve(t, 'triângulo sozinho'); saida += await fecha(t)
        t = await abre(); await t.js("async()=>{ await nova(/^Embaralhar/,/^Prova em pares/,[]); await tap('#btnTravar'); await tap('#btnPreparar'); }"); await ve(t, 'pares sozinho'); saida += await fecha(t)
        t = await abre(); await t.js("async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await dobras(); setv('[data-bind=\"draft.preparo.metodo\"]','V60'); await tap('#btnTravar'); }"); await ve(t, 'coado', False); saida += await fecha(t); return saida

    async def acesa(abre):
        """montando sozinho, com as mãos no moedor, a tela não apaga; com mais gente, o mapa não fica exposto"""
        t = await abre(aparelho=True); await t.js(MONTA, {'a': 'OCR 371', 'b': 'OCR 372'}); await t.js("passa(1)"); a = await t.js("async()=>{ await w(100); return window.tela; }"); await t.js("passa(14)"); b = await t.js("async()=>{ await w(100); return window.tela; }"); await t.js("passa(16)"); c = await t.js("async()=>{ await w(100); return window.tela; }")
        t.ok('a tela da montagem fica acesa até 15 min, e não mais', [a, b, c] == [1, 1, 0], [a, b, c])
        # é com a chaleira na mão que se toca em "Comecei a servir a água"; e quem sai e volta logo não espera os 30 s de um pedido negado
        r = [await t.js("async q=>{ await tap(q); tique(); await w(100); return window.tela; }", q) for q in ('#btnDescMontado', '#btnDescAgua', '#btnHome', '#app [data-act="retomar"]')]
        t.ok('embaralhado, ela espera a água acesa, segue com o relógio, apaga fora da prova e volta com ela', r == [1, 1, 0, 1], r); u = await abre(aparelho=True); await u.js("nova(/^Preparador/,/^Comparação cega/,['Ana','Bia'])"); await u.js("async()=>{ setv('#fPreparador','Caio'); await w(60); await tap('#btnTravar'); await tap('#btnDescVerMapa'); passa(1); await w(100); }"); u.ok('com quem prepara, o mapa pode apagar', await u.js("window.tela") == 0, await u.js("window.tela")); return await fecha(t) + await fecha(u)

    async def restaura(abre):
        """backup: a pausa e as telas boas voltam iguais; as ilegíveis saem, e a sessão entra"""
        boa = com_horas('boa', 3, [(15.2, 25)], 26, pausa={'min': 4, 'onde': 'provar'}); ini = boa['criadaEm']; boa['desc']['fichas'][0]['telas'] = [[0, ini + 17 * 6e4], [1, ini + 18 * 6e4]]; ruim = com_horas('ruim', 2, [(15.2, 25)], 26, pausa={'min': 'x', 'onde': 'montar'}); ruim['desc']['fichas'][0]['telas'] = [[9, 'ontem']]
        t = await abre(); await t.js("""async txt=>{ await tap('[data-act="historico"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([txt],'b.json',{type:'application/json'})); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(400); await tap('[data-act="restaurar-ok"]'); await w(500); }""", json.dumps(historico(boa, ruim)))
        l = {s['id']: s for s in (await t.store())['sessoes']}; t.ok('a pausa e as telas boas voltam', l['boa'].get('pausa') == {'min': 4, 'onde': 'provar'} and len(l['boa']['desc']['fichas'][0].get('telas') or []) == 2, l['boa'].get('pausa')); t.ok('as ilegíveis saem, e a sessão entra', 'pausa' not in l['ruim'] and 'telas' not in l['ruim']['desc']['fichas'][0], [l['ruim'].get('pausa'), l['ruim']['desc']['fichas'][0].get('telas')])
        await abrir(t, 'ruim'); r = await t.js("tempo()"); t.ok('e o tempo dela é o das horas que ficaram', '26 min do plano' in r['txt'], r['txt']); return await fecha(t)

    partes = {'mesa': lambda abre: mesa(abre, 393, 791), 'tablet': lambda abre: mesa(abre, 768, 1024), 'pausa': pausa, 'antigas': antigas, 'historico': historicas, 'montagem': montagem, 'acesa': acesa, 'restaura': restaura}
    quais = [q for q in os.environ.get('BANCADA', '').split(',') if q] or list(partes)
    async def uma(p):
        minhas = []
        try: return [x[:7] + p + ': ' + x[7:] for x in await partes[p](functools.partial(abre_em, minhas))]
        except Exception as e:
            feito = [x[:7] + p + ': ' + x[7:] for t in minhas for x in t.saida]
            for t in minhas:
                try: await t.__aexit__(None, None, None)
                except Exception: pass
            return feito + ['FALHA  %s: %s: %s' % (p, type(e).__name__, str(e)[:700])]
    if set(quais) & {'pausa', 'antigas', 'historico', 'restaura'}:
        ab = []; t = await abre_em(ab)
        try: base['s'] = await prova(t)
        finally: await t.__aexit__(None, None, None)
    saida = []
    for i in range(0, len(quais), 4): saida += [x for r in await asyncio.gather(*[uma(p) for p in quais[i:i + 4]]) for x in r]   # de quatro em quatro: mais que isso atrasa os toques
    return saida

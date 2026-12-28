"""A prova marcada para outro dia e o plano lido em frases antes de travar (v2.35).

leitura   o bloco "Confira o plano" diz o que vai ser travado, acompanha o que se escreve e nunca diz a previsão; o descanso é contado por fora, da data que está no .alog
marcar    da configuração ao início: os dias, o descanso em cada um, o da última prova já marcado, e nada se perde do que foi preenchido
dia       o início pelo calendário: antes, no dia e depois; com sessão aberta; na virada da noite
abrir     a prova marcada aberta: o que se muda fica, mudar o dia, desmarcar com volta, recarregar no meio, travar tira da lista
coluna    no computador, o plano e o lembrete ao lado do formulário: tudo o que está ali se alcança rolando um pouco, sem ir ao fim da página
copia     backup, restauração (só acrescenta, a prova já feita não volta, o que não se lê fica de fora) e ida e volta por uma versão antiga do app
"""
import asyncio, datetime, json, pathlib, re
from toques import PREPARA

DIA = datetime.date
SEM, MES = ['segunda', 'terça', 'quarta', 'quinta', 'sexta', 'sábado', 'domingo'], ['jan', 'fev', 'mar', 'abr', 'mai', 'jun', 'jul', 'ago', 'set', 'out', 'nov', 'dez']
curto = lambda d: '%s, %d %s' % (SEM[d.weekday()], d.day, MES[d.month - 1])
LIMPO = ".replace(/\\xa0/g,' ').replace(/[ \\t]+/g,' ').trim()"
PLANO = "()=>{ const e=document.querySelector('#planoLido'); return e&&e.checkVisibility()?e.innerText%s:null; }" % LIMPO
CAIXA = "()=>{ const e=document.querySelector('.modal .box'); return e?e.innerText%s:''; }" % LIMPO
AVISO = "()=>document.querySelector('#toastRoot').innerText%s" % LIMPO
INICIO = """()=>{ const x=e=>e.innerText.replace(/\\xa0/g,' ').replace(/\\s+/g,' ').trim(), p=document.querySelector('.capa .btn.primary'); return { h1:x(document.querySelector('#app h1')), principal:p&&x(p), ato:p&&p.dataset.act, foco:document.activeElement.tagName,
  marcadas:[...document.querySelectorAll('#app section')].filter(s=>/^Provas marcadas/.test(x(s))).flatMap(s=>[...s.querySelectorAll('li')].map(x)), outras:[...document.querySelectorAll('.capa .btn:not(.primary)')].map(x) }; }"""
DIAS = "()=>[...document.querySelectorAll('.dias [data-dia]')].map(b=>({ dia:b.dataset.dia, txt:b.innerText.replace(/\\xa0/g,' ').replace(/\\s+/g,' ').trim(), fala:b.textContent.replace(/\\xa0/g,' ').replace(/\\s+/g,' ').trim(), on:b.getAttribute('aria-pressed')==='true' }))"
RASCUNHO = "()=>{ dispatchEvent(new Event('pagehide')); return (JSON.parse(localStorage.getItem('triangulo_ocr_v3_ui'))||{}).draft; }"
PREENCHE = "async(o)=>{ await tap('[data-act=\"nova\"]'); await dobras(); setv('#fA',o.A||'OCR 371'); setv('#fB',o.B||'OCR 372'); setv('#fObjetivo',o.obj||'mais doce e encorpada'); if(o.mud) setv('#fMudancas',o.mud); if(!o.modo) await tap(btn(/^Embaralhar/)); await w(60); }"
MARCA = "async d=>{ await tap('[data-act=\"marcar\"]'); await w(60); const b=document.querySelector('.dias [data-dia=\"'+d+'\"]'); if(b) await tap(b); else setv('#fDia',d); await w(60); await tap('#btnMarcar'); await w(300); }"


async def agenda(nav, url, Tela, gerado, logs):
    torrada = lambda n: DIA.fromisoformat(re.search(r"'roastisodate': '(\d{4}-\d\d-\d\d)'", (pathlib.Path(logs) / ('OCR %s.alog' % n)).read_text(encoding='utf-8', errors='replace'))[1])
    d371, d372, d369 = torrada(371), torrada(372), torrada(369); assert d371 == d372 != d369, (d371, d372, d369)
    hora = lambda d, h=9, m=30: datetime.datetime(d.year, d.month, d.day, h, m); mais = lambda d, n: d + datetime.timedelta(days=n)

    async def abre(t, d, **k):
        await t.pg.clock.set_fixed_time(hora(d, **k)); await t.abre(); await t.js(PREPARA)

    async def leitura():
        async with Tela(nav, url, 390, 844) as t:
            hoje = mais(d371, 3); await abre(t, hoje); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); await dobras(); }"); t.ok('sem os dois códigos, não há plano para ler', await t.js(PLANO) is None, await t.js(PLANO))
            await t.js("setv('#fA','OCR 371')"); so = await t.js(PLANO); await t.js("setv('#fB','OCR 372')"); a = await t.js(PLANO)
            if not t.ok('com os dois, o plano aparece lido em frases', 'Guardar até a torra' in so and 'às cegas' not in so and a and 'OCR 371 (controle)' in a and 'OCR 372 (variante)' in a and 'duas xícaras às cegas' in a, [so, a]): return t.saida
            await t.js("async()=>{ await tap(btn(/^Embaralhar/)); setv('#fObjetivo','mais doce e <b>viva</b>'); setv('#fMudancas','gás depois do 1C\\ncarga'); await w(60); }"); a = await t.js(PLANO)
            t.ok('acompanha o que se escreve, com as palavras de quem escreveu', '“mais doce e <b>viva</b>”' in a and 'gás depois do 1C' in a and 'carga' in a and await t.js("!document.querySelector('#planoLido b:not(#planoLido p > b)') && !/viva/.test([...document.querySelectorAll('#planoLido b')].map(b=>b.textContent).join())"), a)
            t.ok('diz quem prova e quanto leva', re.search(r'[Uu]ma pessoa só monta, embaralha sem olhar e prova', a) and re.search(r'\d+ min', a), a)
            await t.js("async()=>{ await tap('[data-prev=\"corpo\"][data-dir=\"menos\"]'); await w(60); }"); b = await t.js(PLANO); t.ok('a previsão não é lida: quem vai provar pode estar perto', 'corpo' not in b.lower() and b == a, b)
            r = []
            for passos, tem in (("await tap('[data-mod=\"dir\"]')", 'pares (falta escolher quantos)'), ("await tap('[data-atributo=\"docura\"]'); await tap('[data-parset=\"9\"]')", '9 pares, três por dia'), ("await tap('[data-parset=\"6\"]')", 'Leva cerca de 20 min por dia, em 2 dias'), ("await tap('[data-mod=\"tri\"]')", 'tríades (falta escolher quantas)'), ("await tap('[data-nset=\"6\"]')", 'em 6 tríades'), ("await tap('[data-mod=\"tri+desc\"]')", '6 tríades e, depois, duas xícaras'), ("await tap('[data-mod=\"desc\"]'); await tap(btn(/^Preparador dedicado/)); setv('#fPreparador','Carla'); setv('#fAval','Ana'); await tap('#btnAddAval'); setv('#fAval','Bruno'); await tap('#btnAddAval')", 'Carla prepara. Ana e Bruno provam'), ("await tap(btn(/^Revezamento/))", 'Ana e Bruno se revezam'), ("await tap('[data-mod=\"dir\"]'); await tap('[data-parset=\"6\"]')", 'num dia só'), ("await tap('[data-mod=\"desc\"]'); await tap(btn(/^Embaralhar/))", 'Ana e Bruno provam o mesmo par')):
                await t.js('async()=>{ %s; await w(60); }' % passos); x = await t.js(PLANO) or ''; r += [] if tem in x and not re.search(r'undefined|NaN|null|\.\.|  ', x) else [tem + ' ≠ ' + x]
            t.ok('cada jeito de comparar e cada forma de se organizar tem a sua frase', not r, r)
            # descanso: a data vem do .alog, e a conta é de dias no calendário
            t.ok('sem data de torra, não se fala em descanso', 'descanso' not in await t.js(PLANO)); await t.js("async()=>{ await put('OCR 371.alog','A'); await tap('#alogAplicar'); await w(300); await put('OCR 372.alog','B'); await tap('#alogAplicar'); await w(300); }"); a = await t.js(PLANO)
            t.ok('com os dois .alog, o descanso de hoje', 'as duas têm %d dias de descanso' % (hoje - d371).days in a, a)
            await t.js("async()=>{ await put('OCR 369.alog','A'); await tap('#alogAplicar'); await w(300); }"); a = await t.js(PLANO); x, y = (hoje - d369).days, (hoje - d372).days
            t.ok('torras de dias diferentes: avisa antes da prova, não depois, com o código de cada uma', 'OCR 369 tem %d dias de descanso e OCR 372, %d' % (x, y) in a and 'pode ser do descanso' in a, a); au = await t.js("audit('plano lido')"); t.ok('a tela passa na auditoria', au.endswith(': ok'), au); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        # idade digitada, sem .alog: vale a de quem digitou, com a data em que foi escrita
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js(PREENCHE, {}); await t.js("async()=>{ await dobras(); setv('#p_idadeA','5 dias'); setv('#p_idadeB','5 dias'); await w(60); }"); a = await t.js(PLANO); t.ok('idade digitada: aparece como foi escrita', 'OCR 371, 5 dias' in a and 'OCR 372, 5 dias' in a and 'digitada em' not in a, a)
            await t.js(MARCA, '2026-12-30'); await abre(t, DIA(2026, 12, 30)); await t.js("tap('[data-act=\"plano\"]')"); a = await t.js(PLANO); t.ok('no dia da prova, o app lembra que ela foi escrita antes', 'digitada em 26 dez' in a, a); t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

    async def coluna(): return sum(await asyncio.gather(*[aolado(*x) for x in ((1366, 768), (1366, 640), (1920, 1080))]), [])
    async def aolado(l, a):
        async with Tela(nav, url, l, a) as t:
            await abre(t, mais(d371, 3)); await t.js(PREENCHE, {'obj': 'mais doce e encorpada, para coado', 'mud': 'gás depois do 1C\ncarga 5 °C menor'}); await t.js("async()=>{ await put('OCR 369.alog','A'); await tap('#alogAplicar'); await w(300); await put('OCR 372.alog','B'); await tap('#alogAplicar'); await w(300); }")
            m = await t.js("""async()=>{ const b=document.querySelector('#topbar'), v=e=>{ const r=e.getBoundingClientRect(); return r.top>=b.getBoundingClientRect().bottom-1&&r.bottom<=innerHeight+1; }, itens=()=>[...document.querySelectorAll('[data-bench]')],
              le=async y=>{ scrollTo(0,y); await w(150); return { plano:v(document.querySelector('#planoLido h2')), itens:itens().filter(x=>v(x.closest('label'))).length }; }, fim=document.documentElement.scrollHeight-innerHeight; return { n:itens().length, topo:await le(0), meio:await le(Math.round(fim*.4)), volta:await le(0) }; }""")
            t.ok('%d×%d: o plano está à vista ao abrir, e rolando um pouco o lembrete inteiro também' % (l, a), m['topo']['plano'] and m['volta']['plano'] and m['n'] == 4 and m['meio']['itens'] == 4, m); return t.saida

    async def marcar():
        async with Tela(nav, url, 390, 844) as t:
            hoje = mais(d371, 1); await abre(t, hoje); await t.js(PREENCHE, {'mud': 'gás depois do 1C'}); await t.js("async()=>{ await put('OCR 371.alog','A'); await tap('#alogAplicar'); await w(300); await put('OCR 372.alog','B'); await tap('#alogAplicar'); await w(300); await tap('[data-prev=\"corpo\"][data-dir=\"mais\"]'); await tap('[data-bench=\"0\"]'); }"); era = await t.js(RASCUNHO)
            if not t.ok('a configuração oferece marcar para outro dia', await t.js("!!document.querySelector('#planoLido [data-act=\"marcar\"]')")): return t.saida
            await t.js("tap('[data-act=\"marcar\"]')"); l = await t.js(DIAS); a = await t.js(CAIXA)
            t.ok('duas semanas de dias, a partir de hoje', [x['dia'] for x in l] == [mais(hoje, i).isoformat() for i in range(14)], [x['dia'] for x in l]); t.ok('cada dia diz o descanso que as torras terão', all(re.search(r'\b%d dias?( de descanso)?$' % (1 + i), x['txt']) and ('%d dia' % (1 + i)) + ('s' if i else '') + ' de descanso' in x['fala'] for i, x in enumerate(l)), [l[0], l[6]])
            t.ok('sem prova anterior, nada vem escolhido, e o botão espera', not any(x['on'] for x in l) and await t.js("document.querySelector('#btnMarcar').disabled"), l[:2]); t.ok('a janela diz que o app não avisa no dia', 'não avisa' in a and 'tela inicial' in a, a); au = await t.js("audit('dias')"); t.ok('a janela passa na auditoria', au.endswith(': ok'), au)
            alvo = mais(d371, 7); await t.js("d=>tap(document.querySelector('.dias [data-dia=\"'+d+'\"]'))", alvo.isoformat()); a = await t.js(CAIXA); t.ok('escolhido o dia, a frase confere a data e o descanso', curto(alvo) in a and 'As duas terão 7 dias de descanso' in a and 'Marcar para ' + curto(alvo) in a, a)
            await t.js("()=>setv('#fDia','2020-01-01')"); t.ok('um dia que já passou não se marca', await t.js("document.querySelector('#btnMarcar').disabled") and 'hoje em diante' in await t.js(CAIXA), await t.js(CAIXA)); await t.js("d=>setv('#fDia',d)", mais(hoje, 40).isoformat()); a = await t.js(CAIXA); t.ok('outra data, além das duas semanas, também', curto(mais(hoje, 40)) in a and '41 dias de descanso' in a, a)
            dito = await t.js("async d=>{ await tap(document.querySelector('.dias [data-dia=\"'+d+'\"]')); await tap('#btnMarcar'); await w(500); return (" + AVISO + ")(); }", alvo.isoformat()); i = await t.js(INICIO); st = await t.store(); p = (st.get('planos') or [{}])[0]
            t.ok('marcada, volta ao início e diz o dia', i['h1'] == 'Da mesa à decisão de torra' and curto(alvo) in dito, [i, dito]); t.ok('a lista mostra as torras, em quantos dias e o descanso', len(i['marcadas']) == 1 and all(x in i['marcadas'][0] for x in ('OCR 371 × OCR 372', 'em 6 dias', '7 dias de descanso')), i['marcadas'])
            d = p.get('d') or {}; igual = lambda k: d.get(k) == era.get(k); t.ok('nada do que foi preenchido se perdeu', len(st['planos']) == 1 and p.get('dia') == alvo.isoformat() and all(igual(k) for k in ('A', 'B', 'objetivo', 'mudancas', 'modo', 'mod', 'previsto', 'torra', 'preparo', 'avaliadores')), [k for k in era if not igual(k)]); t.ok('o lembrete de bancada não vai junto: é do dia da prova', not any((d.get('bench') or {}).values()), d.get('bench'))
            t.ok('nenhuma sessão nasceu, e não ficou rascunho', not st['sessoes'] and not await t.js(RASCUNHO)); t.ok('começar outra comparação continua o principal, porque hoje não é o dia', i['ato'] == 'nova', i)
            await t.js("tap('[data-act=\"plano\"]')"); a = await t.js(PLANO); t.ok('aberta antes do dia, o plano diz o descanso do dia da prova, não o de hoje', 'Na prova, as duas terão 7 dias de descanso' in (a or '') and 'Hoje' not in (a or ''), a); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        # com uma prova anterior, o descanso dela já vem escolhido. A anterior é gerada: 9 dias
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, mais(d371, 9)); await t.js(PREENCHE, {}); await t.js("async()=>{ await put('OCR 371.alog','A'); await tap('#alogAplicar'); await w(300); await put('OCR 372.alog','B'); await tap('#alogAplicar'); await w(300); document.querySelectorAll('[data-bench]').forEach(c=>c.click()); await tap('#btnTravar'); }"); st = await t.store(); st['sessoes'][0].update(status='revelada'); st['sessoes'][0]['desc'].update(reveladaEm=1); st['sessoes'][0]['desc']['fichas'] = []
            await t.pg.goto(url + '/icon.svg'); await t.js("s=>{ localStorage.clear(); localStorage.setItem('triangulo_ocr_v3',s); }", json.dumps(st)); hoje = mais(d371, 2); await abre(t, hoje); await t.js(PREENCHE, {}); await t.js("async()=>{ await put('OCR 371.alog','A'); await tap('#alogAplicar'); await w(300); await put('OCR 372.alog','B'); await tap('#alogAplicar'); await w(300); await tap('[data-act=\"marcar\"]'); }"); l = [x['dia'] for x in await t.js(DIAS) if x['on']]; a = await t.js(CAIXA)
            t.ok('o descanso da última prova já vem escolhido, e a frase diz de onde veio', l == [mais(d371, 9).isoformat()] and 'como na última prova' in a and '9 dias' in a, [l, a]); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
        # sair da configuração: marcar é a terceira saída
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); setv('#fA','OCR 1'); await tap('.cab [data-act=\"home\"]'); }"); so = await t.js("!!document.querySelector('.modal [data-act=\"marcar\"]')"); await t.js("async()=>{ await tap('#homeCont'); setv('#fB','OCR 2'); await tap('.cab [data-act=\"home\"]'); }"); a = await t.js(CAIXA); r = await t.js("!!document.querySelector('.modal [data-act=\"marcar\"]')")
            t.ok('ao sair, além de descartar, dá para marcar (com os dois códigos)', not so and r and 'Descartar' in a, [so, a]); await t.js("async()=>{ await tap('.modal [data-act=\"marcar\"]'); await w(60); }"); a = await t.js(CAIXA); t.ok('e leva à escolha do dia', 'Quando você vai provar' in a, a); au = await t.js("audit('dias sem torra')"); t.ok('sem data de torra, a janela passa na auditoria', au.endswith(': ok') and 'descanso' not in a.split('Outra data')[0].split('tela inicial')[1], [au, a])
            await t.js("async()=>{ await tap('.dias [data-dia=\"2026-12-26\"]'); await tap('#btnMarcar'); await w(400); }"); i = await t.js(INICIO); t.ok('marcar para mais tarde, hoje', i['ato'] == 'plano' and i['principal'].startswith('Provar hoje') and 'OCR 1 × OCR 2' in i['principal'], i); t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

    async def dia():
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); r = {}
            for a, b, d in (('OCR 10', 'OCR 11', '2026-12-28'), ('OCR 20', 'OCR 21', '2027-01-03')): await t.js(PREENCHE, {'A': a, 'B': b}); await t.js(MARCA, d)
            for nome, d in (('antes', DIA(2026, 12, 27)), ('no dia', DIA(2026, 12, 28)), ('depois', DIA(2026, 12, 30)), ('virada', DIA(2027, 1, 3))): await abre(t, d); r[nome] = await t.js(INICIO)
            x = r['antes']; t.ok('antes do dia: as duas na lista, na ordem, e a de amanhã diz amanhã', x['ato'] == 'nova' and len(x['marcadas']) == 2 and 'OCR 10' in x['marcadas'][0] and 'amanhã' in x['marcadas'][0] and 'em 7 dias' in x['marcadas'][1], x)
            x = r['no dia']; t.ok('no dia: provar é a ação principal, e começar outra continua à mão', x['ato'] == 'plano' and x['principal'].startswith('Provar hoje') and 'OCR 10 × OCR 11' in x['principal'] and any('Nova comparação' in y for y in x['outras']) and len(x['marcadas']) == 1, x)
            x = r['depois']; t.ok('passou do dia: a prova espera, sem cobrança', x['ato'] == 'plano' and 'estava marcada para 28 dez' in x['principal'] and not re.search(r'atras|perd|venc', x['principal'], re.I), x); x = r['virada']; t.ok('com uma de hoje e uma que passou, a de hoje vem primeiro', 'OCR 20 × OCR 21' in x['principal'] and len(x['marcadas']) == 1 and 'OCR 10' in x['marcadas'][0], x)
            # o aparelho passou a noite no início
            await abre(t, DIA(2026, 12, 27), h=23); await t.pg.clock.set_fixed_time(hora(DIA(2026, 12, 28), 7)); await t.js("()=>document.dispatchEvent(new Event('visibilitychange'))"); i = await t.js(INICIO); t.ok('na virada da noite, o início se refaz ao voltar para o app', i['ato'] == 'plano' and 'OCR 10' in i['principal'], i)
            # com sessão aberta, retomar vem antes
            await t.js("async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); }"); await t.abre(); await t.js("()=>document.querySelector('#topbar [data-act=\"home\"]').click()"); await t.js('w(300)'); i = await t.js(INICIO); t.ok('com uma sessão aberta, retomar vem primeiro, e a de hoje fica na lista', i['ato'] == 'retomar' and 'hoje' in i['marcadas'][0], i); a = await t.js("audit('início')"); t.ok('passa na auditoria', a.endswith(': ok'), a); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        # prova em pares: a mesa de hoje já foi feita
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js("""()=>{ const s=OCR.newSession({A:'OCR 371',B:'OCR 372',objetivo:'mais doce',avaliadores:['Você'],modo:'solo',tri:false,desc:false,pares:9,alvo:{eixo:'docura',dir:'mais'},preparo:{}}); s.dir.mesas=OCR.montaMesas({n:9,mode:'solo',tasters:['Você'],preparer:''}); s.status='pares'; s.dir.etapa={mesa:0,fase:'registrada'};
              const m=s.dir.mesas[0], h=Date.now(); m.ini=m.aguaEm=h-1e6; m.resp=[0,1,2].map(()=>({t:h,lado:0,letra:'A',min:9})); m.fim=h; localStorage.setItem('triangulo_ocr_v3',JSON.stringify({schema:3,sessoes:[s]})); }"""); await t.abre(); await t.js("()=>document.querySelector('#topbar [data-act=\"home\"]').click()"); await t.js('w(300)'); i = await t.js(INICIO); t.ok('em pares, o início diz que a mesa de hoje já foi', i['ato'] == 'retomar' and 'mesa 2 de 3' in i['principal'] and 'a de hoje já foi' in i['principal'], i)
            await abre(t, DIA(2026, 12, 27)); await t.js("()=>document.querySelector('#topbar [data-act=\"home\"]').click()"); await t.js('w(300)'); i = await t.js(INICIO); t.ok('e no dia seguinte, não', 'já foi' not in i['principal'], i); t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

    async def abrir():
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js(PREENCHE, {'mud': 'carga'}); await t.js("async()=>{ await tap('[data-prev=\"docura\"][data-dir=\"mais\"]'); }"); await t.js(MARCA, '2026-12-29'); await t.js("tap('[data-act=\"plano\"]')"); a = await t.js("document.querySelector('#app .cab').innerText.replace(/\\xa0/g,' ')")
            t.ok('aberta antes do dia: diz para quando é e que o que se muda fica guardado', 'Prova marcada' in a and 'terça, 29 dez' in a.lower() and 'fica guardado' in a, a); y = await t.js("()=>['#planoLido','.bench','#fA'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().top))"); t.ok('no celular, o plano e o lembrete vêm antes dos campos: no dia, não se atravessa o formulário', y[0] < y[1] < y[2], y)
            await t.pg.set_viewport_size({'width': 844, 'height': 390}); await t.js('w(300)'); y = await t.js("()=>['#planoLido','.bench','#fA'].map(s=>Math.round(document.querySelector(s).getBoundingClientRect().top+scrollY))"); t.ok('deitado, também', y[0] < 120 and y[0] < y[1] < y[2], y); await t.pg.set_viewport_size({'width': 390, 'height': 844}); await t.js('w(300)')
            await t.js("async()=>{ setv('#fObjetivo','mais limpa'); await tap('.cab [data-act=\"home\"]'); await w(300); }"); i = await t.js(INICIO); st = await t.store(); t.ok('sair não pergunta nada, e a mudança fica', i['h1'].startswith('Da mesa') and st['planos'][0]['d']['objetivo'] == 'mais limpa' and len(st['planos']) == 1, [i, len(st['planos'])])
            # recarregar no meio volta à mesma prova marcada
            await t.js("async()=>{ await tap('[data-act=\"plano\"]'); setv('#fObjetivo','mais viva'); dispatchEvent(new Event('pagehide')); }"); await t.abre(); await t.js(PREPARA); a = await t.js("document.querySelector('#app h1').innerText + ' ' + document.querySelector('#fObjetivo').value"); await t.js("async()=>{ await tap('.cab [data-act=\"home\"]'); await w(300); }"); st = await t.store(); t.ok('recarregar no meio volta à mesma prova, com o que se escreveu', a == 'Prova marcada mais viva' and st['planos'][0]['d']['objetivo'] == 'mais viva' and len(st['planos']) == 1, [a, st['planos'][0]['d']['objetivo']])
            # mudar o dia, sem sair do lugar
            await t.js("tap('[data-act=\"plano\"]')"); await t.js("tap('[data-act=\"marcar\"]')"); l = [x['dia'] for x in await t.js(DIAS) if x['on']]; await t.js("async()=>{ await tap('.dias [data-dia=\"2026-12-31\"]'); await tap('#btnMarcar'); await w(400); }"); a = await t.js("document.querySelector('#app .cab').innerText.replace(/\\xa0/g,' ')"); st = await t.store(); t.ok('mudar o dia: o atual vem marcado, e a tela continua a mesma', l == ['2026-12-29'] and 'quinta, 31 dez' in a.lower() and st['planos'][0]['dia'] == '2026-12-31' and len(st['planos']) == 1, [l, a])
            # desmarcar, com volta
            await t.js("async()=>{ await tap('[data-act=\"desmarcar\"]'); await w(300); }"); n = len((await t.store()).get('planos') or []); i = await t.js(INICIO); await t.js("async()=>{ await tap('#btnDesfazer'); await w(400); }"); st = await t.store(); t.ok('desmarcar tira da lista, e "Desfazer" devolve', n == 0 and not i['marcadas'] and len(st['planos']) == 1 and st['planos'][0]['dia'] == '2026-12-31', [n, i, st.get('planos')])
            # no dia: seis toques, sem escrever nada
            await abre(t, DIA(2026, 12, 31)); i = await t.js(INICIO); n = await t.js("async()=>{ let n=0; const tq=async e=>{ n++; await tap(e); }; await tq('#btnPlano'); for(const c of [...document.querySelectorAll('[data-bench]')]){ n++; c.click(); await w(20); } await tq('#btnTravar'); return n; }"); st = await t.store(); s = (st['sessoes'] or [{}])[0]
            t.ok('no dia, do início à mesa em seis toques e nenhum campo', n == 6 and len(st['sessoes']) == 1 and s['par']['A']['ocr'] == 'OCR 371' and s['par']['objetivo'] == 'mais viva' and s['par'].get('previsto') == {'docura': 'mais'}, [n, s.get('par')]); t.ok('travada, sai da lista, e a sessão guarda de onde veio', not st.get('planos') and (s.get('marcada') or {}).get('dia') == '2026-12-31', [st.get('planos'), s.get('marcada')])
            t.ok('o tempo de bancada conta do plano travado, não do dia em que se marcou', abs(s['criadaEm'] / 1000 - hora(DIA(2026, 12, 31)).timestamp()) < 5, s['criadaEm']); t.ok('console sem erros', not t.erros, t.erros); saida = t.saida
        # só leitura: outra janela gravou
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js(PREENCHE, {}); await t.js("()=>{ localStorage.setItem('triangulo_ocr_v3', JSON.stringify({schema:3,sessoes:[],x:1})); }"); await t.js("async()=>{ await tap('[data-act=\"marcar\"]'); await w(60); const b=document.querySelector('.dias [data-dia=\"2026-12-30\"]'); if(b){ await tap(b); await tap('#btnMarcar'); await w(300); } }"); a = await t.js("document.body.innerText"); st = await t.store()
            t.ok('em só leitura não se finge que marcou: a configuração fica na tela', 'planos' not in st and await t.js("document.querySelector('#fA') && document.querySelector('#fA').value") == 'OCR 371', [list(st), a[:200]]); t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

    async def copia():
        poe = "async txt=>{ if (!document.querySelector('#fileRestaurar')) await tap('[data-act=\"historico\"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([txt],'b.json',{type:'application/json'})); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(400); }"
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js(PREENCHE, {}); await t.js(MARCA, '2026-12-29'); await t.js("tap('[data-act=\"historico\"]')"); t.ok('só com provas marcadas já há o que levar para outro aparelho', await t.js("!!document.querySelector('#btnBackup')"))
            async with t.pg.expect_download() as d: await t.js("()=>document.querySelector('#btnBackup').click()")
            txt = pathlib.Path(await (await d.value).path()).read_text(encoding='utf-8'); bk = json.loads(txt); t.ok('o backup leva as provas marcadas', len(bk.get('planos') or []) == 1, list(bk)); erros = list(t.erros); saida = t.saida
        async with Tela(nav, url, 768, 1024) as t:
            await abre(t, DIA(2026, 12, 27)); await t.js(poe, txt); a = await t.js(CAIXA); t.ok('em outro aparelho, a prévia diz que elas entram', re.search(r'Provas marcadas \(entram\)\s+1', a), a); await t.js("async()=>{ await tap('#restOk'); await w(400); await tap('.cab [data-act=\"home\"]'); }"); i = await t.js(INICIO); t.ok('e entram', len(i['marcadas']) == 1 and 'em 2 dias' in i['marcadas'][0], i); await t.js(poe, txt); a = await t.js(CAIXA); t.ok('restaurar de novo não repete', 'Nada a restaurar' in a, a); await t.js("tap('.modal .actions button')")
            # provada, o backup antigo não a traz de volta
            await abre(t, DIA(2026, 12, 29)); await t.js("async()=>{ document.querySelector('#topbar [data-act=\"home\"]').click(); await w(300); await tap('#btnPlano'); document.querySelectorAll('[data-bench]').forEach(c=>c.click()); await tap('#btnTravar'); await w(200); document.querySelector('#topbar [data-act=\"home\"]').click(); await w(300); }"); await t.js(poe, txt); a = await t.js(CAIXA); t.ok('a prova já feita não volta à lista por um backup antigo', 'Provas marcadas' not in a, a); await t.js("tap('.modal .actions button')")
            # o que não se lê fica de fora, e o resto entra. Tudo aqui é inventado para o teste
            bom = bk['planos'][0]; x = lambda **k: {**json.loads(json.dumps(bom)), 'id': 'x%d' % len(ruins), **k}; ruins = []
            for k in (dict(dia='29/12/2026'), dict(dia='2026-13-45'), dict(d=None), dict(d=[]), dict(id=7)): ruins.append(x(**k))
            torto = json.loads(json.dumps(bom)); torto.update(id='torto', dia='2027-01-05'); torto['d'].update(A='<img src=x onerror=window.furo=1>', avaliadores='Ana', preparo=None, torra={'A': 3}, previsto=[1], alvo={'eixo': 'constructor'}, modo='<b>', mod=8, n='muitas', repete='x', bench=[1, 1, 1, 1], estranho={'a': 1})
            await t.js(poe, json.dumps({'schema': 3, 'sessoes': [], 'planos': ruins + [torto, 'x', None]})); a = await t.js(CAIXA); t.ok('plano sem dia ou sem conteúdo fica de fora; o que se aproveita entra', re.search(r'Provas marcadas \(entram\)\s+1', a) and re.search(r'legíve(l|is)', a), a); await t.js("async()=>{ await tap('#restOk'); await w(400); document.querySelector('#topbar [data-act=\"home\"]').click(); await w(300); }")
            i = await t.js(INICIO); await t.js("async()=>{ await tap([...document.querySelectorAll('[data-act=\"plano\"]')].pop()); await dobras(); await w(200); }"); r = await t.js("()=>({ h1:document.querySelector('#app h1').textContent, A:document.querySelector('#fA').value, furo:window.furo, falta:document.querySelector('#setupFalta').textContent, marcados:document.querySelectorAll('[data-bench]:checked').length })"); t.ok('aberto, o texto estranho é só texto, e a configuração funciona', r['h1'] == 'Prova marcada' and '<img' in r['A'] and not r['furo'] and r['marcados'] == 0, [r, i]); t.ok('console sem erros', not t.erros and not erros, [t.erros, erros]); saida += t.saida
        # uma versão antiga do app aberta no mesmo aparelho não apaga as provas marcadas
        antiga = sorted(p.name for p in (pathlib.Path(__file__).resolve().parent.parent / 'versoes').glob('index_v2-34_*.html'))[0]
        async with Tela(nav, url, 390, 844) as t:
            await abre(t, DIA(2026, 12, 26)); await t.js(PREENCHE, {}); await t.js(MARCA, '2026-12-29'); era = (await t.store())['planos']; await t.abre('/versoes/' + antiga); await t.js(PREPARA); await t.js("async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await w(500); }"); st = await t.store(); t.ok('uma versão antiga aberta no aparelho grava as sessões dela e guarda as provas marcadas', len(st['sessoes']) == 1 and st.get('planos') == era, list(st)); await t.abre(); i = await t.js("()=>{ document.querySelector('#topbar [data-act=\"home\"]').click(); }"); await t.js('w(300)'); i = await t.js(INICIO); t.ok('de volta a esta, elas estão no lugar', len(i['marcadas']) == 1, i); t.ok('console sem erros', not t.erros, t.erros); return saida + t.saida

    async def parte(f):   # uma parte que para no meio não esconde o que as outras acharam
        try: return await f()
        except Exception as e: return ['FALHA  %s: %s' % (f.__name__, ' '.join(str(e).split())[:400])]
    return sum(await asyncio.gather(*map(parte, (leitura, coluna, marcar, dia, abrir, copia))), [])

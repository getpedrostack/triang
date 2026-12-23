"""O que muda de um aparelho para outro: o iPhone, onde o navegador pode apagar os dados de um site sem uso, e o "voltar" do Android.

aparelho: no iPhone, o início diz quantas sessões estão sem backup e cala quando não há nenhuma; instalar avisa que o app abre vazio e leva o backup junto; o Histórico
só insiste quando algo mudou desde o último backup; com o app instalado lá, onde baixar abre uma tela sem volta, backup e exportações saem pela folha de compartilhar; o "voltar" fecha a janela aberta, uma vez só, sem mexer no resto; e fechar uma janela devolve a pessoa ao mesmo
lugar da página também no Safari, onde o toque não põe o foco no botão, e o anel de foco só aparece para quem usa teclado.
O iPhone é imitado pelo que o navegador diz de si, e a folha de compartilhar, por uma que anota o que recebeu; a regra dos 7 dias e a tela sem volta são de lá e não se medem aqui.
"""
import asyncio, json, time
from toques import PREPARA

IPHONE = "Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1'});"
IPAD = "Object.defineProperty(navigator,'platform',{get:()=>'MacIntel'}); Object.defineProperty(navigator,'maxTouchPoints',{get:()=>5});"
INSTALADO = "Object.defineProperty(navigator,'standalone',{get:()=>true});"
DIA, CHAVE = 864e5, 'triangulo_ocr_v3'
# a folha de compartilhar do aparelho, imitada: anota nome, tipo, conteúdo e se veio de um toque (sem toque o navegador recusa), e responde como o teste pedir
FOLHA = """(()=>{ window.folha={ faz:'', foi:[] }; Object.defineProperty(navigator,'canShare',{configurable:true,value:d=>folha.faz!=='sem arquivos'&&!!(d&&d.files&&d.files.length)});
  Object.defineProperty(navigator,'share',{configurable:true,value:async d=>{ const f=d.files[0], toque=navigator.userActivation.isActive; folha.foi.push([f.name,f.type,await f.text(),toque]); if(folha.faz) throw new DOMException('',folha.faz); }}); })();"""
# o aviso do início: o que diz, se cabe na primeira tela e se a ação principal continua à vista
AVISO = """()=>{ const e=document.querySelector('#avisoDados'), b=document.querySelector('#btnNova').getBoundingClientRect(); if(!e) return null; const r=e.getBoundingClientRect();
  return { diz:e.textContent.replace(/\\s+/g,' '), botoes:[...e.querySelectorAll('button')].map(x=>x.textContent.trim()), alvo:Math.min(...[...e.querySelectorAll('button')].map(x=>Math.round(x.getBoundingClientRect().height))), acao:b.top>=0&&b.bottom<=innerHeight, comeca:r.top<innerHeight-60, inteiro:r.bottom<=innerHeight }; }"""
# o que se vê na barra de cima, e o que está a menos de 8 px do vizinho na mesma linha
BARRA = """()=>{ const q=s=>document.querySelector(s), L=[], txt=e=>{ const g=document.createRange(); g.selectNodeContents(e); return [...g.getClientRects()]; }, poe=(n,e,r)=>{ if(e&&e.checkVisibility()) r.filter(x=>x.width>1).forEach(x=>L.push([n,x])); };
  poe('símbolo',q('.brand svg'),[q('.brand svg').getBoundingClientRect()]); poe('nome',q('.brand > span + span'),txt(q('.brand > span + span'))); poe('Instalar',q('#installBtn'),txt(q('#installBtn'))); poe('ajuda',q('#helpBtn svg'),[q('#helpBtn svg').getBoundingClientRect()]); document.querySelectorAll('.stages li').forEach(e=>poe('etapas',e,txt(e)));
  const ruins=[]; L.forEach(([a,x],i)=>L.slice(i+1).forEach(([b,y])=>{ if(a===b||Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top)<3) return; const v=Math.round(Math.max(x.left,y.left)-Math.min(x.right,y.right)); if(v<8) ruins.push(a+' × '+b+' '+v+' px'); })); return { ruins:[...new Set(ruins)], instalar:q('#installBtn').checkVisibility() }; }"""
HIST = "()=>{ const e=document.querySelector('#histBackup'); return [e.matches('.note.warn'), e.textContent.replace(/\\s+/g,' ')]; }"   # v2.28: quando insiste, diz o mesmo que o aviso do início ("1 sessão sem backup") e a data do último
# conta as vigias do "voltar" que estão de pé, e deixa a tecla Esc chegar só ao navegador, que a trata como o "voltar" do Android
VIGIAS = """(()=>{ const O=window.CloseWatcher; window.vivas=0; window.CloseWatcher=class extends O{ constructor(o){ super(o); this.viva=true; window.vivas++; this.addEventListener('close',()=>this.cai()); } cai(){ if(this.viva){ this.viva=false; window.vivas--; } } destroy(){ this.cai(); super.destroy(); } };
  window.addEventListener('keydown',e=>{ if(window.voltando&&e.key==='Escape') e.stopImmediatePropagation(); },true); })()"""

# abre uma janela do meio da página sem que o foco vá para o botão, e a fecha: [abriu, onde a página estava, onde ficou, o foco está em quem abriu]
JANELA = """async ([s,arq])=>{ const acha=()=>[...document.querySelectorAll(s)].filter(e=>arq||e.checkVisibility()).pop(), e=acha(); if(!e) return [false,0,0,'sem o botão']; document.querySelector('#app h1').focus({preventScroll:true});
  const v=arq?e.closest('label')||e.parentElement:e, resta=document.documentElement.scrollHeight-innerHeight; scrollTo(0,e.closest('#topbar')?resta/2:Math.max(60,scrollY+v.getBoundingClientRect().top-160)); await w(80); const y=Math.round(scrollY);
  if(arq){ e.addEventListener('click',q=>q.preventDefault(),{once:true}); e.click(); const d=new DataTransfer(); d.items.add(new File([arq],'OCR 999.alog')); e.files=d.files; e.dispatchEvent(new Event('change',{bubbles:true})); } else e.click();
  for(let i=0;i<40&&!document.querySelector('.modal');i++) await w(25); const m=document.querySelector('.modal'); if(m){ await w(60); m.click(); } await w(80); const f=document.activeElement; return [!!m,y,Math.round(scrollY),f===acha()?'':f.id||f.tagName]; }"""


async def aparelho(nav, url, Tela, sessoes, so=''):
    async def abre(t, quem='', ub=None, mudou=(), n=2):
        """n sessões prontas, a última cópia baixada há ub dias, e as de mudou mexidas ontem; as outras, há 60 dias"""
        agora = time.time() * 1000; s = json.loads(sessoes); s['sessoes'] = s['sessoes'][:n]
        for i, x in enumerate(s['sessoes']): x['criadaEm'] = agora - 70 * DIA; x['atualizadaEm'] = agora - (1 if i in mudou else 60) * DIA
        if ub is not None: s['ultimoBackupEm'] = agora - ub * DIA
        if quem: await t.ctx.add_init_script(quem)
        if n: await t.guarda(json.dumps(s))
        await t.abre(); return s

    async def iphone(l, a, fonte=None):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' com letra a 200 %' if fonte else ''); await abre(t, IPHONE); m = await t.js(AVISO)
            t.ok(onde + 'no iPhone, o início diz quantas sessões estão sem backup e por que isso importa', m and m['diz'].startswith('2 sessões sem backup') and 'iPhone' in m['diz'] and '7 dias' in m['diz'] and m['botoes'] == ['Baixar backup', 'Instalar'] and m['alvo'] >= 52, m)
            t.ok(onde + 'sem tirar a ação principal da primeira tela', m and m['acao'] and (m['inteiro'] if a > 800 and not fonte else True), m); t.ok('console sem erros', not t.erros, t.erros)
            if fonte or a < 800: return t.saida
            async with t.pg.expect_download() as d: await t.js("tap('#avisoDados [data-act=\"exportar-tudo\"]')")
            s = json.loads(open(await (await d.value).path(), encoding='utf-8').read()); await t.js('w(600)'); m = [await t.js(AVISO), await t.js("document.activeElement!==document.body"), bool((await t.store()).get('ultimoBackupEm'))]
            t.ok('baixou: o arquivo leva as duas, o aviso sai e o foco não se perde', len(s['sessoes']) == 2 and m == [None, True, True], [len(s['sessoes']), m])
            await t.js("""(async()=>{ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); const f=document.querySelector('[data-bind="proximo.criterio"]'); f.value+=' com clareza'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(500); await tap('#btnHome'); })()"""); m = await t.js(AVISO)
            t.ok('mexeu numa sessão: ela volta a contar', m and m['diz'].startswith('1 sessão sem backup'), m)
            # instalar: o app instalado guarda à parte e abre vazio. Quem não sabe disso acha que perdeu tudo
            PASSOS = "()=>{ const m=document.querySelector('.modal'); return m?[m.querySelector('h2').textContent, m.querySelector('p').textContent.replace(/\\s+/g,' '), [...m.querySelectorAll('li')].map(x=>x.textContent.replace(/\\s+/g,' ').trim())]:null; }"
            await t.js("tap('#avisoDados [data-act=\"instalar-ios\"]')"); m = await t.js(PASSOS); t.ok('instalar com sessões aqui: diz que o app abre vazio, e o backup vai junto, do começo ao fim', m and 'vazio' in m[1] and len(m[2]) == 3 and 'Baixe o backup' in m[2][0] and 'Tela de Início' in m[2][1] and 'Restaurar backup' in m[2][2], m)
            async with t.pg.expect_download(): await t.js("tap('.modal [data-act=\"exportar-tudo\"]')")
            m = [await t.js("!!document.activeElement.closest('.modal')"), await t.js(AVISO)]; await t.js("tap('.modal .actions:last-child button')"); m.append(await t.js("document.activeElement!==document.body&&!document.querySelector('.modal')")); t.ok('o backup sai dali mesmo, sem fechar os passos nem tirar o foco da janela, e depois ele volta à tela', m == [True, None, True], m)
            t.ok('console sem erros', not t.erros, t.erros)
        async with Tela(nav, url, l, a) as u:
            await abre(u, IPHONE, n=0); await u.js("tap('#installBtn')"); m = await u.js(PASSOS); u.ok('sem sessões, não há aviso, e instalar são três passos, sem falar de backup', m and await u.js(AVISO) is None and len(m[2]) == 3 and 'backup' not in ' '.join(m[2] + [m[1]]).lower(), m); u.ok('console sem erros', not u.erros, u.erros)
        return t.saida + u.saida

    async def barra():
        """com "Instalar" na barra, nada encosta em nada: a medida é do texto e do desenho, porque com a letra grande o texto sai da caixa do botão"""
        async def um(l, a, f):
            async with Tela(nav, url, l, a) as t:
                t.fonte = f; await t.ctx.add_init_script(IPAD if l > 600 else IPHONE); await t.abre(); r = [await t.js(BARRA)]; await t.js("tap('[data-act=\"nova\"]')"); r.append(await t.js(BARRA)); return ['%d px, letra %d: %s' % (l, f or 16, x) for m in r for x in m['ruins']] + ([] if r[0]['instalar'] else ['%d px, letra %d: sem Instalar' % (l, f or 16)]) + t.erros
        r = await asyncio.gather(*[um(l, a, f) for l, a in ((320, 568), (360, 640), (390, 844), (430, 932), (768, 1024)) for f in (None, 20, 24, 32)]); n = len(r); r = [x for y in r for x in y]
        return [('ok     ' if n == 20 and not r else 'FALHA  ') + 'na barra, "Instalar" não encosta no nome, nas etapas nem na ajuda, da letra normal à dobrada' + (' · ' + ' | '.join(r)[:700] if r else '')]

    async def calado():
        """o aviso não disputa com o que importa mais: retomar a prova que está no meio, ou o aviso de que esta tela parou de gravar"""
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script(IPHONE); await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnHome'); })()"); m = [await t.js(AVISO), await t.js("!!document.querySelector('#btnRetomar')")]
            t.ok('com uma prova no meio e mais nada: só "Retomar"', m == [None, True], m)
        async with Tela(nav, url, 390, 844) as u:
            await abre(u, IPHONE); m = [bool(await u.js(AVISO))]; await u.js("""k=>{ const o=JSON.parse(localStorage.getItem(k)); o.ultimoBackupEm=1; localStorage.setItem(k, JSON.stringify(o)); }""", CHAVE)
            await u.js("(async()=>{ await tap('[data-act=\"historico\"]'); await tap('[data-act=\"abrir\"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); const f=document.querySelector('[data-bind=\"proximo.criterio\"]'); f.value+=' x'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(500); await tap('#btnHome'); })()"); m += [await u.js("!!document.querySelector('#syncBanner')"), await u.js(AVISO)]
            u.ok('e quando esta tela parou de gravar, vale o aviso de cima', m == [True, True, None], m); u.ok('console sem erros', not t.erros + u.erros, t.erros + u.erros)
        return t.saida + u.saida

    async def instalado():
        """iPhone e iPad com o app instalado: baixar abre uma tela que só fecha encerrando o app (bugs.webkit.org/290847). O arquivo sai pela folha de compartilhar, e o backup só conta quando ele foi mesmo"""
        async def folha(nome, quem, l, a):
            async with Tela(nav, url, l, a) as t:
                baixou = []; t.pg.on('download', lambda d: baixou.append(d.suggested_filename)); await abre(t, quem + INSTALADO + FOLHA); await t.js("tap('[data-act=\"historico\"]')")
                async def toca(s, faz=''):
                    """toque de verdade, com a folha respondendo assim: [o que ela recebeu, o que foi baixado]"""
                    await t.js("f=>{ folha.faz=f; folha.foi=[]; }", faz); baixou.clear(); await t.js("w(760)"); await t.pg.click(s); await t.js("w(300)"); return [await t.js("folha.foi"), list(baixou)]
                feito = lambda: t.js("w(500).then(()=>!!JSON.parse(localStorage.getItem('%s')).ultimoBackupEm)" % CHAVE)
                (f, b), m = await toca('#btnBackup', 'AbortError'), await t.js(HIST); t.ok(nome + ' instalado: o backup abre a folha de compartilhar, no próprio toque, e nada é baixado', len(f) == 1 and f[0][3] and not b, [[x[:2] + x[3:] for x in f], b])
                t.ok(nome + ' instalado: quem desiste na folha não fez backup, e o app continua a dizer isso', not await feito() and 'Nenhum backup' in m[1], m); f, b = await toca('#btnBackup', 'InvalidStateError'); t.ok(nome + ' instalado: com a folha já aberta, outro toque não faz nada', not b and not await feito(), b)
                f, b = await toca('#btnBackup'); j = json.loads(f[0][2]) if f else {}; m = await t.js(HIST); t.ok(nome + ' instalado: o arquivo leva todas as sessões, com nome e tipo de backup, e só então o backup conta', len(f) == 1 and f[0][0].startswith('triangulo_ocr_backup_') and f[0][0].endswith('.json') and f[0][1] == 'application/json' and len(j.get('sessoes', [])) == 2 and not b and await feito() and 'Nada mudou' in m[1], [[x[:2] for x in f], b, m])
                f, b = await toca('#btnExportCaderno'); L = [[x[0].split('_')[0], x[0].split('.')[-1], x[1], len(x[2]) > 200] for x in f] + b; await t.js("tap('[data-act=\"abrir\"]')")
                for s in ('#expCsv', '#expJson', '#expMd'): f, b = await toca(s); L += [[x[0].split('_')[0], x[0].split('.')[-1], x[1], len(x[2]) > 200] for x in f] + b
                t.ok(nome + ' instalado: as quatro exportações também saem por ali', L == [['historico', 'csv', 'text/csv', True], ['triangulo', 'csv', 'text/csv', True], ['triangulo', 'json', 'application/json', True], ['triangulo', 'md', 'text/markdown', True]], L)
                L = [await toca('#expJson', x) for x in ('NotAllowedError', 'sem arquivos')]; t.ok(nome + ' instalado: se a folha recusa o arquivo, ou o aparelho não a tem, resta baixar', [[len(f), len(b)] for f, b in L] == [[1, 1], [0, 1]], [[len(f), b] for f, b in L]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
        async def baixa(nome, quem):
            async with Tela(nav, url, 390, 844) as t:
                await abre(t, quem + FOLHA); await t.js("tap('[data-act=\"historico\"]')")
                async with t.pg.expect_download() as d: await t.pg.click('#btnBackup')
                t.ok(nome + ': baixa, como sempre', (await d.value).suggested_filename.startswith('triangulo_ocr_backup_') and await t.js("folha.foi.length") == 0); t.ok('console sem erros', not t.erros, t.erros); return t.saida
        return sum(await asyncio.gather(folha('iPhone', IPHONE, 390, 844), folha('iPad', IPAD, 820, 1180), baixa('iPhone, no navegador', IPHONE), baixa('Android ou computador com o app instalado', "const mm=window.matchMedia.bind(window); window.matchMedia=q=>/standalone/.test(q)?{matches:true,addEventListener(){}}:mm(q);")), [])

    async def outros():
        """o mesmo histórico em quem não corre esse risco"""
        saida = []
        for nome, quem, l, a, aviso, instalar in (('iPad, que se diz Mac', IPAD, 820, 1180, True, True), ('iPhone com o app instalado', IPHONE + INSTALADO, 390, 844, False, False), ('Android e computador', '', 390, 844, False, None)):
            async with Tela(nav, url, l, a) as t:
                await abre(t, quem); m = await t.js(AVISO); b = await t.js("document.querySelector('#installBtn').checkVisibility()"); t.ok(nome + (': avisa, com o nome do aparelho' if aviso else ': nenhum aviso no início'), (bool(m) and 'iPad' in m['diz'] and m['acao'] if aviso else m is None) and instalar in (None, b), [m, b]); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
        return saida

    async def historico():
        """o aviso do Histórico só insiste quando há o que perder"""
        saida = []
        for nome, quem, ub, mudou, insiste, diz in (('nunca baixou', '', None, (0,), True, 'Nenhum backup baixado neste aparelho ainda.'), ('há 20 dias, e nada mudou', '', 20, (), False, 'Nada mudou desde então.'), ('há 20 dias, e uma sessão mudou', '', 20, (1,), True, '1 sessão sem backup. Último backup:'),
                                                   ('há 3 dias, e duas mudaram', '', 3, (0, 1), False, '2 sessões mudaram desde então.'), ('no iPhone, há 3 dias, e uma mudou', IPHONE, 3, (0,), True, '7 dias')):
            async with Tela(nav, url, 390, 844) as t: await abre(t, quem, ub, mudou); await t.js("tap('[data-act=\"historico\"]')"); m = await t.js(HIST); t.ok('backup ' + nome + (': insiste' if insiste else ': só informa'), m[0] == insiste and diz in m[1], m); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
        return saida

    async def restaura():
        """quem acabou de restaurar tem o arquivo na mão: não se pede outro"""
        saida = []
        for nome, n, espera in (('num aparelho vazio', 0, [False, 'hoje']), ('com outra sessão que o arquivo não tem', 1, [True, 'Nenhum backup'])):
            async with Tela(nav, url, 390, 844) as t:
                s = await abre(t, '', n=n); arq = json.loads(sessoes); arq['sessoes'] = arq['sessoes'][1:3]; await t.js("tap('[data-act=\"historico\"]')")
                await t.pg.set_input_files('#fileRestaurar', files=[{'name': 'backup.json', 'mimeType': 'application/json', 'buffer': json.dumps(arq).encode('utf-8')}]); await t.pg.wait_for_selector('#restOk'); await t.js("tap('#restOk')"); m = await t.js(HIST)
                t.ok('restaurar ' + nome, m[0] == espera[0] and espera[1] in m[1] and len((await t.store())['sessoes']) == n + 2, m); t.ok('console sem erros', not t.erros, t.erros); saida += t.saida
        return saida

    async def voltar():
        """o "voltar" do Android fecha a janela aberta, como o Esc; sem janela, não é do app"""
        async with Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script(VIGIAS); await t.abre(); await t.js(PREPARA); k = t.pg.keyboard; est = lambda: t.js("()=>[!!document.querySelector('.modal'), window.vivas]"); h1 = lambda: t.js("document.querySelector('#app h1').textContent")
            async def volta(): await t.js('()=>{ window.voltando=1; }'); await k.press('Escape'); await t.js('w(80)'); await t.js('()=>{ window.voltando=0; }')
            t.ok('sem janela, o "voltar" é do aparelho', await est() == [False, 0], await est()); await t.pg.click('#helpBtn'); a = await est(); await volta(); b = await est(); t.ok('com a janela aberta, ele a fecha, e o foco volta ao botão', [a, b] == [[True, 1], [False, 0]] and await t.js("document.activeElement.id") == 'helpBtn', [a, b])
            for fecha in ("tap('.modal .actions:last-child button')", "document.querySelector('.modal').click()"): await t.js("tap('#helpBtn')"); await t.js(fecha)
            await t.js("tap('#helpBtn')"); await k.press('Escape'); a = await est(); h = await h1(); await volta(); t.ok('fechou pelo botão, pelo fundo ou pelo Esc: não sobra vigia, e o "voltar" não faz nada no app', a == [False, 0] and await est() == [False, 0] and await h1() == h, [a, await est()])
            # uma janela no lugar da outra: um "voltar" só
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnHome'); })()"); a = await est(); await volta(); t.ok('na configuração, "Descartar?" se fecha sem descartar', a == [True, 1] and await est() == [False, 0] and await t.js("!!document.querySelector('#btnTravar')"), [a, await est()])
            # com a janela de termos: fecha, e a ficha mostra o que foi anotado (fora do campo, onde o Esc desta imitação limparia o texto; o "voltar" do aparelho não passa por ele)
            await t.js("(async()=>{ await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); await tap('#btnTermo1'); setv('#lexBusca','mel'); await tap(escolheTermo('Mel')); document.querySelector('#lexFechar').focus(); })()"); await volta(); t.ok('na janela de termos, fecha e fica o que foi anotado', await est() == [False, 0] and await t.js("document.querySelectorAll('.posicoes > div')[1].querySelectorAll('.chip').length") == 1, await est())
            await t.js("(async()=>{ await tap('#helpBtn'); document.querySelector('#modalRoot').innerHTML=''; await tap('#helpBtn'); })()"); a = await est(); await volta(); t.ok('uma janela aberta no lugar de outra fecha com um "voltar" só', a == [True, 1] and await est() == [False, 0], [a, await est()]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    SEM_FOCO = "()=>addEventListener('mousedown',e=>e.preventDefault(),true)"
    async def anel(tela, chega, q):
        """toque de verdade onde o navegador não põe o foco no botão, como no Safari: o app põe o foco no último que foi tocado, sem anel, que é de quem usa teclado"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js(chega); await t.js(SEM_FOCO); L = []
            foco = "()=>{ const f=document.activeElement; return [JSON.stringify(f.dataset)===alvo, getComputedStyle(f).outlineStyle!=='none']; }"
            for _ in range(2):
                await t.js("w(800)"); x = await t.js("s=>{ const e=[...document.querySelectorAll(s)].filter(e=>e.checkVisibility())[0]; e.scrollIntoView({block:'center'}); const r=e.getBoundingClientRect(); window.alvo=JSON.stringify(e.dataset); return [r.left+r.width/2, r.top+r.height/2]; }", q)
                await t.pg.touchscreen.tap(*x); await t.js("w(200)"); L.append(await t.js(foco))
            await t.js("w(800)"); await t.pg.keyboard.press('Enter'); await t.js("w(200)"); L.append(await t.js(foco))
            t.ok('%s: dois toques seguidos, e o foco acompanha o último botão, sem anel; com o teclado o anel aparece' % tela, L == [[True, False], [True, False], [True, True]], L); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def anel_janela():
        """o mesmo ao abrir e ao fechar uma janela"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(SEM_FOCO); L = []
            async def ve(): await t.js("w(900)"); L.append(await t.js("()=>{ const f=document.activeElement; return [f.closest('.modal')?'janela':f.id, getComputedStyle(f).outlineStyle!=='none']; }"))
            async def toca(q): await t.pg.touchscreen.tap(*await t.js("s=>{ const r=document.querySelector(s).getBoundingClientRect(); return [r.left+r.width/2, r.top+r.height/2]; }", q)); await ve()
            await t.js("w(800)"); await toca('#helpBtn'); await toca('.modal .actions .btn, .modal .actions-2 .btn')
            for k in ('Enter', 'Escape'): await t.pg.keyboard.press(k); await ve()
            t.ok('janela aberta e fechada com o dedo: nenhum anel; com o teclado, anel na janela e em quem a abriu', L == [['janela', False], ['helpBtn', False], ['janela', True], ['helpBtn', True]], L); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def safari():
        """o Safari não põe o foco no botão tocado, de propósito (developer.mozilla.org, <button>, "Clicking and focus"); o clique por script também não: a janela guarda quem foi tocado, e a ficha também"""
        async with Tela(nav, url, 360, 640) as t:
            await t.abre(); await t.js(PREPARA); L = []
            async def janela(tela, *quem):
                for q in quem: L.append([tela, q[0]] + await t.js(JANELA, list(q) + [''] * (2 - len(q))))
            await t.js("(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); document.querySelectorAll('#app details').forEach(d=>d.open=true); })()"); await janela('configuração', ['#helpBtn'], ['#btnHome'], ['[data-alogfile="B"]', 'isto não é um .alog'])
            await t.js("(async()=>{ await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); })()"); await janela('ficha', ['#btnTermo1'], ['#btnTermo0'], ['#helpBtn']); await t.js("tap(prox())")
            m = await t.js("async()=>{ const b=[...document.querySelectorAll('[data-sinal][data-pos=\"1\"]')].filter(e=>e.checkVisibility())[1], k=b.dataset.sinal; document.querySelector('#app h1').focus({preventScroll:true}); scrollTo(0,scrollY+b.getBoundingClientRect().top-200); await w(60); const y=scrollY; b.click(); await w(60); const f=document.activeElement; return [f.dataset.sinal===k&&f.dataset.pos==='1', Math.round(y), Math.round(scrollY)]; }")
            t.ok('na ficha, marcar um sinal deixa o foco no botão tocado, e a página parada', m[0] and m[1] == m[2] > 0, m)
            await t.js("()=>document.querySelector('[data-sinaloutro=\"1\"]').focus()"); await t.pg.keyboard.type('giz'); await t.pg.keyboard.press('Enter'); await t.js("w(100)")
            m = await t.js("()=>{ const f=document.activeElement; return [f.dataset.sinaloutro, f.value, [...document.querySelectorAll('.sigitem')].some(e=>e.textContent.includes('giz'))]; }"); t.ok('Enter em "outro sinal" anota e continua no campo, para o próximo', m == ['1', '', True], m)
        async with Tela(nav, url, 360, 640) as u:
            await u.abre(); await u.js(PREPARA); await u.roda('cenario_ab_prev.js'); await u.js("document.querySelectorAll('#app details').forEach(d=>d.open=true)")
            for q in ('#btnApagar', '#helpBtn', '[data-act="alog-remover"]'): L.append(['relatório', q] + await u.js(JANELA, [q, '']))
        ruins = [x for x in L if not x[2] or not x[3] or abs(x[3] - x[4]) > 1 or x[5]]; t.ok('fechar uma janela devolve a página ao mesmo lugar, e o foco a quem a abriu, mesmo onde o toque não põe o foco no botão', len(L) == 9 and not ruins, ruins); t.ok('console sem erros', not t.erros + u.erros, t.erros + u.erros); return t.saida + u.saida

    if so: return await {'instalado': instalado}[so]()
    return sum(await asyncio.gather(anel('configuração', "tap('[data-act=\"nova\"]')", '#app [aria-pressed="false"]'),
        anel('ficha', "(async()=>{ await nova(/^Embaralhar/,/^Comparação cega/,[]); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); await tap(prox()); await tap(prox()); await tap(prox()); })()", '[data-sinal][data-pos="1"][aria-pressed="false"]'), anel_janela(), safari(), iphone(390, 844), iphone(360, 640), iphone(390, 844, 32), barra(), calado(), outros(), historico(), restaura(), voltar()), [])

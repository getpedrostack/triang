"""Anotar um termo na ficha: achar no léxico, procurar por família ou escrever o próprio, com o teclado do celular aberto.

termos: o termo certo vem primeiro; o que se busca aparece acima do teclado, e o campo não anda enquanto se escreve; palavra fora do léxico entra ali mesmo;
cada xícara tem o seu botão; fase e intensidade são do termo anotado, não do próximo; anotar por engano se desfaz no mesmo botão; só com o teclado; e no relatório "mel" e "Mel" são um termo só.
"""
import asyncio
from toques import PREPARA, arrasta

PASSO3 = "(async()=>{ await passo1(); await tap(prox()); await tap(prox()); await w(300); })()"
# o que se vê acima da altura dada (o teclado cobre o resto), já descontado o botão de fechar quando ele está à vista
VE = """alt=>{ const q=s=>document.querySelector(s), r=e=>e.getBoundingClientRect(), cx=r(q('.modal .box')), pe=r(q('#lexFechar').closest('.actions')), lim=Math.min(alt,pe.top,cx.bottom), l=q('#lexResultados'), topo=Math.max(cx.top,/auto|scroll/.test(getComputedStyle(l).overflowY)?r(l).top:0);
  const it=[...l.querySelectorAll('.lex-item')].map(e=>{ const p=[...e.querySelectorAll('b,.ctx,button')].map(r); return [Math.min(...p.map(x=>x.top)),Math.max(...p.map(x=>x.bottom))]; }), b=l.querySelector('.lex-item b');
  return { campo:Math.round(r(q('#lexBusca')).top), inteiros:it.filter(([c,f])=>c>=topo-1&&f<=lim+1).length, primeiro:b?b.textContent:'', nome:b?Math.round(r(b).bottom):9999, fechar:[Math.round(pe.top),Math.round(pe.bottom)], caixa:[Math.round(cx.top),Math.round(cx.bottom)] }; }"""
GRAVADO = """async()=>{ await w(500); return JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0].desc.fichas.slice(-1)[0].descritores.map(x=>[['E','D'][x.pos],x.termo,x.familia||'',x.fase||'',x.intensidade||'',!!x.livre]); }"""
# a tela desenhada, sem animação e com a trava do toque repetido já solta: com o computador ocupado, um tempo fixo mede a janela ainda subindo
ASSENTA = "async()=>{ await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); await w(720); }"
CHIPS = "()=>[0,1].map(p=>[...document.querySelectorAll('.posicoes > div')[p].querySelectorAll('.chip')].map(c=>c.textContent.replace(/\\s+/g,' ').trim()))"


async def termos(nav, url, Tela):
    async def busca():
        """a ordem depende do que se digitou: o termo igual vem primeiro, e letras no meio de outra palavra ("mel" em "vermelhas") não entram"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); acha = lambda q: t.js("q=>OCRLEX.searchLex(q).map(t=>t.nome)", q)
            fora = await t.js("()=>OCRLEX.TERMS.filter(t=>OCRLEX.searchLex(t.nome)[0].id!==t.id).map(t=>t.nome)"); t.ok('cada termo vem em primeiro quando se digita o nome dele', fora == [], fora)
            fora = await t.js("()=>OCRLEX.TERMS.flatMap(t=>t.sinonimos.concat(t.original).filter(s=>{ const r=OCRLEX.searchLex(s); return r[0].id!==t.id&&!r.slice(0,2).some(x=>x.id===t.id); }).map(s=>s+' → '+t.nome))"); t.ok('e pelo sinônimo ou pelo nome em inglês, entre os dois primeiros', fora == [], fora)
            m = await acha('mel'); t.ok('"mel" traz Mel e Melaço, nesta ordem, sem as frutas "vermelhas"', m[:2] == ['Mel', 'Melaço'] and not {'Cereja', 'Morango', 'Amora'} & set(m), m)
            m = await acha('maca'); t.ok('"maca" traz as maçãs primeiro, sem "fumaça"', m[:2] == ['Maçã verde', 'Maçã vermelha'] and 'Fumaça' not in m, m); m = await acha('CHÁ'); t.ok('"CHÁ" traz Chá preto, sem "borracha"', m[0] == 'Chá preto' and 'Borracha' not in m, m)
            m = await acha('noz mosc'); t.ok('hífen e espaço dão no mesmo', m == ['Noz-moscada'], m); m = await acha('frutado'); t.ok('a família inteira, em ordem alfabética', len(m) == 31 and m[0] == 'Abacaxi', m[:3])
            p = lambda q: t.js("q=>[OCRLEX.searchLex(q).length, OCRLEX.parecidos(q).map(t=>t.nome)]", q)
            for q, tem in (('cítrico', 'Limão'), ('amendoado', 'Amêndoa'), ('herbal', 'Herbáceo'), ('cremosa', 'Cremosidade'), ('berry', 'Amora'), ('acaramelado', 'Caramelo'), ('achocolatada', 'Chocolate amargo'), ('abaunilhado', 'Baunilha'), ('doce escuro', 'Melado de cana'), ('trava a boca', 'Adstringência')): r = await p(q); t.ok('"%s" não está no léxico, mas os parecidos aparecem' % q, r[0] == 0 and tem in r[1], r)
            r = [(await acha(q) or [''])[0] for q in ('encorpado', 'adocicado', 'melado')] + [(await p('acaramelado'))[1][:1]]; t.ok('como se fala na mesa: encorpado, adocicado, melado; e o parecido mais próximo vem primeiro', r == ['Corpo', 'Doce', 'Melado de cana', ['Caramelo']], r)
            for q in ('queijo', 'aguado', 'tamarindo', 'guaraná', 'xy'): r = await p(q); t.ok('"%s" não inventa parecido' % q, r == [0, []], r)
            t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def cabe(l, a, tec, minimo, fonte=None, encolhe=0):
        """com o teclado aberto: o que se busca aparece, e o campo não sai do lugar enquanto se escreve"""
        t = Tela(nav, url, l, a); t.dedo = True
        async with t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' com letra a %d %%' % (fonte / .16) if fonte else ''); await t.abre(); await t.js(PREPARA); await t.js(PASSO3)
            if a > 800 and not fonte:
                m = await t.js("()=>[0,1].map(p=>{ const e=document.querySelector('#btnTermo'+p); if(!e) return 'não há'; const r=e.getBoundingClientRect(), b=document.querySelector('.acts-fixas').getBoundingClientRect(); return r.bottom<=Math.min(innerHeight,b.top)&&r.top>=0&&r.height>=52; })"); t.ok(onde + 'dá para anotar nas duas xícaras sem rolar', m == [True, True], m)
            await t.js("tap('#btnTermo0')"); await t.js(ASSENTA); m0 = await t.js(VE, a); t.ok(onde + 'a janela abre com o cursor no campo e o "Fechar" à vista', await t.js("document.activeElement.id") == 'lexBusca' and m0['fechar'][1] <= a + 1, m0)
            await t.pg.keyboard.type('ca'); await t.js('w(100)'); m = await t.js(VE, a - tec); t.ok(onde + 'o campo não anda enquanto se escreve', m['campo'] == m0['campo'] and m['caixa'] == m0['caixa'], [m0, m])
            if minimo is not None: t.ok(onde + 'com o teclado por cima, %s' % ('%d resultado(s) ou mais inteiros' % minimo if minimo else 'o primeiro resultado aparece'), m['primeiro'] == 'Cacau' and m['inteiros'] >= minimo and m['nome'] <= a - tec, m)
            if encolhe: await t.pg.set_viewport_size({'width': l, 'height': a - tec}); await t.pg.wait_for_function('h=>innerHeight===h', arg=a - tec); await t.js(ASSENTA); M = [await t.js(VE, a - tec)]; await t.pg.keyboard.press('Backspace'); await t.pg.keyboard.type('a'); await t.js('w(100)'); M.append(await t.js(VE, a - tec)); t.ok(onde + 'e no aparelho em que a página encolhe também, ao abrir o teclado e a cada letra', all(m['inteiros'] >= encolhe and m['campo'] >= m['caixa'][0] and (m['fechar'][1] <= a - tec + 1 or a - tec < 240) for m in M), M)
            if encolhe and a - tec < 240:   # celular deitado: não cabem o campo, um resultado e o "Fechar"; ele fica no fim da lista, a uma rolagem
                m = await t.js("()=>{ const f=document.querySelector('#lexFechar'), c=f.closest('.box').getBoundingClientRect(); f.scrollIntoView({block:'nearest'}); const r=f.getBoundingClientRect(); return [c.top,r.top,r.bottom,c.bottom].map(Math.round); }"); t.ok(onde + 'e o "Fechar" está no fim da lista', m == sorted(m), m)
            t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def fluxo(l, a):
        async with Tela(nav, url, l, a) as t:
            onde = '%d×%d: ' % (l, a); await t.abre(); await t.js(PREPARA); await t.js(PASSO3); gravado = lambda: t.js(GRAVADO); chips = lambda: t.js(CHIPS)
            botao = lambda n: t.js("n=>{ const b=[...document.querySelectorAll('[data-termo]')].find(b=>b.dataset.termo===n); return b?b.textContent.trim():null; }", n); anota = lambda n: t.js("async n=>{ await tap([...document.querySelectorAll('[data-termo]')].find(b=>b.dataset.termo===n)); await w(120); }", n)
            escreve = lambda q: t.js("async q=>{ setv('#lexBusca',q); await w(120); }", q); lista = lambda: t.js("()=>[...document.querySelectorAll('#lexResultados [data-termo]')].map(b=>b.dataset.termo)"); fecha = lambda: t.js("(async()=>{ await tap('#lexFechar'); await w(150); })()")
            # cada xícara tem o seu botão, e a janela abre nela
            await t.js(ASSENTA); await t.pg.click('#btnTermo1'); await t.js('w(100)'); xic = lambda: t.js("()=>[...document.querySelectorAll('[data-lexpos]')].map(b=>b.textContent.trim()+(b.getAttribute('aria-pressed')==='true'?' *':''))"); t.ok(onde + 'a janela abre na xícara de quem a chamou', await xic() == ['Esquerda', 'Direita *'], await xic())
            await escreve('MEL'); await anota('Mel'); t.ok(onde + 'o termo do léxico entra com o nome e a família dele', await gravado() == [['D', 'Mel', 'Doce e caramelo', '', '', False]] and await botao('Mel') == 'Anotado', [await gravado(), await botao('Mel')])
            t.ok(onde + 'escrito igual a um do léxico, não se oferece como termo seu', 'MEL' not in await lista(), await lista())
            # fase e intensidade: do termo que acabou de entrar, e só dele
            for s, v in (('[data-termofase="Mel"]', 'finalização'), ('[data-termoint="Mel"]', 'forte')): await t.pg.select_option(s, v)
            await escreve('melaço'); await anota('Melaço'); t.ok(onde + 'fase e intensidade ficam no termo, sem passar para o seguinte', [x[3:5] for x in await gravado()] == [['finalização', 'forte'], ['', '']], await gravado())
            await t.js("tap('[data-lexpos=\"0\"]')"); t.ok(onde + 'na outra xícara o mesmo termo está por anotar', await xic() == ['Esquerda *', 'Direita'] and await botao('Melaço') == 'Anotar', [await xic(), await botao('Melaço')])
            # o que não está no léxico entra ali mesmo
            await escreve(' guaraná  em pó '); await anota('guaraná em pó'); t.ok(onde + 'palavra fora do léxico entra ali mesmo, como termo seu', (await gravado())[-1] == ['E', 'guaraná em pó', '', '', '', True] and await botao('guaraná em pó') == 'Anotado', [await gravado(), await lista()])
            await escreve('cítrico'); m = await lista(); t.ok(onde + 'com parecidos à vista, o seu termo vem antes deles', m[0] == 'cítrico' and 'Limão' in m, m)
            await escreve('flor'); m = await lista(); t.ok(onde + 'com termos achados, o seu continua à mão, depois deles', m[0] == 'Flor de laranjeira' and len(m) > 2 and m[-1] == 'flor', m)
            # engano: o mesmo botão desfaz, e o aviso devolve tudo
            await t.js("tap('[data-lexpos=\"1\"]')"); await escreve('mel'); await t.js('w(750)'); await anota('Mel'); a1, b1 = await gravado(), await botao('Mel'); t.ok(onde + 'tocar em "Anotado" tira o termo', [x[1] for x in a1] == ['Melaço', 'guaraná em pó'] and b1 == 'Anotar', [a1, b1])
            await t.js("tap('#btnDesfazer')"); a2 = await gravado(); t.ok(onde + 'e "Desfazer" o devolve com fase e intensidade, na janela também', ['D', 'Mel', 'Doce e caramelo', 'finalização', 'forte', False] in a2 and await botao('Mel') == 'Anotado', [a2, await botao('Mel')])
            await fecha(); m = await chips(); t.ok(onde + 'fechou: cada termo na sua xícara, com o que se disse dele', m == [['guaraná em pó'], ['Mel forte · finalização', 'Melaço']] and await t.js("document.activeElement.id") == 'btnTermo1', [m, await t.js("document.activeElement.id")])
            # tocar no termo anotado abre a nota dele
            await t.js("tap([...document.querySelectorAll('[data-act=\"termo-ver\"]')].find(b=>/^guaran/.test(b.textContent)))"); m = await t.js("()=>{ const g=document.querySelector('.modal #guia'); return [g&&g.dataset.tela, document.querySelector('#mTitle').textContent, /Esquerda/.test(g&&g.textContent), document.activeElement.id]; }"); t.ok(onde + 'tocar no termo abre a nota dele, com a xícara dita, sem chamar o teclado', m == ['nota', 'guaraná em pó', True, 'mTitle'], m)
            await t.js("(async()=>{ await tap('[data-nk=\"intensidade\"][data-nv=\"leve\"]'); await tap('#notaPronto'); await w(150); })()"); m = await chips(); t.ok(onde + 'e o que se disse aparece na ficha', m[0] == ['guaraná em pó leve'], m)
            # por família, do geral para o específico
            await t.js("tap('#btnTermo0')"); m = await t.js("()=>[...document.querySelectorAll('[data-lexir]')].map(b=>b.textContent.trim())"); t.ok(onde + 'sem nada escrito, as 14 famílias, com os gostos e a boca no fim', len(m) == 14 and m[0] == 'Frutado' and m[-2:] == ['Gostos básicos', 'Sensação na boca'], m)
            await t.js("tap('[data-lexir=\"Frutado\"]')"); await t.js('w(200)'); m = await t.js("()=>[document.querySelector('#lexResultados h3').textContent, [...document.querySelectorAll('#lexResultados .rot')].map(e=>e.textContent), document.querySelectorAll('#lexResultados [data-termo]').length, document.activeElement.id!=='lexBusca']")
            t.ok(onde + 'na família, os termos por grupo, e o teclado sai', m == ['Frutado', ['Cítricas', 'Frutas vermelhas', 'Frutas escuras', 'Frutas de caroço', 'Maçã e pera', 'Tropicais de suco', 'Tropicais de polpa', 'Frutas secas'], 31, True], m)
            await anota('Amora'); m = [await botao('Amora'), await t.js("document.querySelector('#lexResultados h3').textContent")]; m.append(await t.js("document.querySelector('[data-lexir=\"\"]').textContent.trim()")); await t.js("tap('[data-lexir=\"\"]')"); m.append(await t.js("document.querySelectorAll('[data-lexir]').length")); t.ok(onde + 'anotar não sai da família, e dali se volta às outras', m == ['Anotado', 'Frutado', 'Famílias', 14], m)
            await t.js("tap('[data-lexir=\"Floral\"]')"); await escreve('cacau'); m = await lista(); t.ok(onde + 'escrever busca no léxico inteiro, também de dentro de uma família', m[0] == 'Cacau', m)
            # fechou sem "Anotar": o termo não entra sozinho (podia ser só uma busca), mas também não se perde calado
            av = lambda: t.js("async()=>{ await w(150); const e=document.querySelector('.toast'); return e?e.textContent.replace(/\\s+/g,' '):''; }"); n = len(await gravado()); await escreve('tamarindo'); await fecha(); a = await av(); b = len(await gravado()); await t.js("tap('#btnDesfazer')"); c = await gravado(); t.ok(onde + 'escreveu e fechou sem anotar: o app diz, com a xícara, e anota num toque', a == 'Não anotado em Esquerda: tamarindoAnotar' and b == n and c[-1] == ['E', 'tamarindo', '', '', '', True], [a, b, n, c[-1]])
            await t.js("tap('#btnTermo1')"); await escreve('ca'); await fecha(); a = await av(); await t.js("tap('#btnTermo1')"); await escreve('cacau'); await fecha(); b = await av(); await t.js("(async()=>{ document.querySelector('#toastRoot').innerHTML=''; await tap('#btnTermo0'); })()"); await escreve(' TAMARINDO '); await fecha(); c = await av()
            t.ok(onde + 'busca largada no meio não incomoda; nome inteiro de um do léxico, sim; o que já está anotado, não', [a, b, c] == ['', 'Não anotado em Direita: CacauAnotar', ''], [a, b, c]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def encaixe(l, a, fonte=None):
        """o que a auditoria das 33 telas não vê, porque lá a janela já tem um termo escrito: as famílias, uma família aberta e o termo anotado, com as duas listas"""
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; onde = '%d×%d%s: ' % (l, a, ' com letra a %d %%' % (fonte / .16) if fonte else ''); await t.abre(); await t.js(PREPARA); await t.js(PASSO3); await t.js("tap('#btnTermo0')"); await t.js(ASSENTA)
            m = [await t.js("audit('as famílias')")]; await t.js("tap('[data-lexir=\"Doce e caramelo\"]')"); await t.js('w(150)'); m.append(await t.js("audit('uma família')")); await t.js("setv('#lexBusca','caramelo salgado')"); await t.js('w(120)'); await t.js("tap('.modal [data-termo=\"caramelo salgado\"]')"); await t.js('w(150)'); m.append(await t.js("audit('termo anotado')"))
            t.ok(onde + 'famílias, família aberta e termo anotado cabem, sem palavra partida', m == ['as famílias: ok', 'uma família: ok', 'termo anotado: ok'], m); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def dedo():
        """com o teclado aberto, arrastar a lista ou tocar em "buscar" no teclado o fecha: a lista fica inteira à vista"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js(PASSO3); await t.js("tap('#btnTermo0')"); await t.js(ASSENTA); await t.pg.keyboard.type('frut'); await t.js('w(100)'); a = await t.js("document.activeElement.id"); await arrasta(t, 120, 480, 0, -160); b = await t.js("()=>[document.activeElement.id, document.querySelector('#lexResultados').scrollTop>20||document.querySelector('.modal .box').scrollTop>20]"); t.ok('arrastar a lista fecha o teclado e rola a lista', a == 'lexBusca' and b == ['', True], [a, b])
            await t.pg.focus('#lexBusca'); m = await t.js("()=>{ const c=document.querySelector('#lexBusca'); return c.selectionEnd-c.selectionStart===c.value.length&&c.value.length>0; }"); await t.pg.keyboard.type('caramelo'); t.ok('voltar ao campo já deixa trocar a palavra', m and await t.js("document.querySelector('#lexBusca').value") == 'caramelo', [m, await t.js("document.querySelector('#lexBusca').value")])
            await t.pg.keyboard.press('Enter'); m = await t.js("()=>document.activeElement.dataset.termo||document.activeElement.id"); t.ok('"buscar" do teclado o fecha e vai ao primeiro resultado, sem anotar nada', m == 'Caramelo' and await t.js(GRAVADO) == [], [m, await t.js(GRAVADO)]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def teclas():
        """sem tocar na tela, e o que o leitor de tela diz"""
        async with Tela(nav, url, 1280, 800) as t:
            await t.abre(); await t.js(PREPARA); await t.js(PASSO3); k = t.pg.keyboard; await t.js("document.querySelector('#btnTermo0').focus()"); await t.js(ASSENTA); await k.press('Enter'); await t.js(ASSENTA); await k.type('guaraná'); await t.js('w(200)'); n = await t.js("document.querySelector('#lexN').textContent")
            await k.press('Enter'); await k.press('Enter'); await t.js('w(200)'); m = await t.js("()=>[document.activeElement.getAttribute('aria-label'), document.querySelector('#srStatus').textContent]"); t.ok('Enter e Enter anotam, o foco fica no botão, e o leitor diz o que entrou e onde', await t.js(GRAVADO) == [['E', 'guaraná', '', '', '', True]] and m[0].startswith('Anotado: guaraná') and 'guaraná' in m[1] and 'Esquerda' in m[1], [m, await t.js(GRAVADO)])
            t.ok('o leitor sabe que a palavra não está na biblioteca', 'não está na biblioteca' in n, n); await k.press('Shift+Tab'); await t.js("setv('#lexBusca','mel')"); await t.js('w(200)'); n = await t.js("document.querySelector('#lexN').textContent"); t.ok('e quantos termos a busca achou', n == '%d termos' % await t.js("OCRLEX.searchLex('mel').length"), n)
            await k.press('Escape'); await t.js('w(200)'); t.ok('Esc fecha e devolve o foco ao botão da xícara', await t.js("document.activeElement.id") == 'btnTermo0' and (await t.js(CHIPS))[0] == ['guaraná'], await t.js("document.activeElement.id")); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def antigos():
        """termos que versões anteriores gravaram como livres, com o nome de um do léxico: a nota diz o que é, e a janela de busca os reconhece, sem oferecer o mesmo de novo"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js(PASSO3); await t.js("anotaTermo('guaraná')"); await t.js('w(600)'); s = await t.store()
            s['sessoes'][-1]['desc']['fichas'][-1]['descritores'] = [{'pos': 0, 'familia': None, 'termo': x, 'fase': '', 'intensidade': '', 'livre': True} for x in ('mel', 'noz moscada', '???')]
            await t.pg.evaluate("s=>localStorage.setItem('triangulo_ocr_v3',s)", __import__('json').dumps(s)); await t.pg.goto('about:blank'); await t.abre()
            await t.js("(async()=>{ for(let i=0;i<5&&!document.querySelector('#btnTermo0');i++){ await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility()).pop()); await w(120); } })()"); m = await t.js(CHIPS); r = []
            for i in range(3): r.append(await t.js("async i=>{ await tap(document.querySelectorAll('[data-act=\"termo-ver\"]')[i]); await w(120); const o=[document.querySelector('#mTitle').textContent, !!document.querySelector('.modal details')]; await tap('#notaPronto'); await w(120); return o; }", i))
            t.ok('cada um abre a própria nota, com a ficha do termo quando há', m[0] == ['mel', 'noz moscada', '???'] and r == [['mel', True], ['noz moscada', True], ['???', False]], [m, r]); r = []
            for q in ('mel', 'noz mosc', '???'): r.append(await t.js("async q=>{ await tap('#btnTermo0'); setv('#lexBusca',q); await w(120); const l=[...document.querySelectorAll('.modal .lex-item')], o=[l[0].querySelector('b').textContent, l.filter(e=>e.querySelector('.marcado')).length]; await tap('#lexFechar'); await w(120); return o; }", q))
            t.ok('e na busca cada um aparece já anotado, uma vez só', r == [['Mel', 1], ['Noz-moscada', 1], ['???', 1]], r); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    async def juntos():
        """o que versões anteriores gravaram com outra caixa ou acento conta como o mesmo termo no relatório; o que foi gravado não muda"""
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js(PREPARA); await t.js("(async()=>{ await tap('[data-act=\"historico\"]'); await tap('[data-act=\"demo\"]'); await w(600); })()"); s = await t.store()
            def poe(s):
                d = s['sessoes'][0]; d['demo'] = False; fs = d['desc']['fichas']; ia = fs[0]['alocacao'].index('A'); fs[0]['descritores'] = [{'pos': ia, 'termo': x, 'fase': 'aroma (molhado)' if x == 'mel' else '', 'livre': True} for x in ('mel', 'Mel', 'MÉL', 'guaraná', 'cacau', 'Cacau')]; return s
            await t.pg.evaluate("s=>{ window.dispatchEvent(new Event('pagehide')); localStorage.setItem('triangulo_ocr_v3',s); }", __import__('json').dumps(poe(s))); await t.pg.goto('about:blank'); await t.abre(); await t.js("(async()=>{ await tap('#btnHome'); await tap('[data-act=\"historico\"]'); await tap('[data-act=\"abrir\"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); await w(300); })()")
            r = await t.js("()=>[...document.querySelectorAll('#rDescr tbody tr')].map(l=>[l.cells[0].firstChild.textContent.trim(),l.cells[1].textContent.trim()]).filter(x=>x[1]&&!/^(não|procurado)/.test(x[1])).map(x=>x[0])"); t.ok('"mel", "Mel" e "MÉL" são um termo só, com o nome do léxico', [r.count(x) for x in ('Mel', 'Cacau', 'guaraná')] == [1, 1, 1] and not {'mel', 'MÉL', 'cacau'} & set(r), r)
            m = [x['termo'] for x in (await t.store())['sessoes'][0]['desc']['fichas'][0]['descritores']]; t.ok('e o que estava gravado continua como foi escrito', m == ['mel', 'Mel', 'MÉL', 'guaraná', 'cacau', 'Cacau'], m); t.ok('console sem erros', not t.erros, t.erros); return t.saida

    return sum(await asyncio.gather(busca(), cabe(390, 844, 336, 2, encolhe=1), cabe(360, 640, 290, 1), cabe(390, 844, 336, 0, 32), cabe(768, 1024, 350, 3, encolhe=3), cabe(1024, 768, 380, 1, encolhe=1), cabe(844, 390, 200, None, encolhe=1), cabe(740, 360, 190, None, encolhe=1), fluxo(390, 844), fluxo(768, 1024), encaixe(320, 568), encaixe(360, 640), encaixe(390, 844, 24), encaixe(390, 844, 32), encaixe(844, 390), dedo(), teclas(), antigos(), juntos()), [])

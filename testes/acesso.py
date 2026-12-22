"""Acessibilidade: a semântica das 33 telas do roteiro e a comparação A/B inteira só pelo teclado.

São os roteiros acesso, teclado390 e teclado768 de testes/rodar.py. Não substituem um leitor de tela no aparelho.
"""
import rodar

# o elemento com foco: nome, anel visível, encoberto pelas barras fixas (com janela aberta, as barras da página não contam) ou fora da tela
FOCO = r"""()=>{ const e=document.activeElement; if(!e||e===document.body) return null; const r=e.getBoundingClientRect(), anel=x=>{ const c=x&&getComputedStyle(x); return !!c&&c.outlineStyle!=='none'&&parseFloat(c.outlineWidth)>=2; };
  const fixa=s=>{ const b=!document.querySelector('.modal')&&document.querySelector(s); return b&&getComputedStyle(b).position==='sticky'&&!b.contains(e)?b.getBoundingClientRect():null; }, br=fixa('.acts-fixas'), tr=fixa('#topbar'), barra=e.closest('.acts-fixas');
  return { tag:e.tagName.toLowerCase(), id:e.id, nome:(e.getAttribute('aria-label')||e.labels&&e.labels[0]&&e.labels[0].textContent||e.textContent||e.placeholder||'').trim().replace(/\s+/g,' ').slice(0,40),
    anel:anel(e)||anel(e.querySelector('.disc'))||e.type==='range', coberto:!!(br&&r.top>=br.top-1&&r.bottom<=br.bottom+1||tr&&r.bottom<=tr.bottom+1&&r.bottom>0), fora:r.bottom<0||r.top>innerHeight, barra:!!barra&&getComputedStyle(barra).position==='sticky', y:scrollY }; }"""

async def semantica(nav, url):
    """Nomes, ligações, títulos e listas em cada tela; setas nas xícaras; nada de rede; movimento reduzido."""
    achados, setas, rede, n = {}, [], [], [0]
    async with rodar.Tela(nav, url, 768, 1024) as t:
        t.ctx.on('request', lambda r: None if r.url.startswith((url, 'data:', 'blob:')) else rede.append(r.url))
        async def ver(fonte, nome):
            n[0] += 1
            for x in await t.js(rodar.ler('semantica.js')): achados.setdefault(x, nome)
            if await t.js("!!document.querySelector('[role=radiogroup] .cup')") and not setas:
                await t.pg.wait_for_timeout(600); await t.js("document.querySelector('.cup').focus()")
                for tecla in ('ArrowRight', 'ArrowRight', 'ArrowRight', 'ArrowLeft'):
                    await t.pg.keyboard.press(tecla); await t.pg.wait_for_timeout(60)
                    setas.append(await t.js("()=>{ const m=document.querySelectorAll('.cup[aria-checked=true]'); return m.length===1&&m[0]===document.activeElement?m[0].getAttribute('aria-label'):'foco e marca separados'; }"))
        await t.ctx.expose_binding('ver', ver); await t.abre(); await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); await window.ver(n); return r; }; }"); await t.roda('walk.js')
        t.ok('semântica em %d telas' % n[0], n[0] == 33 and not achados, ['%s [%s]' % x for x in achados.items()][:6])
        t.ok('setas movem e marcam a xícara do triângulo', len(set(setas)) == 3 and 'foco e marca separados' not in setas, setas); t.ok('nenhum pedido de rede fora do app', not rede, rede[:3])
        await t.pg.emulate_media(reduced_motion='reduce'); m = await t.js("()=>[...document.querySelectorAll('*')].filter(e=>{ const c=getComputedStyle(e); return [c.transitionDuration,c.animationDuration].join().split(',').some(x=>parseFloat(x)>.02); }).length")
        t.ok('movimento reduzido: nada anima', m == 0, m); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def teclado(nav, url, l, a):
    """Da tela inicial ao relatório sem tocar na tela. Depois de trocar de tela o app ignora toques por meio segundo: a espera do Enter é de 620 ms."""
    async with rodar.Tela(nav, url, l, a) as t:
        await t.abre(); k = t.pg.keyboard; ruins, pulos, telas, paradas = [], [], [], [0]
        titulo = lambda: t.js("(document.querySelector('.modal h2')||document.querySelector('#app h1')).textContent.trim()")
        async def tab():
            y = await t.js('scrollY'); await k.press('Tab'); f = await t.js(FOCO); paradas[0] += 1
            if f and (not f['anel'] or f['coberto'] or f['fora']): ruins.append('%s · %s' % (f['nome'], ', '.join(x for x, r in (('sem anel', not f['anel']), ('encoberto', f['coberto']), ('fora da tela', f['fora'])) if r)))
            if f and f['barra'] and abs(f['y'] - y) > 4: pulos.append('%s %+d px' % (f['nome'], f['y'] - y))
            return f
        async def ate(*inicio, id=None, max=120):
            for _ in range(max):
                f = await tab()
                if f and (id and f['id'] == id or any(f['nome'].startswith(x) for x in inicio)): return f
            raise RuntimeError('não alcancei %s em "%s"' % (inicio or id, await titulo()))
        async def aperta(tecla='Enter', ms=620):
            await k.press(tecla); await t.pg.wait_for_timeout(ms)
            if ms > 600: telas.append(await titulo())
        tem = lambda txt: t.js("x=>[...document.querySelectorAll('#app button')].some(b=>b.textContent.includes(x))", txt)
        await ate('Nova comparação'); await aperta(); await ate(id='fA'); await k.type('OCR 901'); await ate(id='fB'); await k.type('OCR 902'); await ate('Objetivo'); await k.type('mais doçura'); await ate('Embaralhar sem olhar'); await aperta('Space', 80)
        for _ in range(4): await ate('Fundos', 'Louça', 'Alças', 'Nenhuma pista', 'Posições', 'Códigos'); await aperta('Space', 60)
        await ate('Travar'); await aperta(); await ate('Ver como montar'); await aperta(); await ate('Embaralhei'); await aperta()
        for _ in range(8):
            h = await titulo()
            if 'xícara serve' in h: break
            if h.startswith('Impressão livre'):
                while (await tab())['tag'] != 'textarea': pass
                await k.type('caramelo'); await tab(); await k.type('floral')
            elif 'Sinais' in h: await ate('Percebi algo'); await aperta('Space', 80); await ate('secura no final'); await aperta('Space', 80)
            elif 'Descritores' in h: await ate('caramelo · no l'); await aperta('Space', 80)
            else:   # eixos: as setas dão a nota
                while not (f := await tab())['nome'].startswith(('Próximo', 'Seguir')):
                    if f['tag'] == 'input': await k.press('ArrowRight'); await k.press('ArrowRight')
                await aperta(); continue
            await ate('Próximo', 'Seguir'); await aperta()
        await ate('Direita'); await aperta('Space', 120); m = await t.js("[document.querySelector('.xicara[aria-pressed=true]').textContent.trim(), document.activeElement.textContent.trim()]"); t.ok('escolher não perde o foco', m[0] == m[1] == 'Direita', m); await ate('Travar ficha'); await aperta()
        for _ in range(4):
            if 'fundo' in await titulo(): await ate('Fundo 1'); await aperta('Space', 120); await ate(id='btnLadoOk'); await aperta()
            elif await tem('Revelar'): break
            else: await ate('Virar', 'Ninguém mais', 'Só eu'); await aperta()
        await ate('Revelar'); await aperta(); f = await t.js(FOCO); t.ok('a janela abre na opção segura', f['nome'] == 'Ainda não', f)
        await k.press('Escape'); await t.pg.wait_for_timeout(620); f = await t.js(FOCO); t.ok('Esc fecha e o foco volta a quem abriu', f and f['nome'].startswith('Revelar'), f); await aperta(); await ate('Revelar', max=6); await aperta()
        for _ in range(60):
            if not await tab(): break   # fim da página
        t.ok('%d×%d: da tela inicial ao relatório, %d telas e %d paradas de Tab' % (l, a, len(telas), paradas[0]), telas[-1].startswith('Relatório'), telas)
        t.ok('todo foco com anel, à vista e fora das barras', not ruins, ruins[:6]); t.ok('focar a barra de ações não move a página', not pulos, pulos[:6]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

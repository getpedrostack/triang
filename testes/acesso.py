"""Acessibilidade: a semântica das 55 telas do roteiro e a comparação A/B inteira só pelo teclado.

São os roteiros acesso, teclado390, teclado768 e foco de testes/rodar.py. Não substituem um leitor de tela no aparelho.
"""
import rodar

# o elemento com foco: nome, anel visível e inteiro (o botão seguinte, quando encosta, desenha por cima dele), encoberto pelas barras fixas (com janela aberta, as barras da página não contam) ou fora da tela
FOCO = r"""()=>{ const e=document.activeElement; if(!e||e===document.body) return null; const r=e.getBoundingClientRect(), anel=x=>{ const c=x&&getComputedStyle(x); return !!c&&c.outlineStyle!=='none'&&parseFloat(c.outlineWidth)>=2; };
  const fixa=s=>{ const b=!document.querySelector('.modal')&&document.querySelector(s); return b&&getComputedStyle(b).position==='sticky'&&!b.contains(e)?b.getBoundingClientRect():null; }, br=fixa('.acts-fixas'), tr=fixa('#topbar'), barra=e.closest('.acts-fixas');
  const c=getComputedStyle(e), d=parseFloat(c.outlineOffset)+parseFloat(c.outlineWidth)/2, x=(r.left+r.right)/2, y=(r.top+r.bottom)/2, cortado=anel(e)&&c.zIndex==='auto'&&[[r.right+d,y],[r.left-d,y],[x,r.top-d],[x,r.bottom+d]].some(p=>{ const v=document.elementFromPoint(...p), b=v&&v.closest('button'); return !!b&&b!==e&&!!(e.compareDocumentPosition(b)&4)&&!b.closest('.acts-fixas'); });
  return { tag:e.tagName.toLowerCase(), id:e.id, cortado, nome:(e.getAttribute('aria-label')||e.labels&&e.labels[0]&&e.labels[0].textContent||e.textContent||e.placeholder||'').trim().replace(/\s+/g,' ').slice(0,40),
    anel:anel(e)||anel(e.querySelector('.disc'))||e.type==='range', coberto:!!(br&&r.left<br.right&&r.right>br.left&&r.top>=br.top-1&&r.bottom<=br.bottom+1||tr&&r.bottom<=tr.bottom+1&&r.bottom>0), fora:r.bottom<0||r.top>innerHeight, barra:!!barra&&getComputedStyle(barra).position==='sticky', y:scrollY }; }"""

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
        t.ok('semântica em %d telas' % n[0], n[0] == len(rodar.TELAS) and not achados, ['%s [%s]' % x for x in achados.items()][:6])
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
            if f and (not f['anel'] or f['cortado'] or f['coberto'] or f['fora']): ruins.append('%s · %s' % (f['nome'], ', '.join(x for x, r in (('sem anel', not f['anel']), ('anel cortado pelo vizinho', f['cortado']), ('encoberto', f['coberto']), ('fora da tela', f['fora'])) if r)))
            if f and f['barra'] and abs(f['y'] - y) > 4: pulos.append('%s %+d px' % (f['nome'], f['y'] - y))
            return f
        async def ate(*inicio, id=None, max=120):
            for _ in range(max):
                f = await tab()
                if f and (id and f['id'] == id or any(f['nome'].startswith(x) for x in inicio)): return f
            raise RuntimeError('não alcancei %s em "%s"' % (inicio or id, await titulo()))
        async def aperta(tecla='Enter', ms=620):
            await k.press(tecla); await t.js("async ms=>{ await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); await new Promise(r=>setTimeout(r,ms)); }", ms)   # conta a partir da tela desenhada, como a trava do app: com o computador ocupado, a espera de fora acabava antes
            if ms > 600: telas.append(await titulo())
        tem = lambda txt: t.js("x=>[...document.querySelectorAll('#app button')].some(b=>b.textContent.includes(x))", txt)
        await ate('Nova comparação'); await aperta(); await ate(id='fA'); await k.type('OCR 901'); await ate(id='fB'); await k.type('OCR 902'); await ate('Objetivo'); await k.type('mais doçura'); await ate('Embaralhar sem olhar'); await aperta('Space', 80)
        for _ in range(4): await ate('Fundos', 'Uma marca', 'Louça', 'Alças', 'Nenhuma pista', 'Posições', 'Esquerda e direita', 'Códigos'); await aperta('Space', 60)
        await ate('Travar'); await aperta()
        if await tem('Ver como montar'): await ate('Ver como montar'); await aperta()   # até a v2.25 havia uma tela a mais
        await ate('Embaralhei'); await aperta()
        for _ in range(8):
            h = await titulo()
            if 'xícara serve' in h: break
            if h.startswith('Cheire o pó'):   # a bancada: o cheiro do pó, a água, e quem já pode provar abre a hora
                while (await tab())['tag'] != 'textarea': pass
                await k.type('castanha'); await tab(); await k.type('feno'); await ate(id='btnDescAgua'); await aperta(); await ate(id='btnProvarJa'); await aperta(); await ate(id='btnProvarJaOk'); await aperta(); continue
            elif h.startswith('Primeira prova'):
                while (await tab())['tag'] != 'textarea': pass
                await k.type('caramelo'); await ate(id='livre1'); await k.type('floral')
            elif 'Sinais' in h: await ate('Percebi algo'); await aperta('Space', 80); await ate('secura no final'); await aperta('Space', 80)
            elif 'Descritores' in h:
                await ate(id='btnTermo0'); await aperta(); await k.type('kiwi'); await aperta('Enter', 80); await aperta('Enter', 120); await k.press('Escape'); await t.pg.wait_for_timeout(620)
                m = await t.js("[[...document.querySelectorAll('.chip')].map(c=>c.textContent.trim()), document.activeElement.id]"); t.ok('Enter e Enter anotam o termo, e Esc devolve o foco ao botão da xícara', 'kiwi' in m[0] and m[1] == 'btnTermo0', m); await ate('caramelo · na biblioteca'); await aperta('Space', 80)
            else:   # eixos: as setas dão a nota
                while not (f := await tab())['nome'].startswith(('Próximo', 'Seguir')):
                    if f['tag'] == 'input': await k.press('ArrowRight'); await k.press('ArrowRight')
                await aperta(); continue
            await ate('Próximo', 'Seguir'); await aperta()
        await ate('Direita'); await aperta('Space', 120); m = await t.js("[document.querySelector('.xicara[aria-pressed=true]').textContent.trim(), document.activeElement.textContent.trim()]"); t.ok('escolher não perde o foco', m[0] == m[1] == 'Direita', m); await ate('Travar ficha'); await aperta()
        for _ in range(4):
            if 'Levante a xícara' in await titulo():
                await ate(id='btnLadoNaoSei'); await aperta(); f = await t.js(FOCO); t.ok('a janela abre na opção segura', f['nome'] == 'Voltar', f); await k.press('Escape'); await t.pg.wait_for_timeout(620); f = await t.js(FOCO); t.ok('Esc fecha e o foco volta a quem abriu', f and f['nome'].startswith('Não consigo'), f)
                await ate('OCR 901'); await aperta('Space', 120); await ate(id='btnLadoOk'); await aperta()
            elif (await titulo()).startswith('Relatório'): break
        for _ in range(60):
            if not await tab(): break   # fim da página
        t.ok('%d×%d: da tela inicial ao relatório, %d telas e %d paradas de Tab' % (l, a, len(telas), paradas[0]), telas[-1].startswith('Relatório'), telas)
        t.ok('todo foco com anel inteiro, à vista e fora das barras', not ruins, ruins[:6]); t.ok('focar a barra de ações não move a página', not pulos, pulos[:6]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def foco(nav, url):
    """Operar pelo teclado não joga o foco fora: quem digita, marca, remove ou desfaz continua onde estava. E enviar um campo vazio diz o que falta."""
    import asyncio, toques
    QUEM = """()=>{ const e=document.activeElement, r=e.getBoundingClientRect(); return { quem:(e.id||e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,40), tag:e.tagName, y:Math.round(scrollY), visto:e!==document.body&&r.bottom>0&&r.top<innerHeight }; }"""
    async def ficha():
        async with rodar.Tela(nav, url, 390, 844) as t:
            k = t.pg.keyboard; await t.abre(); await t.js(toques.PREPARA); quem = lambda: t.js(QUEM); vazio = """async s=>{ const b=document.querySelector(s); b.click(); await w(3000); const e=document.activeElement, m=document.getElementById(e.getAttribute('aria-describedby')||''), r=e.getBoundingClientRect(), q=m&&m.getBoundingClientRect();
              const v=[e.tagName, e.getAttribute('aria-invalid'), !!m&&m.checkVisibility()&&m.textContent.trim().length>8, !!q&&q.top>=r.bottom-1&&q.top<r.bottom+24, !document.querySelector('.toast')]; e.value='x'; e.dispatchEvent(new Event('input',{bubbles:true})); await w(60); v.push(!e.hasAttribute('aria-invalid')&&!(m&&m.isConnected&&m.textContent)); e.value=''; e.dispatchEvent(new Event('input',{bubbles:true})); return v; }"""; FALTOU = ['INPUT', 'true', True, True, True, True]
            # número de tríades digitado e Tab
            await t.js("(async()=>{ await tap('[data-act=\"nova\"]'); await tap(btn(/^Revezamento/)); await tap(btn(/^Só triângulo/)); document.querySelector('#fN').scrollIntoView({block:'center'}); document.querySelector('#fN').focus(); await w(); })()"); antes = await quem()
            await k.press('Control+a'); await k.type('9'); await k.press('Tab'); await t.pg.wait_for_timeout(300); m = await quem(); t.ok('número digitado e Tab: o foco vai para o controle seguinte', m['quem'] == 'nPlus' and m['visto'] and abs(m['y'] - antes['y']) < 60, [antes, m])
            r = await t.js(vazio, '#btnAddAval'); t.ok('"Adicionar" sem nome diz o que falta, junto do campo, até a pessoa escrever', r == FALTOU, r)
            # régua: o ✕ se desliga ao limpar, e o foco vai para a régua que ele limpou
            await t.js('w(500)'); await t.js('limpar()'); await t.pg.goto('about:blank'); await t.abre(); await t.js(toques.PREPARA); await t.js("(async()=>{ await passo1(); const g=document.querySelectorAll('#app input[type=range]')[3]; g.value=6; g.dispatchEvent(new Event('input',{bubbles:true})); await w(60); window.alvo=g.id; const x=document.querySelector('[data-eixo=\"'+g.dataset.axis+'\"][data-pos=\"'+g.dataset.pos+'\"]'); x.focus(); })()"); antes = await quem()
            await k.press('Space'); await t.pg.wait_for_timeout(300); m = await quem(); r = await t.js("[document.activeElement.id===window.alvo, document.activeElement.getAttribute('aria-valuetext')]"); t.ok('limpar uma régua: o foco vai para ela, que diz como ficou', r == [True, 'não avaliado'] and m['visto'] and abs(m['y'] - antes['y']) < 60, [r, antes, m])
            # descritores: remover, remover o último, desfazer com Ctrl+Z e pelo botão
            await t.js('w(500)'); await t.js('limpar()'); await t.pg.goto('about:blank'); await t.abre(); await t.js(toques.PREPARA); await t.js("(async()=>{ await passo1(); await tap(prox()); await tap(prox()); for(const x of ['seco','papel','melado']) await anotaTermo(x); await tap(prox()); })()")
            r = await t.js(vazio, '#btnSinalOutro0'); t.ok('"Anotar" sem sinal, também', r == FALTOU, r); await t.js("tap('[data-act=\"ficha-passo\"].icone')"); await t.js("document.querySelectorAll('[data-act=\"rm-desc\"]')[1].focus()")
            await k.press('Enter'); await t.pg.wait_for_timeout(200); m = await quem(); t.ok('remover pelo teclado: o foco fica no vizinho', m['quem'] == 'Remover melado' and m['visto'], m)
            await k.press('Control+z'); await t.pg.wait_for_timeout(200); m = await quem(); n = await t.js("document.querySelectorAll('.chip').length"); t.ok('Ctrl+Z desfaz, e o foco vai para o que voltou', n == 3 and m['quem'] == 'Remover papel', [n, m])
            await k.press('Enter'); await t.pg.wait_for_timeout(200); await t.js("document.querySelector('#btnDesfazer').focus()"); await k.press('Shift'); c = await t.js("()=>{ const e=document.querySelector('#btnDesfazer'), c=getComputedStyle(e), f=getComputedStyle(e.closest('.toast')).backgroundColor, l=x=>{ const v=x.match(/[\\d.]+/g).slice(0,3).map(n=>{ n/=255; return n<=.03928?n/12.92:((n+.055)/1.055)**2.4; }); return .2126*v[0]+.7152*v[1]+.0722*v[2]; }, a=l(c.outlineColor), b=l(f); return [c.outlineStyle, Math.round((Math.max(a,b)+.05)/(Math.min(a,b)+.05)*10)/10]; }")
            t.ok('"Desfazer" com foco tem anel que se vê (3:1)', c[0] != 'none' and c[1] >= 3, c); await t.pg.wait_for_timeout(6500); m = await quem(); t.ok('"Desfazer" não some com o foco nele', m['quem'] == 'btnDesfazer', m)
            await k.press('Enter'); await t.pg.wait_for_timeout(200); m = await quem(); t.ok('"Desfazer" devolve o foco ao que voltou', m['quem'] == 'Remover papel', m)
            # sinais: marcar no próprio botão
            await t.js("(async()=>{ await tap(prox()); const b=document.querySelectorAll('[data-sinal]')[8]; b.scrollIntoView({block:'center'}); b.focus(); await w(); window.alvo=b.dataset.sinal; })()"); antes = await quem(); await k.press('Space'); await t.pg.wait_for_timeout(250)
            m = await quem(); r = await t.js("[document.activeElement.dataset.sinal===window.alvo, document.activeElement.getAttribute('aria-pressed')]"); t.ok('marcar um sinal: o foco continua nele', r == [True, 'true'] and m['visto'] and abs(m['y'] - antes['y']) < 60, [r, antes, m])
            r = await t.js(vazio, '#btnSinalOutro0'); t.ok('"Anotar" sem sinal, também', r == FALTOU, r); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def iphone():
        async with rodar.Tela(nav, url, 390, 844) as t:
            await t.ctx.add_init_script("Object.defineProperty(navigator,'userAgent',{get:()=>'Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X)'})"); await t.abre(); k = t.pg.keyboard
            await t.js("document.querySelector('#installBtn').focus()"); await k.press('Enter'); await t.pg.wait_for_timeout(300); d = await t.js("()=>{ const m=document.querySelector('.modal'); return [!!m, !!m&&m.contains(document.activeElement)]; }"); await k.press('Escape'); await t.pg.wait_for_timeout(300); m = await t.js(QUEM)
            t.ok('"Instalar" no iPhone: a janela recebe o foco, e Esc o devolve', d == [True, True] and m['quem'] == 'installBtn' and not await t.js("!!document.querySelector('.modal')"), [d, m]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(ficha(), iphone()), [])

# onde está a parada do Tab, com a barra de ações solta na página, no lugar que ela tem no desenho
LUGAR = r"""()=>{ const e=document.activeElement; if(!e||e===document.body||!e.closest('#app')) return null; const b=document.querySelector('#app .acts-fixas'), p=b&&b.style.position; if(b) b.style.position='static'; const r=e.getBoundingClientRect(), v=[r.left,r.right,r.top+scrollY,r.bottom+scrollY,(e.id||e.getAttribute('aria-label')||e.textContent).trim().slice(0,32)]; if(b) b.style.position=p; return v; }"""
async def ordem(nav, url, l, a):
    """O Tab segue a ordem da tela: nenhuma parada fica acima da anterior na mesma coluna. As 55 telas."""
    async with rodar.Tela(nav, url, l, a) as t:
        sobe, n = [], [0, 0]
        async def ver(_, nome):
            n[0] += 1
            if await t.js("()=>{ if(document.querySelector('.modal')) return true; document.querySelector('#app h1').focus(); return false; }"): return
            antes = None
            for _ in range(140):
                await t.pg.keyboard.press('Tab'); q = await t.js(LUGAR)
                if not q: break
                n[1] += 1
                if antes and q[3] <= antes[2] + 2 and q[0] < antes[1] and q[1] > antes[0]: sobe.append('%s: %s → %s' % (nome, antes[4], q[4]))
                antes = q
        await t.ctx.expose_binding('ver', ver); await t.abre(); await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); await window.ver(n); return r; }; }"); await t.roda('walk.js')
        t.ok('%d×%d: o Tab desce a tela em %d telas e %d paradas' % (l, a, n[0], n[1]), n[0] == len(rodar.TELAS) and n[1] > 200 and not sobe, sobe[:12]); t.ok('console sem erros', not t.erros, t.erros); return t.saida

# cores forçadas (alto contraste do sistema): o contraste que a foto mostra dentro de cada texto. O navegador põe uma placa atrás das letras, e o estilo calculado não diz se ela as cobre
TEXTOS = r"""()=>{ const rolado=(e,y)=>{ for(let p=e.parentElement;p&&p!==document.body;p=p.parentElement) if(/auto|scroll/.test(getComputedStyle(p).overflowY)){ const q=p.getBoundingClientRect(); if(y<q.top||y>q.bottom) return true; } return false; };   /* numa lista que rola, o que está fora do quadro não está na foto */
  const l=[], w=document.createTreeWalker(document.body,NodeFilter.SHOW_TEXT); while(w.nextNode()){ const n=w.currentNode, e=n.parentElement; if(!n.data.trim()||!e||!e.checkVisibility({visibilityProperty:true,opacityProperty:true})||e.closest('.sr-only,script,style,:disabled')) continue; const g=document.createRange(); g.selectNodeContents(n);
  for(const r of g.getClientRects()){ if(r.width<6||r.height<8||r.bottom>innerHeight||r.top<0) continue; const c=document.elementFromPoint(r.left+r.width/2,r.top+r.height/2); if(!c||!(c===e||e.contains(c)||c.contains(e))||rolado(e,r.top+r.height/2)) continue; l.push([r.left,r.top,r.width,r.height,n.data.trim().slice(0,40)]); } } return l; }"""
LETRAS = r"""async([foto,caixas,escala])=>{ const b=await createImageBitmap(await (await fetch('data:image/png;base64,'+foto)).blob()), c=new OffscreenCanvas(b.width,b.height), x=c.getContext('2d',{willReadFrequently:true}); x.drawImage(b,0,0); const f=v=>{ v/=255; return v<=.03928?v/12.92:((v+.055)/1.055)**2.4; };
  return caixas.map(([l,t,w,h,s])=>{ const d=x.getImageData(Math.round(l*escala),Math.round((t+1)*escala),Math.max(1,Math.round(w*escala)),Math.max(1,Math.round((h-2)*escala))).data; let a=1,z=0; for(let i=0;i<d.length;i+=4){ const y=.2126*f(d[i])+.7152*f(d[i+1])+.0722*f(d[i+2]); if(y<a) a=y; if(y>z) z=y; } return [Math.round((z+.05)/(a+.05)*10)/10,s]; }).filter(r=>r[0]<4.5); }"""
# numa lista de escolha, a marcada precisa de um sinal além do peso da letra
MARCADA = r"""()=>{ const cara=e=>[e,...e.querySelectorAll('*')].slice(0,8).map(x=>{ const c=getComputedStyle(x); return [c.borderTopWidth,c.borderTopStyle,c.borderTopColor,c.color,c.backgroundColor,c.forcedColorAdjust==='none'?c.boxShadow:'',x.tagName==='svg'].join(); }).join('|'), l=[];
  for(const g of new Set([...document.querySelectorAll('#app [aria-pressed],.box [aria-pressed]')].map(e=>e.parentElement))){ const b=[...g.querySelectorAll(':scope > [aria-pressed]')].filter(e=>e.checkVisibility()), s=b.find(e=>e.ariaPressed==='true'), n=b.find(e=>e.ariaPressed==='false'); if(s&&n&&cara(s)===cara(n)) l.push(s.textContent.trim().slice(0,30)+' × '+n.textContent.trim().slice(0,30)); if(n&&!parseFloat(getComputedStyle(n).borderTopWidth)&&!n.querySelector('.disc')) l.push('sem contorno: '+n.textContent.trim().slice(0,30)); } return l; }"""
async def forcadas(nav, url):
    """Com as cores do sistema no lugar das do app, todo texto se lê, a opção marcada se distingue e a faixa das réguas de porcentagem se destaca do trilho: as 55 telas, as famílias da biblioteca e os avisos."""
    import base64, asyncio, chances, toques
    REGUAS = "()=>{ " + chances.TOM + " return [...document.querySelectorAll('.pc')].map(c=>[c.closest('.pd')?'pd':'chance', tom(c.querySelector('u'),c)]); }"
    async def olha(t, nome, ruins):
        antes = await t.js(TEXTOS); foto = base64.b64encode(await t.pg.screenshot()).decode(); depois = await t.js(TEXTOS); caixas = [c for c in antes if c in depois]   # o aviso que some entre a leitura e a foto não é texto ilegível
        ruins += ['%s: "%s" %s:1' % (nome, s, c) for c, s in await t.js(LETRAS, [foto, caixas, 2])] + ['%s: %s' % (nome, x) for x in await t.js(MARCADA)]; return len(caixas)
    async def tema(cor):
        async with rodar.Tela(nav, url, 768, 4200) as t:   # tela comprida: cada uma cabe numa foto, sem nada debaixo das barras
            await t.ctx.close(); t.ctx = await nav.new_context(viewport={'width': 768, 'height': 4200}, device_scale_factor=2, forced_colors='active', color_scheme=cor); t.pg = await t.aba(); ruins, n, reguas = [], [0, 0], []
            async def ver(_, nome): n[0] += 1; n[1] += await olha(t, nome, ruins); reguas.extend(await t.js(REGUAS))
            await t.ctx.expose_binding('ver', ver); await t.abre(); await t.js("()=>{ const a=window.audit; window.audit=async n=>{ const r=a(n); await w(300); await window.ver(n); return r; }; }"); await t.roda('walk.js')
            t.ok('cores do sistema, tema %s: %d telas e %d textos legíveis, com a escolha marcada' % ('escuro' if cor == 'dark' else 'claro', n[0], n[1]), n[0] == len(rodar.TELAS) and n[1] > 900 and not ruins, [len(ruins)] + sorted(set(ruins))[:8])
            t.ok('e a faixa das réguas de chance e de pd se destaca do trilho, 3 para 1', {x[0] for x in reguas} == {'chance', 'pd'} and all(x[1] >= 3 for x in reguas), sorted({tuple(x) for x in reguas}))
            await t.js('w(500)'); await t.js('limpar()'); await t.pg.goto('about:blank'); await t.abre(); await t.js(toques.PREPARA); ruins = []
            await t.js("(async()=>{ await tap('[data-act=\"biblioteca\"]'); await tap(document.querySelectorAll('[data-lexfam]')[2]); await w(300); })()"); await olha(t, 'biblioteca', ruins); await t.js("tap('[data-act=\"home\"]')")
            await t.js("(async()=>{ await passo1(); await tap(prox()); await tap(prox()); await anotaTermo('mel'); await tap('[data-act=\"rm-desc\"]'); await w(300); })()"); a = await t.js("!!document.querySelector('#btnDesfazer')"); await olha(t, 'aviso com Desfazer', ruins)
            t.ok('as famílias da biblioteca e o aviso com "Desfazer" também', a and not ruins, [a] + ruins[:6]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(tema('dark'), tema('light')), [])

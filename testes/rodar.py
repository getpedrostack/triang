"""Roteiros de tela do Triângulo OCR no Edge sem janela (Playwright), ao mesmo tempo, cada um com o seu armazenamento.

uso: python testes/rodar.py <pasta dos .alog> [--base versoes/index_vX.html] [roteiro ...]
roteiros: telas768 telas320 estados768 estados320 acesso teclado390 teclado768 relatorio conclusao gravacao series semrede; com --base, também comparar (os mesmos textos) e atualizar (de lá para cá)
"""
import asyncio, functools, http.server, json, os, pathlib, re, subprocess, sys, threading, time, urllib.parse
from playwright.async_api import async_playwright

AQUI = pathlib.Path(__file__).resolve().parent
RAIZ = AQUI.parent
CHAVE = 'triangulo_ocr_v3'
ler = lambda nome: (AQUI / nome).read_text(encoding='utf-8')
# o app guarda a cópia que abre sem internet logo depois de abrir, e aí o rodapé muda; esperar por ela deixa cada tela sempre igual
COPIA = "async()=>{ for(let i=0;i<200 && !location.pathname.includes('/versoes/') && !document.documentElement.classList.contains('tem-copia');i++) await new Promise(r=>setTimeout(r,20)); }"


class Servidor(http.server.SimpleHTTPRequestHandler):
    """Só leitura e só neste computador: a pasta do app em / e os .alog em /logs/."""
    logs = ''
    def translate_path(self, p):
        if p.startswith('/logs/'): return os.path.join(self.logs, os.path.basename(urllib.parse.unquote(p[6:].split('?')[0])))
        return super().translate_path(p)
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def log_message(self, *a): pass


class Fila(http.server.ThreadingHTTPServer):
    request_queue_size, daemon_threads = 64, True   # vários roteiros abrem páginas juntos; a fila padrão (5) recusa conexões
    def handle_error(self, *a):
        if not isinstance(sys.exc_info()[1], ConnectionError): super().handle_error(*a)   # o navegador fechou no meio de um pedido


class Tela:
    """Uma aba com armazenamento próprio, os ajudantes de aud.js e a coleta de erros do console."""
    fonte = None   # tamanho da letra raiz em px, para conferir com a letra do aparelho ampliada (20 = 125 %, 24 = 150 %)
    nitidez = 1    # pontos por px da foto (2 = tela de celular); a disposição da página não muda
    def __init__(self, nav, url, largura, altura):
        self.nav, self.url, self.tam, self.erros, self.saida = nav, url, (largura, altura), [], []
    async def __aenter__(self):
        l, a = self.tam; cel = l < 768
        self.ctx = await self.nav.new_context(viewport={'width': l, 'height': a}, is_mobile=cel, has_touch=cel, device_scale_factor=self.nitidez)
        self.pg = await self.aba(); return self
    async def __aexit__(self, tipo, erro, tb):
        if erro: erro.saida = self.saida   # o que já passou aparece junto com a falha
        await self.ctx.close()
    async def aba(self):
        pg = await self.ctx.new_page()
        pg.on('console', lambda m: self.erros.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None); pg.on('pageerror', lambda e: self.erros.append(str(e)))
        # arquivo que falta: com o endereço. O navegador pede /favicon.ico sozinho, e a cópia em versoes/ não acha os ícones da raiz
        pg.on('response', lambda r: self.erros.append('%d %s' % (r.status, r.url)) if r.status >= 400 and not re.search(r'/favicon\.ico|/versoes/', r.url) else None)
        return pg
    async def abre(self, caminho='/index.html', pg=None):
        pg = pg or self.pg; await pg.goto(self.url + caminho); await pg.evaluate('window.PASSO=40;' + ler('aud.js')); await pg.evaluate(COPIA)
        if self.fonte: await pg.evaluate("f=>{document.documentElement.style.fontSize=f+'px'}", self.fonte)
        return pg
    async def guarda(self, store):
        """Põe um histórico pronto no aparelho, antes de abrir o app."""
        await self.pg.goto(self.url + '/icon.svg'); await self.pg.evaluate('([k,v])=>localStorage.setItem(k,v)', [CHAVE, store])
    async def store(self): return json.loads(await self.pg.evaluate("localStorage.getItem('%s')" % CHAVE))
    async def js(self, codigo, arg=None, pg=None): return await (pg or self.pg).evaluate(codigo, arg)
    async def roda(self, nome): return await self.pg.evaluate(ler(nome))
    def ok(self, nome, cond, extra=''):
        self.saida.append(('ok     ' if cond else 'FALHA  ') + nome + ('' if cond else ' · ' + str(extra)[:400]))


def gerar_sessoes(logs, n):
    """Um histórico com n sessões reveladas (testes/app.js)."""
    return subprocess.run(['node', str(AQUI / 'app.js'), str(RAIZ / 'index.html'), logs, str(n)], capture_output=True, encoding='utf-8', check=True).stdout

async def telas(nav, url, l, a):
    async with Tela(nav, url, l, a) as t:
        await t.abre(); r = await t.roda('walk.js')
        t.ok(' · '.join(r), len(r) == 2); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def raros(nav, url, l, a, pronto):
    """Os estados que o roteiro das telas não alcança (testes/estados.py), sem fotos. O preparo serve às duas larguras."""
    import estados
    rs = await estados.estados(nav, url, l, a, await pronto()); ruins = [r for r in rs if not r.endswith(': ok')]
    return [('ok     ' if rs and not ruins else 'FALHA  ') + '%d estados raros a %d×%d: %d ok' % (len(rs), l, a, len(rs) - len(ruins))] + ['       ' + r for r in ruins]

async def relatorio(nav, url):
    """Primeira tela do relatório a 375×740: "Criar próximo A/B" visível, com previsão e com o aviso de outra versão."""
    async with Tela(nav, url, 375, 740) as t:
        await t.abre(); await t.roda('cenario_ab_prev.js'); m = await t.roda('medir_rel.js')
        t.ok('Criar próximo A/B em ' + m['criar'], 'visível' in m['criar'], m)
        await t.abre('/outra.html') if await regra_nova(t) else None
        m = await t.roda('medir_rel.js'); av = await t.js("!!document.querySelector('#rOutra')")
        t.ok('com o aviso de outra versão: ' + m['criar'], 'visível' in m['criar'] and av, m)
        t.ok('nada passa da borda com o aviso aberto', (await t.js("(()=>{document.querySelectorAll('#app details').forEach(d=>d.open=true);return audit('relatório')})()")).endswith(': ok')); t.ok('console sem erros', not t.erros, t.erros); return t.saida

REGRAS = [("const VERSAO = 'v", "const VERSAO = 'v9.9'; const VERSAO_REAL = 'v"), ("else if (pt.B > pt.A && pt.B > pt.nenhuma) { ramo = 'obs-B'", "else if (pt.B > pt.A + 1 && pt.B > pt.nenhuma) { ramo = 'obs-B'")]
async def regra_nova(t):
    """/outra.html: o mesmo app com a versão v9.9 e outra regra de preferência."""
    html = (RAIZ / 'index.html').read_text(encoding='utf-8')
    for de, para in REGRAS: assert html.count(de) == 1, de; html = html.replace(de, para)
    async def responde(rota): await rota.fulfill(body=html, content_type='text/html; charset=utf-8')
    await t.ctx.route('**/outra.html', responde); return True

FICHA = """async([quem,vals,pref])=>{ /* preenche e trava a ficha aberta: vals = [A, B] por eixo */
  const s=()=>JSON.parse(localStorage.getItem('%s')).sessoes.slice(-1)[0]; await tap('[data-act="livre-ok"]'); const al=s().desc.alocacao, ax=['acidez','docura','corpo','finalizacao','complexidade','limpeza'];
  for(let p=0;p<2;p++){ [...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{ e.value=vals[al[+e.dataset.pos]==='A'?0:1][ax.indexOf(e.dataset.axis)]; e.dispatchEvent(new Event('input',{bubbles:true})); }); await tap(prox()); }
  await tap(prox()); for(const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
  await tap('[data-act="ficha-ok"]'); await tap(document.querySelector('[data-pref="'+al.indexOf(pref)+'"]')); await tap('#btnTravarFicha'); return al.join(''); }""" % CHAVE
TXT = "s=>{const e=document.querySelector(s);return e?e.textContent.replace(/\\s+/g,' ').trim():''}"

async def conclusao(nav, url):
    """Conclusão gravada na tela: revelar, reabrir, ficha acrescentada, preparo, regras de outra versão, restauração."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.abre()
        await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 901'); setv('#fB','OCR 902'); setv('#fObjetivo','Mais doçura'); setv('#fMudancas','DROP mais tarde');
          while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]'); for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); }
          await tap(btn(/^Revezamento/)); await tap(btn(/^Comparação cega A\\/B/)); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
          await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-montado"]'); const p=document.querySelector('[data-act="desc-pronto"]'); if(p) await tap(p); }""")
        t.ok('antes de revelar não há conclusão gravada', 'conclusao' not in (await t.store())['sessoes'][0])
        await t.js(FICHA, ['Ana', [[6, 5, 6, 5, 6, 5], [6, 7, 6, 5, 6, 5]], 'B'])
        await t.js("""async()=>{ await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar')); }""")
        s = (await t.store())['sessoes'][0]; c = s.get('conclusao') or {}
        t.ok('revelar grava a conclusão', c.get('motivo') == 'revelacao' and c.get('chave', '').startswith('obs-B'), c)
        dec = await t.js(TXT, '#rDecisao'); t.ok('a tela mostra a gravada', dec == (c['partes']['forte'] + ' ' + c['partes']['resto']).strip() and await t.js(TXT, '#rDecMais') == c['partes']['complemento'], dec)
        t.ok('sem avisos', not await t.js("!!document.querySelector('#rOutra,#rRevista')")); t.ok('"Como cheguei" diz quando foi gravada', (await t.js(TXT, '#rGravada')).startswith('Conclusão gravada em '))
        await t.abre(); s2 = (await t.store())['sessoes'][0]; t.ok('reabrir não muda a sessão', s2 == s, [k for k in s if s.get(k) != s2.get(k)])

        # outra versão, com outra regra: avisa, mantém a gravada e só troca por escolha
        await regra_nova(t); await t.abre('/outra.html')
        t.ok('outra versão: vale a decisão gravada', await t.js(TXT, '#rDecisao') == dec); av = await t.js(TXT, '#rOutra'); t.ok('outra versão: avisa e mostra a dela', 'v9.9' in av and 'Sem preferência clara' in av, av)
        t.ok('outra versão: nada foi trocado', (await t.store())['sessoes'][0]['conclusao'] == c)
        await t.js("tap('#btnProximoAB')"); t.ok('Criar próximo A/B segue a gravada (variante OCR 902)', await t.js("document.querySelector('#fB').value") == 'OCR 902'); await t.abre('/outra.html')
        await t.js("""async()=>{ const h=document.querySelector('[data-act="home"]'); await tap(h); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); await tap('#btnConclusaoAtual'); }""")
        s3 = (await t.store())['sessoes'][0]; t.ok('trocar por escolha', s3['conclusao']['motivo'] == 'regras' and s3['conclusao']['original'] == c and (await t.js(TXT, '#rDecisao')).startswith('Sem preferência clara') and s3['atualizadaEm'] > s['atualizadaEm'])
        t.ok('o aviso sai e a história aparece', not await t.js("!!document.querySelector('#rOutra')") and 'Você escolheu as regras da v9.9' in await t.js(TXT, '#rRevista'))
        await t.abre(); t.ok('de volta à versão atual: avisa de novo, sem trocar', 'v9.9' in await t.js(TXT, '#rOutra') and (await t.store())['sessoes'][0]['conclusao'] == s3['conclusao'])
        await t.js("tap('#btnConclusaoAtual')"); t.ok('volta à leitura da versão atual', await t.js(TXT, '#rDecisao') == dec and (await t.store())['sessoes'][0]['conclusao']['original'] == c)

        # preparo destoou: revista; desmarcado: volta
        await t.guarda(json.dumps({'schema': 3, 'sessoes': [s]})); await t.abre(); await t.js("""async()=>{ if(!document.querySelector('#rDecisao')){ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); } }""")
        await t.js("async()=>{ document.querySelectorAll('#app details').forEach(d=>d.open=true); await tap('#pDestoou'); }")
        h = await t.js(TXT, '#rRevista'); t.ok('preparo destoou: conclusão revista, com o motivo', 'Preparo marcado como destoante' in h and 'a favor de OCR 902' in h, h)
        await t.js("tap('#pDestoou')"); await t.js('w(600)'); t.ok('desmarcar: volta à da revelação, sem história', not await t.js(TXT, '#rRevista') and (await t.store())['sessoes'][0]['conclusao'] == c)

        # ficha acrescentada depois de revelar
        await t.js("""async()=>{ await tap('[data-act="add-ficha-rel"]'); }""")
        passos = await t.js("""async()=>{ const R=[]; for(let i=0;i<8;i++){ R.push(document.querySelector('#app h1').textContent); if(document.querySelector('[data-act="livre-ok"]')) return R;
            const b=document.querySelector('[data-act="outra-ficha"],[data-act="desc-ver-mapa"],[data-act="desc-montado"],[data-act="desc-pronto"]'); if(!b) return R.concat('sem botão: '+[...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()).map(b=>b.dataset.act).join(',')); if(b.dataset.act==='outra-ficha') document.querySelector('#fOutroAval').value='Bruno'; await tap(b); } return R; }""")
        t.ok('acrescentar ficha chega à impressão livre: ' + ' → '.join(passos), await t.js('''!!document.querySelector('[data-act="livre-ok"]')'''), passos)
        await t.js(FICHA, ['Bruno', [[6, 7, 6, 5, 6, 5], [6, 5, 6, 5, 6, 5]], 'A']); await t.js("""async()=>{ const b=btn(/relatório/i)||document.querySelector('[data-act="ver-relatorio"]'); if(b) await tap(b); }""")
        s4 = (await t.store())['sessoes'][0]; h = await t.js(TXT, '#rRevista'); t.ok('ficha acrescentada: conclusão revista, com o motivo e a da revelação', 'Ficha acrescentada depois da revelação' in h and 'a favor de OCR 902' in h and s4['conclusao']['fatos']['fichas'] == 2, [passos, h, [f['avaliador'] for f in s4['desc']['fichas']]])
        r = await t.js("""async()=>{ let c=null; Object.defineProperty(navigator,'clipboard',{value:{writeText:x=>{c=x;return Promise.resolve();}},configurable:true}); await tap('[data-act="exp-resumo"]'); return c; }""")
        t.ok('o resumo conta a revisão', 'Conclusão revista em ' in r and 'Na revelação, em ' in r, r[-700:])

        # restauração: conclusão malformada ou com HTML não entra na tela como código
        ruim = json.loads(json.dumps(s)); ruim['id'] = 'ruim1'; ruim['conclusao']['confianca']['nivel'] = 'x" onclick="window.__xss=1'; ruim['conclusao']['confianca']['titulo'] = '<img src=x onerror="window.__xss=1">'; ruim['conclusao']['versao'] = '<b>v</b>'
        r2 = json.loads(json.dumps(s)); r2['id'] = 'ruim2'; r2['conclusao'] = {'partes': 5}
        await t.js("""async txt=>{ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); const i=document.querySelector('#fileRestaurar'), d=new DataTransfer(); d.items.add(new File([txt],'b.json',{type:'application/json'})); i.files=d.files; i.dispatchEvent(new Event('change',{bubbles:true})); await w(400); await tap('[data-act="restaurar-ok"]'); await w(100);
            for(const id of ['ruim1','ruim2']){ await tap('[data-act="home"]'); await tap('[data-act="historico"]'); await tap('[data-act="abrir"][data-id="'+id+'"]'); await w(200); } }""", json.dumps({'schema': 3, 'sessoes': [ruim, r2]}))
        st = {x['id']: x for x in (await t.store())['sessoes']}; t.ok('restauração: nada vira código', not await t.js('window.__xss')); t.ok('restauração: a malformada é gravada de novo', st['ruim2']['conclusao']['motivo'] == 'abertura' and st['ruim2']['conclusao']['chave'] == c['chave'])
        t.ok('console sem erros', not [e for e in t.erros if '/x' not in e], t.erros); return t.saida

async def series(nav, url):
    """Interromper uma série de triângulo, não saber o lado e encerrar uma série aberta na v1 também gravam a conclusão."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.abre()
        await t.js("""async()=>{ await tap('[data-act="nova"]'); setv('#fA','OCR 711'); setv('#fB','OCR 712'); setv('#fObjetivo','x'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
          for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(/^Só triângulo/)); await tap(document.querySelector('[data-nset]')); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar');
          const pri=()=>[...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]; for(let i=0;i<3;i++) await tap(pri()); await tap('.cup'); await tap('#btnConfirmar'); document.querySelectorAll('#app details').forEach(d=>d.open=true); if(!document.querySelector('[data-act="interromper"]')) { await tap('[data-act="proxima"]'); document.querySelectorAll('#app details').forEach(d=>d.open=true); }
          await tap('[data-act="interromper"]'); await tap('#intOk'); }""")
        s = (await t.store())['sessoes'][-1]; c = s.get('conclusao') or {}; t.ok('interromper a série grava "sem conclusão"', s['status'] == 'interrompida' and c.get('motivo') == 'revelacao' and c.get('chave', '').startswith('incompleta') and c['confianca']['nivel'] == 'sem-conclusao', c)
        t.ok('e a tela mostra', (await t.js(TXT, '#rDecisao')).startswith('Sem conclusão: repetir a prova cega'))
        # sozinho, com .alog reais, sem saber qual fundo estava à esquerda: a ficha fica guardada e fora da conclusão
        await t.js("()=>{ window.PAR={A:346,B:347,n1:[6,5,5,5,5,5],n2:[6,6,6,6,6,6],pref:'A',naosei:true}; }"); await t.roda('cenario_par.js'); s = (await t.store())['sessoes'][-1]
        t.ok('"Não sei qual estava à esquerda": a ficha fica guardada e fora da conclusão', len(s['desc']['fichas']) == 1 and s['conclusao']['fatos']['fichas'] == 0 and s['conclusao']['chave'].startswith('obs-sem-ficha'), s.get('conclusao'))
        await t.pg.goto(url + '/icon.svg'); v1 = json.loads(ler('legado_v1.json')); await t.js("o=>{ localStorage.clear(); Object.entries(o).forEach(([k,v])=>localStorage.setItem(k,v)); }", v1); await t.abre()
        n = (await t.store())['sessoes']; t.ok('série da v1 aberta: sem conclusão gravada', len(n) == 1 and n[0]['status'] == 'legado-aberta' and 'conclusao' not in n[0], n[:1])
        await t.js("""async()=>{ await tap(document.querySelector('[data-act="retomar"],[data-act="retomar-lista"]')); const r=document.querySelector('[role=dialog] [data-act="retomar"]'); if(r) await tap(r); await tap('[data-act="legado-encerrar"]'); await tap('#btnLegadoOk'); }""")
        s = (await t.store())['sessoes'][0]; t.ok('encerrar a série da v1 grava a conclusão', s['status'] == 'interrompida' and s['conclusao']['chave'].startswith('incompleta'), s.get('conclusao')); t.ok('os dados da v1 ficam intactos', await t.js("localStorage.getItem('triangulo_ocr_v2')") == v1['triangulo_ocr_v2'])
        t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def gravacao(nav, url, antigas):
    """Sessões de antes da v2.23 (gravadas na abertura, sem virar edição), duas abas e recarga no meio do relatório."""
    async with Tela(nav, url, 768, 1024) as t:
        await t.guarda(antigas); antes = json.loads(antigas)['sessoes']; await t.abre(); dt = await t.js("performance.getEntriesByType('navigation')[0].domContentLoadedEventEnd") / 1000; depois = (await t.store())['sessoes']
        t.ok('%d sessões antigas: todas gravadas ao abrir o app (%.1f s)' % (len(antes), dt), all(s['conclusao']['motivo'] == 'abertura' for s in depois))
        t.ok('nada mais mudou nelas (nem atualizadaEm)', all({k: v for k, v in b.items() if k != 'conclusao'} == a for a, b in zip(antes, depois)))
        await t.js("()=>{ window.__g=0; const o=Storage.prototype.setItem; Storage.prototype.setItem=function(k,v){ if(k==='%s') window.__g++; return o.call(this,k,v); }; }" % CHAVE)
        await t.js("""async()=>{ for(let i=0;i<4;i++){ await tap('[data-act="historico"]'); await tap('[data-act="home"]'); } await w(600); }"""); t.ok('navegar não grava', await t.js('window.__g') == 0)
        p2 = await t.aba(); await t.abre(pg=p2); await t.js('w(600)'); t.ok('abrir uma segunda aba não para a primeira', not await t.js("!!document.querySelector('#syncBanner')"))
        await t.js("""async()=>{ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); const f=document.querySelector('[data-bind="proximo.criterio"]'); f.value+=' (aba 1)'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(500); }""")
        # o aviso depende do evento storage, que leva até 0,3 s com o computador ocupado
        try: await p2.wait_for_selector('#syncBanner', timeout=5000); av = True
        except Exception: av = False
        t.ok('a segunda aba é avisada', av); atual = await t.js("localStorage.getItem('%s')" % CHAVE)
        await t.js("""async()=>{ await tap('[data-act="historico"]'); await tap('[data-act="abrir"]'); const f=document.querySelector('[data-bind="proximo.criterio"]'); f.value='(aba 2)'; f.dispatchEvent(new Event('change',{bubbles:true})); await w(600); }""", pg=p2)
        t.ok('e não grava por cima da primeira', await t.js("localStorage.getItem('%s')" % CHAVE) == atual and '(aba 1)' in atual); await p2.close()
        await t.js("""()=>{ const f=document.querySelector('[data-bind="proximo.mudanca"]'); f.value='texto ainda em edição'; f.dispatchEvent(new Event('input',{bubbles:true})); }"""); await t.pg.reload(); await t.js('window.PASSO=40;' + ler('aud.js'))
        t.ok('recarregar com o campo do relatório em edição não perde o texto', await t.js("""document.querySelector('[data-bind="proximo.mudanca"]').value""") == 'texto ainda em edição'); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def captura(nav, url, pagina, store):
    async with Tela(nav, url, 768, 1024) as t:
        await t.guarda(store); await t.abre(pagina); r = await t.roda('captura.js'); r['erros'] = t.erros; return r

def normaliza(r):
    """Tira o que muda de propósito: o número da versão, a conclusão gravada e os códigos novos do JSON, e a linha de quando foi gravada."""
    f = lambda x: re.sub(r'\bv2\.\d+\b', 'vX', x) if isinstance(x, str) else x
    for o in r['sess'].values():
        j = json.loads(o['json']); j['sessao'].pop('conclusao', None); j['meta'].pop('exportadoEm', None)
        for k in ('partes', 'chave', 'complementos'): j['analise']['decisao'].pop(k, None)
        for p in (j['analise']['decisao']['proximo'], j['sessao'].get('proximo') or {}): p.pop('adotavel', None)   # v2.24: só no ramo sim-ok (conferido em decide_cmp.js)
        o['json'] = json.dumps(j, ensure_ascii=False)
        o['tela'] = re.sub(r'\n*Conclusão gravada em \d\d/\d\d/\d{4}, com a v[\d.]+: não muda sozinha se as regras do app mudarem\.', '', o['tela'])
        o['campos'] = '\n'.join(sorted(o['campos'].split('\n')))   # a ordem dos campos na tela pode mudar
        for k in o: o[k] = f(o[k])
    for k in ('csvHistorico', 'historico'): r[k] = f(r[k])
    return r

def antes_do_redesenho(base):
    v = re.search(r'index_v(\d+)-(\d+)', base or ''); return bool(v) and (int(v[1]), int(v[2])) < (2, 24)
DADOS = re.compile(r'(?:OCR )?\d+(?:[.,:/]\d+)*')
def perdidos(a, b):
    """Dados (códigos e números) da tela antiga que não estão na nova. Serve para versões com desenhos diferentes: o texto e a ordem mudam, os dados não."""
    dia = lambda d, m, a: '%d %s %s' % (int(d), 'jan fev mar abr mai jun jul ago set out nov dez'.split()[int(m) - 1], a)
    datas = lambda x: re.sub(r'\b(\d\d)/(\d\d)/(\d{4})\b', lambda m: dia(*m.groups()), re.sub(r'\b(\d{4})-(\d\d)-(\d\d)(?:[ T](\d\d:\d\d)(?::\d\d)?)?', lambda m: dia(m[3], m[2], m[1]) + (', ' + m[4] if m[4] else ''), re.sub(r'\b(\d\d:\d\d):\d\d\b', r'\1', x)))
    a = a.replace('Escala OCR própria de intensidade (1–10)', '')   # legenda, não dado: sem ficha, a v2.24 não a mostra
    a = re.sub(r'e mais \d+', '', a)   # a contagem do que a tela antiga escondia; a nova mostra os itens
    novos = set(DADOS.findall(datas(b).replace('\xa0', ' '))); return sorted({x for x in DADOS.findall(datas(a).replace('\xa0', ' ')) if x not in novos})

async def comparar(nav, url, base, store):
    """As mesmas sessões na versão antiga e na atual: tela inteira do relatório, campos, resumo, CSV, .md, JSON e Histórico.
    Entre versões de antes e de depois do redesenho (v2.24), as exportações continuam iguais letra por letra e a tela é conferida pelos dados."""
    A, B = await asyncio.gather(captura(nav, url, '/' + base, store), captura(nav, url, '/index.html', store)); saida, dif = [], []
    na, nb = A.pop('conclusoes'), B.pop('conclusoes'); ea, eb = A.pop('erros'), B.pop('erros'); A, B = normaliza(A), normaliza(B)
    def cmp(nome, a, b):
        if a == b: return
        i = next((i for i, (x, y) in enumerate(zip(a or '', b or '')) if x != y), min(len(a or ''), len(b or ''))); dif.append(nome + ': «' + (a or '')[max(0, i - 80):i + 80].replace('\n', '⏎') + '» × «' + (b or '')[max(0, i - 80):i + 80].replace('\n', '⏎') + '»')
    outro = antes_do_redesenho(base)
    def tela(nome, a, b):
        if not outro: return cmp(nome, a, b)
        p = perdidos(a, b)
        if p: dif.append(nome + ': sem ' + ', '.join(p[:12]))
    for k in A['sess']: [(tela if c == 'tela' else cmp)(k + ' ' + c, A['sess'][k][c], B['sess'][k][c]) for c in A['sess'][k]]
    cmp('CSV do histórico', A['csvHistorico'], B['csvHistorico'])
    if not outro: cmp('Histórico', A['historico'], B['historico'])   # no redesenho a linha da sessão passou a ter a conclusão; o CSV acima garante os dados
    n = len(A['sess']); saida.append(('ok     ' if not dif and n == len(B['sess']) and n else 'FALHA  ') + '%d sessões × (tela, campos, decisão, resumo, CSV, .md, JSON) + Histórico: %s' % (n, 'iguais' if not dif else '%d diferenças' % len(dif)))
    saida += ['       ' + d for d in dif[:8]]; saida.append(('ok     ' if not ea + eb else 'FALHA  ') + 'console sem erros' + ('' if not ea + eb else ' · ' + str((ea + eb)[:3]))); return saida

NOVA = """async([a,b,modo])=>{ await tap('[data-act="nova"]'); setv('#fA',a); setv('#fB',b); setv('#fObjetivo','Mais doçura'); setv('#fMudancas','DROP mais tarde'); while(document.querySelector('[data-act="rm-aval"]')) await tap('[data-act="rm-aval"]');
  for(const n of ['Ana','Bruno']){ setv('#fAval',n); await tap('#btnAddAval'); } await tap(btn(/^Revezamento/)); await tap(btn(new RegExp('^'+modo))); const ns=document.querySelector('[data-nset]'); if(ns) await tap(ns); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await tap('#btnTravar'); }"""
PRIMARIO = "async n=>{ for(let i=0;i<n;i++) await tap([...document.querySelectorAll('#app .btn.primary')].filter(x=>x.checkVisibility())[0]); }"

async def atualizar(nav, url, base):
    """De uma versão antiga para a atual, no mesmo aparelho: sessão revelada com .alog, série de triângulo e configuração pela metade."""
    async with Tela(nav, url, 375, 740) as t:
        await t.abre('/' + base); await t.js(NOVA, ['OCR 349', 'OCR 350', 'Comparação cega A/B'])
        await t.js("""async()=>{ await tap('[data-act="desc-ver-mapa"]'); await tap('[data-act="desc-montado"]'); await tap('[data-act="desc-pronto"]'); }"""); await t.js(FICHA, ['Ana', [[6, 5, 6, 5, 6, 5], [6, 7, 6, 5, 6, 5]], 'B'])
        await t.js("""async()=>{ await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar')); document.querySelectorAll('#app details').forEach(d=>d.open=true);
          await put('OCR 349.alog','A','sessao'); await tap('#alogAplicar'); await put('OCR 350.alog','B','sessao'); await tap('#alogAplicar'); }""")
        le = lambda: t.js("()=>['rDecisao','rDecMais','rAtencao'].map(i=>document.getElementById(i)).map(e=>e?e.textContent.replace(/\\s+/g,' ').trim():'')"); dec = await le()
        await t.js("tap('[data-act=\"home\"]')"); await t.js(NOVA, ['OCR 711', 'OCR 712', 'Só triângulo']); await t.js(PRIMARIO, 3); await t.js("async()=>{ await tap('.cup'); await tap('#btnConfirmar'); }")
        await t.js("""async()=>{ await tap('[data-act="home"]'); await tap('[data-act="nova"]'); setv('#fA','OCR 777'); setv('#fObjetivo','objetivo pela metade'); await w(600); }"""); antes = (await t.store())['sessoes']; versao = await t.js("document.querySelector('meta[name=\"ocr-build\"]').content")
        await t.abre(); depois = (await t.store())['sessoes']; sem = lambda s: {k: v for k, v in s.items() if k != 'conclusao'}; igual = lambda a, b: sem(a) == sem(b) and a.get('conclusao', b.get('conclusao')) == b.get('conclusao')
        t.ok('da %s: as %d sessões chegam iguais' % (versao, len(antes)), len(antes) == 2 and all(igual(a, b) for a, b in zip(antes, depois)), [[k for k in b if a.get(k) != b[k]] for a, b in zip(antes, depois)]); t.ok('só a revelada ganha a conclusão gravada', [('conclusao' in x) for x in depois] == [True, False])
        t.ok('a configuração pela metade volta', await t.js("document.querySelector('#fObjetivo').value") == 'objetivo pela metade' and await t.js("document.querySelector('#fA').value") == 'OCR 777')
        await t.js("""async()=>{ await tap('[data-act="home"]'); const d=btn(/^Descartar/); if(d) await tap(d); await tap('[data-act="historico"]'); await tap(document.querySelector('[data-act="abrir"][data-id="'+JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes[0].id+'"]')); }"""); d2 = await le()
        t.ok('a decisão é a mesma, com o aviso do .alog', d2[1:] == dec[1:] and (not perdidos(dec[0], d2[0]) if antes_do_redesenho(base) else d2[0] == dec[0]) and 'Atenção: os .alog' in dec[2], [dec, d2]); t.ok('sem aviso de regra nova nem de revisão', not await t.js("!!document.querySelector('#rOutra,#rRevista')"))
        await t.js("""async()=>{ await tap('[data-act="home"]'); await tap(document.querySelector('[data-act="retomar"],[data-act="retomar-lista"]')); const r=document.querySelector('[role=dialog] [data-act="retomar"]'); if(r) await tap(r); }"""); await t.js(PRIMARIO, 3); await t.js("async()=>{ await tap('.cup'); await tap('#btnConfirmar'); }")
        n = len((await t.store())['sessoes'][1]['tri']['rodadas']); t.ok('a série de triângulo continua de onde parou', n == 2, n); t.ok('console sem erros', not t.erros, t.erros); return t.saida

async def principal(logs, base, quais):
    Servidor.logs = logs; srv = Fila(('127.0.0.1', 0), functools.partial(Servidor, directory=str(RAIZ))); threading.Thread(target=srv.serve_forever, daemon=True).start()
    url = 'http://127.0.0.1:%d' % srv.server_address[1]; gerar = lambda n: gerar_sessoes(logs, n)
    async with async_playwright() as pw:
        nav = await pw.chromium.launch(channel='msedge'); preparo = []
        async def pronto():
            import estados
            if not preparo: preparo.append(asyncio.ensure_future(estados.preparar(nav, url, logs)))
            return await preparo[0]
        import acesso, semrede
        R = {'semrede': lambda: semrede.roteiro(nav), 'acesso': lambda: acesso.semantica(nav, url), 'teclado390': lambda: acesso.teclado(nav, url, 390, 844), 'teclado768': lambda: acesso.teclado(nav, url, 768, 1024), 'telas768': lambda: telas(nav, url, 768, 1024), 'telas320': lambda: telas(nav, url, 320, 640), 'estados768': lambda: raros(nav, url, 768, 1024, pronto), 'estados320': lambda: raros(nav, url, 320, 640, pronto), 'relatorio': lambda: relatorio(nav, url), 'conclusao': lambda: conclusao(nav, url), 'gravacao': lambda: gravacao(nav, url, gerar(40)), 'series': lambda: series(nav, url)}
        if base: R['comparar'] = lambda: comparar(nav, url, base, gerar(48)); R['atualizar'] = lambda: atualizar(nav, url, base)
        async def um(nome):
            t0 = time.time()
            try: s = await R[nome]()
            except Exception as e: s = getattr(e, 'saida', []) + ['FALHA  ' + type(e).__name__ + ': ' + str(e)[:900]]
            return nome, s, time.time() - t0
        nomes = quais or list(R); res = await asyncio.gather(*[um(n) for n in nomes if n != 'semrede'])
        if 'semrede' in nomes: res.append(await um('semrede'))   # abre outros navegadores e mede tempo: sozinho, depois dos outros
        await nav.close()
    ruins = 0
    for nome, s, dt in res:
        print('== %s (%.0f s)' % (nome, dt)); [print('  ' + x) for x in s]; ruins += sum(x.startswith('FALHA') for x in s)
    print('TUDO OK' if not ruins else '%d FALHA(S)' % ruins); return 1 if ruins else 0

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); a = sys.argv[1:]; base = None
    if '--base' in a: i = a.index('--base'); base = a[i + 1]; del a[i:i + 2]
    sys.exit(asyncio.run(principal(a[0], base, a[1:])))

"""O que aparece desenhado em porcentagem bate com a conta, refeita aqui sem usar a do app.

planos: cada plano do triângulo diz a regra que trava (com quantos acertos conclui) e mostra a chance de chegar a uma conclusão numa régua de 0 a 100 %, no mesmo lugar e do mesmo comprimento em todos, com a marca de 80 %; a condição está
escrita uma vez, acima deles, e no nome de cada botão, para quem ouve a tela; antes de escolher, a linha de baixo diz com quantas tríades se chega a 80 % e quanto isso custa.
distinguidores: no relatório, o ponto é a estimativa de pd e a faixa vai até o limite de 95 % (unilateral): dele até 100 % quando houve diferença, de 0 até ele quando não houve.
"""
import asyncio, math, re

def cauda(n, k, p): return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(max(k, 0), n + 1))
def critico(n): return next(x for x in range(n + 2) if cauda(n, x, 1 / 3) <= .05)
def detecta(n): return cauda(n, critico(n), 2 / 3)
def maximo(n, pd):
    """até quantos acertos ainda se conclui semelhança; -1 quando nem zero basta"""
    k = -1
    while 1 - cauda(n, k + 2, pd + (1 - pd) / 3) <= .05: k += 1
    return k
def conclui(n, pd): k = maximo(n, pd); return 0 if k < 0 else 1 - cauda(n, k + 1, 1 / 3)
def regra_dif(n): return 'detecta com %d acertos' % critico(n)
def regra_sim(n, pd): k = maximo(n, pd); return 'não permite concluir semelhança com pd ≤ %d %%' % round(pd * 100) if k < 0 else 'conclui com nenhum acerto' if k == 0 else 'conclui com até %d acerto%s' % (k, '' if k == 1 else 's')
def pct(v): return '%d %%' % math.floor(100 * v + .5)   # como o app: 62,5 vira 63
def limite(n, x, baixo):
    """limite unilateral exato de 95 % para a proporção de acertos, levado a pd e cortado em 0 a 1"""
    a, b = 0., 1.
    for _ in range(60):
        m = (a + b) / 2; passou = cauda(n, x, m) > .05 if baixo else 1 - cauda(n, x + 1, m) < .05
        a, b = (a, m) if passou else (m, b)
    return min(1, max(0, (3 * a - 1) / 2))

# contraste entre duas partes do desenho, nas cores que a página usa: o que precisa ser visto para ler a régua tem pelo menos 3 para 1 (WCAG 1.4.11)
TOM = r"""const tom=(p,q)=>{ const L=e=>{ const v=getComputedStyle(e).backgroundColor.match(/[\d.]+/g).slice(0,3).map(x=>{ x/=255; return x<=.04045?x/12.92:((x+.055)/1.055)**2.4; }); return .2126*v[0]+.7152*v[1]+.0722*v[2]; }, a=L(p), b=L(q); return +((Math.max(a,b)+.05)/(Math.min(a,b)+.05)).toFixed(2); };"""
VE = r"""()=>{ """ + TOM + r""" const tx=e=>e?e.textContent.replace(/\s+/g,' ').trim():'', g=document.querySelector('[aria-label="Plano do triângulo"]'), caixa=g.closest('.campo')||g.parentElement;
  return { tudo:caixa.innerText.replace(/\s+/g,' '), antes:[...caixa.querySelectorAll('p')].filter(p=>p.compareDocumentPosition(g)&4).map(tx), depois:[...caixa.querySelectorAll('p')].filter(p=>p.compareDocumentPosition(g)&2).map(tx),
    planos:[...g.querySelectorAll('[data-nset]')].map(b=>{ const c=b.querySelector('.pc'), r=c&&c.getBoundingClientRect(), f=c&&c.querySelector('u').getBoundingClientRect(), m=c&&c.querySelector('b').getBoundingClientRect();
      return { n:+b.dataset.nset, marcado:b.getAttribute('aria-pressed')==='true', nome:tx(b), visto:b.innerText.replace(/\s+/g,' '), x:c&&Math.round(r.left), larg:c&&Math.round(r.width), cheio:c&&f.width/r.width, do0:c&&Math.abs(f.left-r.left)<1, marca:c&&(m.left+m.width/2-r.left)/r.width, muda:c&&!c.closest('[aria-hidden]'), tons:c?[tom(c.querySelector('u'),c),tom(c.querySelector('b'),c)]:[] }; }) }; }"""


async def planos(nav, url, Tela):
    async def um(l, a, fonte=None):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; await t.abre(); await t.js("async()=>{ await tap('[data-act=\"nova\"]'); setv('#fAval','Ana'); await tap('#btnAddAval'); await tap(btn(/^Revezamento/)); await tap(btn(/^Só triângulo/)); }"); ruins = {k: [] for k in ('conta', 'regra', 'tons', 'mesma', 'condicao', 'oitenta', 'nada')}

            async def confere(nome, k, chance, regra, se, frase):
                v = await t.js(VE); P = v['planos']
                for p in P:
                    c = chance(p['n']); escrito = pct(c) + ' de chance'
                    if p['cheio'] is None or abs(p['cheio'] - c) > .006 or not p['do0'] or escrito not in p['visto'].replace('\xa0', ' '): ruins['conta'].append((nome, p['n'], round(c, 3), p['cheio'], p['visto'][-60:]))
                    if not p['visto'].replace('\xa0', ' ').strip().endswith(' ' + regra(p['n'])): ruins['regra'].append((nome, p['n'], regra(p['n']), p['visto'][-60:]))
                    if min(p['tons'], default=0) < 3: ruins['tons'].append((nome, p['tons']))
                    if escrito + ' ' + se not in p['nome'].replace('\xa0', ' ') or p['muda']: ruins['condicao'].append((nome, p['nome'][-80:]))
                if any(p['larg'] is None for p in P) or len({(p['x'], p['larg']) for p in P}) != 1 or P[0]['larg'] < 100 or any(abs(p['marca'] - .8) > .012 for p in P): ruins['mesma'].append((nome, [(p['x'], p['larg'], p['marca']) for p in P]))
                if len([x for x in v['antes'] if frase in x]) != 1 or v['tudo'].count(frase) != 1: ruins['condicao'].append((nome, v['antes']))
                m = [re.search(r'80 % de chance, (\d+) tríades: (\d+) xícaras', x.replace('\xa0', ' ')) for x in v['depois']]; m = [x for x in m if x]; certo = next((n for n in range(math.ceil(6 / k) * k, 91, k) if chance(n) >= .8), None)
                if certo is None and not any('90 tríades' in x.replace('\xa0', ' ') for x in v['depois']) or certo and (len(m) != 1 or (int(m[0][1]), int(m[0][2])) != (certo, 3 * certo)): ruins['oitenta'].append((nome, certo, v['depois']))
                if any(p['marcado'] for p in P): ruins['nada'].append((nome, [p['n'] for p in P if p['marcado']]))

            dif = ('se metade distinguisse', 'se metade dos provadores distinguisse'); sim = ('se forem iguais', 'se as torras forem iguais')
            await confere('diferença, 1 pessoa', 1, detecta, regra_dif, *dif)
            for i, n in enumerate(('Bruno', 'Carla'), 2): await t.js("async n=>{ setv('#fAval',n); await tap('#btnAddAval'); }", n); await confere('diferença, %d pessoas' % i, i, detecta, regra_dif, *dif)
            await t.js("tap(btn(/^Semelhança/))")
            for pd in (.2, .25, .3, .35): await t.js("p=>tap('[data-pdmax=\"'+p+'\"]')", str(pd)); await confere('semelhança, pd %d %%' % (pd * 100), 3, lambda n: conclui(n, pd), lambda n: regra_sim(n, pd), *sim)
            for q, diz in (('conta', 'a régua e o número de cada plano são a chance calculada'), ('regra', 'a regra de cada plano diz com quantos acertos ele conclui'), ('tons', 'a faixa e a marca se destacam do trilho, 3 para 1'), ('mesma', 'as réguas começam no mesmo ponto, têm o mesmo comprimento e a marca de 80 %'), ('condicao', 'a condição está escrita uma vez, acima dos planos, e no nome de cada um'), ('oitenta', 'com quantas tríades se chega a 80 %: o primeiro múltiplo que chega, com o custo'), ('nada', 'nenhum plano vem marcado')): t.ok('%d×%d%s: %s' % (l, a, ' com letra a 200 %' if fonte else '', diz), not ruins[q], ruins[q][:3])
            await t.js("tap(document.querySelector('[data-nset]'))"); v = await t.js(VE); t.ok('escolhido o plano, vale a explicação dele, e não a dos 80 %', v['planos'][0]['marcado'] and not any('80 % de chance,' in x.replace('\xa0', ' ') for x in v['depois']), v['depois']); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(um(390, 844), um(1024, 768), um(390, 844, 32)), [])


PD = r"""()=>{ """ + TOM + r""" const e=document.querySelector('.pd'); if(!e) return null; for(let d=e;d;d=d.parentElement) if(d.tagName==='DETAILS') d.open=true; const r=e.querySelector('.pc').getBoundingClientRect(), f=e.querySelector('u').getBoundingClientRect(), i=e.querySelector('i').getBoundingClientRect(), pos=x=>(x-r.left)/r.width;
  return { ponto:pos(i.left+i.width/2), de:pos(f.left), ate:pos(f.right), marcas:[...e.querySelectorAll('b')].map(b=>{ const q=b.getBoundingClientRect(); return [b.dataset.n, pos(q.left+q.width/2)]; }), muda:!!e.closest('[aria-hidden=true]'), tons:[['faixa','u','.pc'],['ponto sobre a faixa','i','u'],['ponto','i','.pc'],['marca','b','.pc']].map(([n,p,q])=>[n,tom(e.querySelector(p),e.querySelector(q))]), cabe:i.left>=0&&i.right<=innerWidth&&r.width>=200, texto:e.nextElementSibling.textContent.replace(/\s+/g,' ') }; }"""


async def distinguidores(nav, url, Tela, sessoes):
    async def um(l, a, fonte=None):
        async with Tela(nav, url, l, a) as t:
            t.fonte = fonte; await t.guarda(sessoes); await t.abre()
            casos = await t.js("()=>{ const vistos={}; for(const s of JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes){ const st=s.modulos.tri&&OCR.triStats(s); if(st&&st.valid) vistos[[st.valid,st.hits,!!st.sim,st.complete]]=vistos[[st.valid,st.hits,!!st.sim,st.complete]]||{id:s.id,n:st.valid,x:st.hits,sim:!!st.sim,inteira:st.complete}; } return Object.values(vistos); }")
            ruins = {k: [] for k in ('conta', 'tons', 'marcas', 'texto', 'parcial')}; sig = 0
            for c in casos:
                await t.js("async id=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); document.querySelectorAll('details[data-mes]').forEach(d=>{ if(!d.open) d.querySelector('summary').click(); }); await w(40); await tap('[data-act=\"abrir\"][data-id=\"'+id+'\"]'); }", c['id']); v = await t.js(PD); q = (c['n'], c['x'], c['sim'])
                if not c['inteira']:
                    if v: ruins['parcial'].append(q)
                    continue
                n, x = c['n'], c['x']; pd = min(1, max(0, (3 * x / n - 1) / 2)); det = x >= critico(n); sig += det; baixo, alto = limite(n, x, True), limite(n, x, False); de, ate, lim = (baixo, 1, baixo) if det else (0, alto, alto)
                if not v or max(abs(v['ponto'] - pd), abs(v['de'] - de), abs(v['ate'] - ate)) > .006: ruins['conta'].append((q, [round(k, 3) for k in (pd, de, ate)], v and [round(v[k], 3) for k in ('ponto', 'de', 'ate')])); continue
                if any(k[1] < 3 for k in v['tons']): ruins['tons'].append((q, [k for k in v['tons'] if k[1] < 3]))
                if [m[0].replace('\xa0', ' ') for m in v['marcas']] != ['0', '25', '35', '100 %'] or any(abs(m[1] - k) > .008 for m, k in zip(v['marcas'], (0, .25, .35, 1))) or not v['cabe']: ruins['marcas'].append((q, v['marcas'], v['cabe']))
                if not v['muda'] or not all(pct(k) in v['texto'].replace('\xa0', ' ') for k in (pd, lim)): ruins['texto'].append((q, v['texto'][:120]))
            nome = '%d×%d%s: ' % (l, a, ' com letra a 200 %' if fonte else ''); t.ok(nome + 'séries com e sem diferença para conferir', sig >= 2 and len(casos) - sig >= 3, casos)
            for k, diz in (('conta', 'o ponto é a estimativa, e a faixa vai até o limite de 95 %'), ('tons', 'a faixa, o ponto e as marcas se destacam, 3 para 1'), ('marcas', 'as marcas estão em 0, 25, 35 e 100 %, e nada sai da tela'), ('texto', 'o parágrafo ao lado diz os mesmos números, e o desenho não é lido em voz alta'), ('parcial', 'série incompleta não ganha régua')): t.ok(nome + diz, not ruins[k], ruins[k][:3])
            t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return sum(await asyncio.gather(um(390, 844), um(1440, 900), um(320, 568, 32)), [])

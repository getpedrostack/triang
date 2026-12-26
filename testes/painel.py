"""O registro do painel de torra junto do .alog, e o 1º crack na mesma régua (v2.34): dos arquivos escolhidos ao relatório e às exportações.

A conta (régua, RoR, repique, calor, junção) está em testes/regua.js, contra os arquivos reais. Aqui é o uso: quatro arquivos de uma vez, o registro que chega depois, a escolha errada e o backup estragado.
As notas da ficha são inventadas para o teste; os dados de torra são os da 371 e da 372.
"""
import json, re
from primeirouso import todos

RA, RB = 'registros_painel/OCR_371_25-12-2026-1.md', 'registros_painel/OCR_372_25-12-2026-1.md'
TX = "()=>document.querySelector('#app').innerText.replace(/\\xa0/g,' ')"
CAIXA = "()=>document.querySelector('.modal .box').innerText.replace(/\\xa0/g,' ')"
PROVA = """async()=>{ const s=()=>JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], ax=['acidez','docura','corpo','finalizacao','complexidade','limpeza'], vals={A:[6,5,5,5,5,6],B:[5,7,6,6,5,5]};
  setv('#fObjetivo','Mais doçura no coado'); setv('#fMudancas','fim mais longo'); await dobras(); await tap(btn(/^Embaralhar/)); await tap(btn(/^Comparação cega/)); [...document.querySelectorAll('#app input[type=checkbox]')].filter(e=>e.checkVisibility()&&!e.checked).forEach(c=>c.click()); await w(80); await tap('#btnTravar'); await tap('#btnDescMontado'); await tap('#btnLivreOk'); const al=s().desc.alocacao;
  for(let p=0;p<2;p++){ [...document.querySelectorAll('#app input[type=range]')].filter(e=>e.checkVisibility()).forEach(e=>{ e.value=vals[al[+e.dataset.pos]][ax.indexOf(e.dataset.axis)]; e.dispatchEvent(new Event('input',{bubbles:true})); }); await tap(prox()); }
  await tap(prox()); for(const b of [...document.querySelectorAll('#app button')].filter(b=>b.checkVisibility()&&/Nenhum percebido/.test(b.textContent))) await tap(b);
  await tap('[data-act="ficha-ok"]'); await tap(document.querySelector('[data-pref="'+al.indexOf('B')+'"]')); await tap('#btnTravarFicha'); await tap('[data-lado]'); await tap('#btnLadoOk'); await tap('[data-act="revelar"]'); await tap([...document.querySelectorAll('[role=dialog] button')].find(b=>b.textContent.trim()==='Revelar')); await w(300); await dobras(); }"""
# o que a tela mostra de cada linha da tabela, e o que a análise calculou
LINHAS = r"""()=>Object.fromEntries([...document.querySelectorAll('#torraAB tr')].map(r=>[...r.children].map(c=>c.innerText.replace(/\xa0/g,' ').trim())).filter(c=>c.length>2).map(c=>[c[0],c.slice(1)]))"""
DIFS = "()=>{ const s=JSON.parse(localStorage.getItem('triangulo_ocr_v3')).sessoes.slice(-1)[0], D=OCRAN.difsTorra(s); return { regua:D.regua, itens:Object.fromEntries(D.itens.map(i=>[i.k,i])), chave:s.conclusao&&s.conclusao.chave, dec:s.conclusao&&s.conclusao.partes }; }"
EXPORTA = """async()=>{ const o={}, oc=URL.createObjectURL, ac=HTMLAnchorElement.prototype.click; let b=null; URL.createObjectURL=x=>{ b=x; return oc.call(URL,x); }; HTMLAnchorElement.prototype.click=function(){}; const cb=navigator.clipboard&&navigator.clipboard.writeText; let c=''; if(navigator.clipboard) navigator.clipboard.writeText=async t=>{ c=t; };
  for(const [k,a] of [['json','exp-json'],['md','exp-md'],['resumo','exp-resumo']]){ const e=document.querySelector('[data-act="'+a+'"]'); if(!e){ o[k]=null; continue; } b=null; c=''; await tap(e); o[k]=b?await b.text():c; } URL.createObjectURL=oc; HTMLAnchorElement.prototype.click=ac; if(navigator.clipboard) navigator.clipboard.writeText=cb; return o; }"""

def ajustes(md):
    """os ajustes de gás de um registro, contados à parte: até o DROP, sem os retirados e sem repetir o mesmo valor"""
    r = json.loads(re.findall(r'```json\s*(.*?)```', md, re.S)[-1])['registro']; v = [x['v'] for x in sorted(r['ctrl']['log'], key=lambda x: x['t']) if x['canal'] == 'gas' and x['t'] <= r['marks']['drop'] and not x.get('retirado') and not x.get('naoFeito')]
    return ['%g' % x for i, x in enumerate(v) if not i or v[i - 1] != x]
def em_ordem(txt, vals):
    for v in vals:
        m = re.search(r'(?<![\d,])' + re.escape(v.replace('.', ',')) + r'(?![\d,])', txt)
        if not m: return False
        txt = txt[m.end():]
    return True

async def painel(nav, url, Tela):
    async def quatro():
        async with Tela(nav, url, 768, 1024) as t:
            await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); await t.js("l=>put(l,'A')", ['OCR 372.alog', RA, 'OCR 371.alog', RB]); a = await t.js(CAIXA); au = await t.js("audit('prévia de A')"); await t.js("tap('#alogAplicar')"); await t.js('w(300)'); b = await t.js(CAIXA); au2 = await t.js("audit('prévia de B')"); await t.js("tap('#alogAplicar')"); await t.js('w(300)')
            t.ok('quatro arquivos de uma vez: uma prévia por torra, cada uma com o próprio registro, a mais antiga em A', 'OCR 371.alog' in a and 'OCR 372.alog' in b and all('com o registro' in x for x in (a, b)), [a[:200], b[:200]]); t.ok('as duas prévias cabem', au.endswith(': ok') and au2.endswith(': ok'), [au, au2])
            c = await t.js("()=>[...document.querySelectorAll('.alog-lido')].map(e=>e.innerText.replace(/\\xa0/g,' '))"); t.ok('a configuração diz o que foi lido', len(c) == 2 and all('+ painel' in x for x in c) and [re.search(r'\d+', x)[0] for x in c] == ['371', '372'], c)
            await t.js(PROVA); D = await t.js(DIFS); L = await t.js(LINHAS); I = D['itens']; fc = [v for k, v in L.items() if k.startswith('1º crack')]; num = lambda x: float(re.search(r'[+−-]?\d+(?:,\d+)?', x)[0].replace('−', '-').replace(',', '.'))
            t.ok('com o 1º crack ouvido nas duas, a régua é a hora ouvida e a tela não avisa nada', D['regua']['tipo'] == 'ouvido' and not await t.js("()=>!!document.querySelector('#rRegua')"), D['regua']); t.ok('o desenvolvimento da tela é o da análise, sem os 56 s que a marca do Artisan dava', abs(I['dev']['d'] - 38.9) < .3 and any('38,9' in ' '.join(v) or '39' in ' '.join(v) for k, v in L.items() if k.startswith('Desenvolvimento')), [I['dev'], [v for k, v in L.items() if k.startswith('Desenv')]])
            cv = await t.js("()=>{ const e=document.querySelector('#rCurva'); return e&&{ linhas:e.querySelectorAll('svg .cv-A:not(.cv-p),svg .cv-B:not(.cv-p)').length, frases:[...e.querySelectorAll('.linhas > *')].map(x=>x.innerText.replace(/\\xa0/g,' ')), n:e.querySelector('.cv-n').textContent, nan:/NaN|undefined|null/.test(e.innerHTML) }; }")
            t.ok('o desenho do RoR: uma linha por torra, a frase de cada uma e o ponto comum', cv and cv['linhas'] == 2 and len(cv['frases']) == 2 and cv['n'] == '1º crack' and not cv['nan'] and all('No 1º crack' in f or '1º crack' in f for f in cv['frases']), cv)
            r = await t.js("audit('relatório com os registros')"); t.ok('o relatório cabe', r.endswith(': ok'), r)
            o = await t.js(EXPORTA); j = json.loads(o['json']); an = j['analise'].get('torra'); fr = [f.split(':', 1)[1].strip().rstrip('.') for f in cv['frases']]; t.ok('o JSON leva a régua e o RoR de cada torra', an['regua']['tipo'] == 'ouvido' and {'fc', 'dev', 'rorFc', 'repique'} <= {i['k'] for i in an['itens']}, an); t.ok('o resumo e a nota levam a mesma frase da tela', all(f in o[k].replace('\xa0', ' ') for k in ('resumo', 'md') for f in fr), [fr, re.findall(r'RoR em volta.*', o['resumo'] or '')]); t.ok('nenhum nome de produtor vem do registro', 'origem' not in json.dumps(j['sessao']['torra']['A']['importado'].get('painel', {})), j['sessao']['torra']['A']['importado'].get('painel'))
            peso = [len(json.dumps(j['sessao']['torra'][L]['importado'], ensure_ascii=False)) for L in 'AB']; t.ok('cada torra pesa menos de 9 mil letras', max(peso) < 9000, peso)
            # o mesmo backup, com a curva de A estragada: a importação de A sai, com aviso, e a sessão entra
            s = json.loads(json.dumps(j['sessao'])); s['id'] = 'estragada'; s['torra']['A']['importado']['curva']['ror'][2] = '<img src=x onerror=window.PEGOU=1>'; s['torra']['B']['importado']['unidade'] = '<img src=x onerror=window.PEGOU=1>'
            await t.js("async()=>{ await tap('[data-act=\"home\"]'); await tap('[data-act=\"historico\"]'); }"); await t.pg.set_input_files('#fileRestaurar', files=[{'name': 'b.json', 'mimeType': 'application/json', 'buffer': json.dumps({'schema': 3, 'sessoes': [s]}).encode('utf-8')}]); await t.pg.wait_for_selector('#restOk'); av = await t.js(CAIXA); await t.js("tap('#restOk')"); await t.js('w(500)')
            st = next(x for x in (await t.store())['sessoes'] if x['id'] == 'estragada'); t.ok('curva estragada num backup: a prévia avisa e só aquela importação fica de fora', '.alog' in av and 'importado' not in st['torra']['A'] and st['torra']['B'].get('importado'), av[:400])
            await t.js("tap('[data-act=\"abrir\"][data-id=\"estragada\"]')"); await t.js("dobras()"); t.ok('o relatório dela abre, e nenhum código do arquivo roda', '371' in await t.js(TX) and not await t.js("()=>!!window.PEGOU||!!document.querySelector('#app img[src=x]')")); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def depois():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); await t.js("()=>put('OCR 371.alog','A')"); p = await t.js(CAIXA); t.ok('.alog sem os ajustes de gás convida a juntar o registro', 'não traz os ajustes de gás' in p, p[:500]); await t.js("tap('#alogAplicar')"); await t.js("()=>put('OCR 372.alog','B')"); await t.js("tap('#alogAplicar')"); await t.js(PROVA)
            a = await t.js(DIFS); r = await t.js("()=>(document.querySelector('#rRegua')||{innerText:''}).innerText.replace(/\\xa0/g,' ')"); t.ok('marcas de tipos diferentes: as duas contam ao passar de 205 °C, e a tela diz', a['regua']['tipo'] == 'passa' and '205 °C' in r, [a['regua'], r]); t.ok('e o desenho aponta a temperatura, não o 1º crack', await t.js("()=>document.querySelector('#rCurva .cv-n').textContent.replace(/\\xa0/g,' ')") == '205 °C')
            for L, m in (('A', RA), ('B', RB)): await t.js("([m,l])=>put(m,l,'sessao')", [m, L]); await t.js("tap('#alogAplicar')"); await t.js('w(300)')
            await t.js('dobras()'); b = await t.js(DIFS); t.ok('o registro juntado no relatório muda a régua para a hora ouvida', b['regua']['tipo'] == 'ouvido' and not await t.js("()=>!!document.querySelector('#rRegua')"), b['regua']); t.ok('e não muda a decisão', b['dec']['acao'] == a['dec']['acao'] and b['chave'].split('|')[0] == a['chave'].split('|')[0], [a['chave'], b['chave']])
            g = next(v for k, v in (await t.js(LINHAS)).items() if k.startswith('Gás')); q = [ajustes(await t.js("m=>fetch('/logs/'+m).then(r=>r.text())", m)) for m in (RA, RB)]; t.ok('todos os ajustes de gás dos dois registros entram na comparação, na ordem (%d e %d)' % (len(q[0]), len(q[1])), min(map(len, q)) > 4 and all(em_ordem(g[i], q[i]) for i in (0, 1)), [q, g]); r = await t.js("audit('relatório, registro depois')"); t.ok('o relatório cabe no celular', r.endswith(': ok'), r); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    async def errados():
        async with Tela(nav, url, 390, 844) as t:
            await t.abre(); await t.js("tap('[data-act=\"nova\"]')"); casos = [('só o registro', [RA], r'Falta o \.alog'), ('registro de outra torra', ['OCR 371.alog', RB], r'371'), ('três torras', ['OCR 340.alog', 'OCR 341.alog', 'OCR 342.alog'], r'Arquivos demais'), ('nem .alog nem registro', ['_README.md'], r'não|registro')]
            for nome, l, quer in casos:
                await t.js("l=>put(l,'A')", l); x = await t.js(CAIXA); r = await t.js("n=>audit(n)", nome); t.ok('%s: a janela explica e cabe' % nome, bool(re.search(quer, x)) and r.endswith(': ok') and not re.search(r'undefined|NaN|\[object', x), [x[:300], r]); await t.js("tap(document.querySelector('.modal [data-act=\"fechar\"]'))"); await t.js('w(200)')
            t.ok('nada entrou na configuração', not await t.js("()=>!!document.querySelector('.alog-lido')")); await t.js("()=>put('OCR 371.alog','A')"); await t.js("()=>{ const i=document.querySelector('#alogCafe'); i.value='Catuaí do teste'; i.dispatchEvent(new Event('input',{bubbles:true})); }"); await t.js("m=>put(m,'A')", RA); x = await t.js(CAIXA)
            t.ok('juntar o registro com a prévia aberta não perde o que se digitou', 'com o registro' in x and await t.js("()=>document.querySelector('#alogCafe').value") == 'Catuaí do teste', x[:300]); t.ok('console sem erros', not t.erros, t.erros); return t.saida
    return await todos(quatro(), depois(), errados())

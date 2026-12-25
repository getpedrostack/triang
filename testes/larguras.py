"""As 47 telas em muitas larguras, sem recarregar a página: a auditoria de cada tela (aud.js) é refeita a cada largura. Aparelho não tem só 390 e 768:
um celular pequeno, uma janela dividida ao meio ou um tablet com letra ampliada caem entre as quebras do desenho, onde ninguém olhou."""
import re
from rodar import TELAS

async def varre(nav, url, Tela, larguras, altura, fonte=None):
    async with Tela(nav, url, larguras[0], altura) as t:
        t.fonte = fonte; achou, vistas = {}, []
        async def ver(_, nome):
            vistas.append(nome)
            for l in larguras:
                await t.pg.set_viewport_size({'width': l, 'height': altura})
                r = await t.js("async n=>{ await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))); await Promise.all(document.getAnimations().map(x=>x.finished.catch(()=>0))); return window._aud(n); }", nome)
                if not r.endswith(': ok'):
                    for p in r.split(': ', 1)[1].split(' | '): achou.setdefault((nome, re.sub(r'\d+', '#', p)), [p, []])[1].append(l)
            await t.pg.set_viewport_size({'width': larguras[0], 'height': altura})
        await t.ctx.expose_binding('ver', ver); await t.abre(); await t.js("()=>{ window._aud=window.audit; window.audit=async n=>{ await window.ver(n); return n+': ok'; }; }"); await t.roda('walk.js'); onde = ' letra a %d %%' % (fonte / .16) if fonte else ''
        for (nome, _), (p, ls) in achou.items(): t.ok('%s em %s%s' % (nome, ' '.join(map(str, ls)), onde), False, p[:240])
        t.ok('%d telas em %d larguras, de %d a %d%s' % (len(TELAS), len(larguras), larguras[0], larguras[-1], onde), vistas == TELAS and not achou, '%d telas' % len(vistas)); t.ok('console sem erros', not t.erros, t.erros); return t.saida

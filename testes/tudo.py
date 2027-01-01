"""A bateria inteira de uma vez, em 7 a 13 minutos: três filas ao mesmo tempo, grupos de três ou quatro roteiros, e o app sem internet no fim, sozinho.
Mais filas que isso atrasam os toques e dão falha falsa.

uso: python testes/tudo.py LOGS versoes/index_vX.html [pasta das saídas]

Mostra só as falhas e quantos roteiros rodaram. Falha também se um roteiro do rodar.py não estiver em nenhum grupo."""
import os, pathlib, re, subprocess, sys, tempfile, time
from concurrent.futures import ThreadPoolExecutor

AQUI = pathlib.Path(__file__).resolve().parent
FILAS = [
    ['identidade guiada', 'bancada', 'telas768 telas320 letra390 letra768', 'estados768 estados320 raros390letra', 'configurar390 configurar768 toques390 rajadas', 'zoom640 espaco390 espaco768 papel', 'comparar atualizar relatorio', 'deitadoletra150 deitadoletra200', 'claro1366 estadosclaro'],
    ['primeira390 deitado844 deitado800 deitado740', 'termos', 'guia', 'deitado667 deitado1024 larguras600 larga520', 'saidas retomar recusa girar relato', 'avisos relogio historico conclusao', 'aparelho instalado', 'digita', 'digitatablet digitadeitado', 'macaco gravacao series', 'claro390 lista soltar'],
    ['larguras larguras390letra larguras768letra', 'letra125 letra150 forcadas', 'acesso teclado390 teclado768 foco', 'ordem390 ordem1440 semgravar anotar', 'primeira393 planos distinguidores recorte', 'pares paresdados treino painel', 'ajuda390 ajuda768 primeirouso apagar', 'primeira390letra primeira768letra deitado844letra', 'agenda preferencias', 'hipotese'],
]

def grupo(nomes, logs, base, saida):
    arq = saida / (nomes.replace(' ', '-') + '.txt')   # arquivo, e não um cano: o Playwright herda o cano e só o solta quando o navegador acaba de fechar
    with arq.open('wb') as f: subprocess.run([sys.executable, str(AQUI / 'rodar.py'), logs, '--base', base, *nomes.split()], cwd=AQUI.parent, stdout=f, stderr=subprocess.STDOUT, env={**os.environ, 'PYTHONIOENCODING': 'utf-8', 'PYTHONDONTWRITEBYTECODE': '1'})
    return nomes.split(), arq.read_text(encoding='utf-8', errors='replace')

def main():
    sys.stdout.reconfigure(encoding='utf-8')
    if len(sys.argv) < 3: print(__doc__); return 2
    logs, base = sys.argv[1:3]; saida = pathlib.Path(sys.argv[3] if len(sys.argv) > 3 else tempfile.mkdtemp(prefix='triangulo-bateria-')); saida.mkdir(parents=True, exist_ok=True); t0 = time.time()
    with ThreadPoolExecutor(len(FILAS)) as ex: res = [x for fila in ex.map(lambda f: [grupo(g, logs, base, saida) for g in f], FILAS) for x in fila]
    res.append(grupo('semrede', logs, base, saida)); falhas = []; rodou = set()
    for nomes, t in res:
        vistos = re.findall(r'^== (\S+)', t, re.M); rodou |= set(vistos); falhas += [n + ': não rodou' for n in nomes if n not in vistos]
        atual = ''
        for l in t.splitlines():
            m = re.match(r'== (\S+)', l); atual = m[1] if m else atual
            if re.match(r'\s+FALHA', l) or l.startswith('Traceback'): falhas.append(atual + ': ' + l.strip()[:300])
    todos = set(re.findall(r"'(\w+)': lambda", (AQUI / 'rodar.py').read_text(encoding='utf-8')))
    falhas += [n + ': está no rodar.py e em nenhum grupo deste arquivo' for n in sorted(todos - {x for f in FILAS for g in f for x in g.split()} - {'semrede'})]
    print('\n'.join(falhas)); print('%d roteiros · %d falha(s) · %.0f min · saídas em %s' % (len(rodou), len(falhas), (time.time() - t0) / 60, saida)); return 1 if falhas else 0

if __name__ == '__main__': sys.exit(main())

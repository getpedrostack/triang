// Verificador do sistema visual (DESIGN_SYSTEM.md): recusa valor solto na folha de estilo, estilo solto no script e par de cores sem contraste.
// uso: node testes/desenho.js [index.html]
const fs = require('fs'), arq = process.argv[2] || require('path').join(__dirname, '..', 'index.html'), html = fs.readFileSync(arq, 'utf8');

/* ---------- o que pode fugir da escala, uma a uma, com o motivo ---------- */
const LARGURAS = [340, 359, 480, 540, 541, 599, 600, 1247, 1248];   // 600: tablet · 1248: duas colunas inteiras (1152 + 2 × 48) · 359: celular estreito · alturas: 340, celular deitado com a barra do navegador; 480, tela baixa e estreita; 540, celular deitado e notebook com zoom
const EXCECOES = [
  ['.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px', 'texto só para leitor de tela'],
  ['outline-offset:-1px', 'o anel de foco cobre o contorno de 1 px do campo'],
  ['.s-jan{top:3px', 'faixa de 4 px centrada na régua de 10'],
  ['.clock-bar i{position:absolute;top:-1px', 'ponto de 12 px centrado na régua de 10'],
  ['margin-top:-10px', 'pegador de 24 px centrado no trilho de 4'],
  ['.pl,.pl-n{margin-inline:6px', 'o ponto de 16 px não passa da borda da célula'],
  ['top:11px;height:var(--traco-f)', 'linha de 2 px no meio de 24'],
  ['.pl u{position:absolute;top:10px', 'barra de 4 px no meio de 24'],
  ['font-size:min(.75rem,max(12px,4vw))', 'etapas: crescem com a letra do aparelho até onde as quatro cabem'],
  ['font-size:min(.875rem,max(14px,2.2vw))', 'idem, de 600 px para cima'],
  ['font-size:min(.875rem,max(14px,6.5vw))', 'referência e variante sob as três xícaras: idem, no celular mais estreito'],
  ['font:600 .75rem/1rem var(--fonte);color:var(--sobre-amostra)', 'letra dentro do selo da amostra'],
  ['font:600 1rem/1rem var(--fonte);letter-spacing:.08em', 'assinatura da marca'],
  ['font:500 .75rem/.75rem var(--fonte);letter-spacing:.08em', 'assinatura da marca'],
  ['html{font-size:min(calc(100%*var(--letra)),max(100%,32px))', 'a letra escolhida nas preferências, até o dobro da normal'],
  ['line-height:1.5rem', 'o dia (22 px) na linha do título da sessão (24)'],
  ['border-top:env(safe-area-inset-top,0px)', 'a faixa das horas do iPhone, na altura que o aparelho diz'],
  ['z-index:1;', 'o ponto do relógio sobre a faixa da janela de prova'],
  ['button:focus-visible{z-index:1}', 'o anel de quem tem o foco, por cima do botão vizinho'],
];
/* texto e controle sobre o fundo em que aparecem: 4,5 para texto, 3 para o contorno que identifica um campo */
const PARES = [...['bg', 's1', 's2', 's3', 'selecao'].flatMap(f => [['ink', f, 7], ['ink-2', f, 4.5], ['ink-3', f, 4.5], ['acao', f, 4.5], ['atencao', f, 4.5], ['erro', f, 4.5]]),
  ['sobre-cafe', 'cafe', 7], ['acao-aviso', 'ink', 4.5], ['assina', 'bg', 4.5], ['assina-2', 'bg', 4.5], ['simbolo', 'bg', 3], ['simbolo-2', 'bg', 3],
  ['sobre-acao', 'acao', 4.5], ['sobre-acao', 'acao-cursor', 4.5], ['sobre-acao', 'acao-toque', 4.5], ['sobre-amostra', 'a', 4.5], ['sobre-amostra', 'b', 4.5], ['sobre-faixa', 'faixa', 7], ['sobre-erro', 'erro', 4.5],
  ...['bg', 's1'].flatMap(f => [['contorno', f, 3], ['a', f, 3], ['b', f, 3]])];

/* ---------- folha: os índices continuam os do arquivo; comentários, tokens e fonte viram espaço ---------- */
const branco = m => m.replace(/[^\n]/g, ' '), ini = html.indexOf('<style>') + 7, fim = html.indexOf('</style>');
const folha = html.slice(ini, fim), semCom = folha.replace(/\/\*[\s\S]*?\*\//g, branco), js = html.slice(html.indexOf('<script>', fim));
let css = semCom.replace(/:root(?:,:root\[data-tema\]|\[data-tema=claro\])?\{[^}]*\}/g, branco); const erros = [], usadas = new Set();
const onde = i => html.slice(0, i).split('\n').length, erro = (i, o, t) => erros.push('linha ' + onde(i) + ' · ' + o + ': ' + t.replace(/\s+/g, ' ').trim().slice(0, 110));
for (const [trecho] of EXCECOES) { const k = css.split(trecho).length - 1; if (k !== 1) erros.push('exceção que não corresponde a uma regra só (' + k + '): ' + trecho); css = css.replace(trecho, m => branco(m)); }
const cada = (re, f) => { for (const m of css.matchAll(re)) f(m, ini + m.index); };

cada(/#[0-9a-fA-F]{3,8}\b|\b(?:rgba?|hsla?|oklch|color-mix)\([^)]*\)/g, (m, i) => erro(i, 'cor fora dos tokens', m[0]));
cada(/(?:^|[{;])\s*(?:color|background(?:-color)?|border-color|fill|stroke)\s*:\s*(white|black|red|green|blue|gray|grey|orange|yellow)\b/g, (m, i) => erro(i, 'cor pelo nome', m[0]));
cada(/@media[^{]*/g, (m, i) => { for (const x of m[0].matchAll(/(?:width|height)\s*:\s*(\d+)px/g)) if (!LARGURAS.includes(+x[1])) erro(i, 'largura de quebra nova', m[0]); });
cada(/(-?\d*\.?\d+)px/g, (m, i) => { if (Math.abs(+m[1]) % 4 && !LARGURAS.includes(+m[1])) erro(i, 'medida fora do passo de 4', css.slice(Math.max(0, m.index - 40), m.index + 12)); });
cada(/(?:margin|padding|gap)(?:-[a-z]+)*\s*:\s*([^;}]*)/g, (m, i) => { for (const x of m[1].matchAll(/(?<![\w-])(-?\d*\.?\d+)px/g)) if (+x[1]) erro(i, 'espaço sem token --e*', m[0]); });
cada(/border(?:-[a-z]+)*-radius\s*:\s*([^;}]*)/g, (m, i) => { if (!/^(?:var\(--(?:r\d|rx|traco-f)\)|0|\s)+(?:!important)?$/.test(m[1])) erro(i, 'raio sem token --r*', m[0]); });
cada(/z-index\s*:\s*([^;}]*)/g, (m, i) => { if (!/^var\(--z-/.test(m[1])) erro(i, 'camada sem token --z-*', m[0]); });
cada(/(?<![\w-])\d*\.?\d+m?s\b/g, (m, i) => erro(i, 'tempo sem token --d*', css.slice(Math.max(0, m.index - 40), m.index + 8)));
cada(/box-shadow\s*:\s*([^;}]*)/g, (m, i) => { if (!m[1].split(/,(?![^(]*\))/).every(x => /^\s*(?:none|var\(--sombra-\d\)|(?:inset )?(?:0|var\(--e1\)) 0 0 (?:0|100vmax|var\(--(?:e1|traco-f)\))? ?var\(--[\w-]+\))\s*(?:!important)?$/.test(x))) erro(i, 'sombra que não é anel nem --sombra-*', m[0]); });
cada(/(?<![\w-])font\s*:\s*([^;}]*)/g, (m, i) => { if (!/^(?:var\(--t-[\w-]+\)|inherit)(?:!important)?$/.test(m[1])) erro(i, 'letra sem token --t-*', m[0]); });
cada(/font-size\s*:[^;}]*/g, (m, i) => erro(i, 'tamanho de letra solto', m[0])); cada(/font-family\s*:[^;}]*/g, (m, i) => erro(i, 'família solta', m[0]));
cada(/font-weight\s*:\s*([^;}!]*)/g, (m, i) => { if (!['400', '500', '600', 'inherit'].includes(m[1].trim())) erro(i, 'peso fora de 400, 500 e 600', m[0]); });
cada(/([^{}]*:focus-visible[^{}]*)\{([^}]*)\}/g, (m, i) => { if (/outline\s*:\s*(?!none|var\(--traco-f\) var\(--anel\))/.test(m[2]) && m[1].trim() !== 'input:focus-visible,textarea:focus-visible,select:focus-visible') erro(i, 'anel de foco sem --anel', m[0]); });
cada(/(?:linear|radial|conic)-gradient\(/g, (m, i) => { if (!/repeating-|var\(--linha\),var\(--linha\)|--n\)/.test(css.slice(m.index - 10, m.index + 160))) erro(i, 'degradê', css.slice(m.index - 30, m.index + 60)); });

/* ---------- tokens: todo definido é usado, todo usado é definido ---------- */
const le = bloco => Object.fromEntries([...bloco.matchAll(/--([\w-]+)\s*:\s*([^;}]+)/g)].map(m => [m[1], m[2].trim()])), T = le(semCom.match(/:root\{[^}]*\}/)[0]);
/* tema claro (v2.35): os mesmos tokens com outros valores. Cor que só o escuro tem apareceria escura no papel claro */
const claro = le((semCom.match(/:root\[data-tema=claro\]\{[^}]*\}/) || [''])[0]), ehCor = v => /#[0-9a-f]{3,8}\b|rgba?\(|^var\(--brand-/i.test(v);
if (!Object.keys(claro).length) erros.push('tema claro: não achei :root[data-tema=claro]');
else { Object.keys(T).filter(k => ehCor(T[k]) && !/^brand-/.test(k) && !(k in claro)).forEach(k => erros.push('tema claro sem valor para --' + k)); Object.keys(claro).filter(k => !(k in T)).forEach(k => erros.push('token só do tema claro: --' + k)); }
/* papel e cores do sistema valem nos dois temas: o seletor tem de ganhar do tema claro */
for (const m of semCom.matchAll(/@media (print|\(forced-colors:active\))\{\s*(:root[^{]*)\{/g)) if (m[2] !== ':root,:root[data-tema]') erros.push('no ' + m[1] + ', os tokens perdem para o tema claro: ' + m[2]);
/* a cor da barra do navegador é a do fundo, nos dois temas */
{ const m = html.match(/theme-color\]'\)\.content = claro \? '(#\w+)' : '(#\w+)'/); if (!m || m[1] !== claro.bg || m[2] !== T.bg) erros.push('cor da barra do navegador diferente do fundo: ' + (m ? m.slice(1).join(' e ') : 'não achei')); }
const usa = new Set([...html.matchAll(/var\(--([\w-]+)/g)].map(m => m[1])), postos = new Set([...js.matchAll(/--([a-z][\w-]*)\s*[:'"]/g)].map(m => m[1]));
Object.keys(T).filter(k => !usa.has(k)).forEach(k => erros.push('token sem uso: --' + k));
const LOCAIS = ['larg', 'min', 'hora'];   // medida que muda com o lugar: --larg, a largura do próprio aviso; --min, a menor coluna que serve ao que está no par de campos; --hora, a largura da hora no corpo de letra em uso
LOCAIS.filter(k => !new RegExp('--' + k + ':').test(semCom)).forEach(k => erros.push('medida local sem uso: --' + k));
[...usa].filter(k => !(k in T) && !postos.has(k) && !LOCAIS.includes(k) && !/^i-/.test(k)).forEach(k => erros.push('token sem definição: --' + k));
const lum = h => { const [r, g, b] = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
const razao = (P, a, b) => { const cor = k => { const v = P[k], m = /^var\(--([\w-]+)\)$/.exec(v); return m ? cor(m[1]) : v; }, x = lum(cor(a)), y = lum(cor(b)); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }; let menor = 99;
for (const [tema, P] of [['escuro', T], ['claro', Object.assign({}, T, claro)]]) for (const [a, b, min] of PARES) { if (!P[a] || !P[b]) { if (tema === 'escuro') erros.push('par de cores sem token: ' + a + ' / ' + b); continue; } const r = razao(P, a, b); if (min === 4.5) menor = Math.min(menor, r); if (r < min) erros.push('contraste ' + r.toFixed(2) + ' < ' + min + ' no tema ' + tema + ': --' + a + ' sobre --' + b); }

/* ---------- script: estilo solto, ícone improvisado, classe sem estilo e estilo sem uso ---------- */
const ondeJs = i => onde(html.length - js.length + i);
for (const m of js.matchAll(/style="([^"]*)/g)) if (!/^--/.test(m[1])) erros.push('linha ' + ondeJs(m.index) + ' · estilo solto no script: ' + m[0].slice(0, 90));
const semComJs = js.replace(/\/\*[\s\S]*?\*\//g, branco).replace(/(^|[^:'"\\])\/\/[^\n]*/g, branco);
for (const m of semComJs.matchAll(/\btablet\b/gi)) erros.push('linha ' + ondeJs(m.index) + ' · na tela é "aparelho": a mesa pode ter um celular ou um tablet');
for (const m of semComJs.matchAll(/[✓✔✕✖✗✘●○◆▲▼►◄★☆☐☑⚠]|\p{Extended_Pictographic}\uFE0F/gu)) erros.push('linha ' + ondeJs(m.index) + ' · símbolo no lugar de ícone: ' + m[0]);
const icones = js.match(/const ICO = \{([\s\S]*?)\};/)[1], nomes = [...icones.matchAll(/(?:^|,)\s*'?([\w-]+)'?\s*:\s*(?:CIRC \+ )?'/g)].map(m => m[1]);
for (const m of js.matchAll(/\bico\('([\w-]+)'/g)) if (!nomes.includes(m[1])) erros.push('linha ' + ondeJs(m.index) + ' · ícone que não existe: ' + m[1]);
nomes.filter(n => js.split(new RegExp("'" + n + "'|\\b" + n + '\\b')).length < 3).forEach(n => erros.push('ícone sem uso: ' + n));
const classes = new Set([...css.replace(/url\([^)]*\)/g, '').matchAll(/\.([a-zA-Z][\w-]*)/g)].map(m => m[1])), corpo = html.slice(html.indexOf('<body'));
[...classes].filter(c => !new RegExp('(?<![\\w-])' + c + '(?![\\w-])').test(corpo)).forEach(c => erros.push('classe sem uso: .' + c));

/* ---------- documento: os limites de encaixe, os ícones e as exceções que ele cita são os do código ---------- */
const doc = require('path').join(require('path').dirname(arq), 'DESIGN_SYSTEM.md'); let limites = 0;
if (fs.existsSync(doc)) {
  const D = fs.readFileSync(doc, 'utf8'), comp = D.slice(D.indexOf('## 3. '), D.indexOf('## 4. ')), num = x => String(parseFloat(x.replace(',', '.')));
  const noCodigo = new Set([...css.matchAll(/@container (pagina|folha|barra|xicara) ([^{]*)/g)].flatMap(m => [...m[2].matchAll(/(?:width\s*(<|>=)\s*|min-width:)([\d.]+)rem/g)].map(x => m[1] + (x[1] === '<' ? ' < ' : ' ≥ ') + num(x[2]))));
  const noDoc = new Set([...comp.matchAll(/^\| `(pagina|folha|barra|xicara)`([^|]*)\|/gm)].flatMap(m => [...m[2].matchAll(/([<≥]) ([\d.,]+)rem/g)].map(x => m[1] + ' ' + x[1] + ' ' + num(x[2])))); limites = noCodigo.size;
  [...noCodigo].filter(x => !noDoc.has(x)).forEach(x => erros.push('limite sem descrição no DESIGN_SYSTEM.md: ' + x + 'rem')); [...noDoc].filter(x => !noCodigo.has(x)).forEach(x => erros.push('limite descrito que o código não usa: ' + x + 'rem'));
  const medias = new Set([...css.matchAll(/@media[^{]*/g)].flatMap(m => [...m[0].matchAll(/(?:width|height)\s*:\s*([\d.]+)(px|em)/g)].map(x => x[2] === 'em' ? Math.ceil(+x[1]) + 'em' : x[1])));
  [...medias].filter(x => !new RegExp('(?<![\\d.,])' + x + '(?![\\d.,]*\\d)').test(comp)).forEach(x => erros.push('medida de tela sem descrição no DESIGN_SYSTEM.md: ' + x)); LARGURAS.filter(x => !medias.has(String(x))).forEach(x => erros.push('largura permitida que ninguém usa: ' + x));
  for (const [re, n, o] of [[/São (\d+)\. Os que o CSS usa/, nomes.length, 'ícones'], [/Hoje são (\d+), quase todas/, EXCECOES.length, 'exceções']]) { const m = D.match(re); if (!m || +m[1] !== n) erros.push('o DESIGN_SYSTEM.md diz ' + (m ? m[1] : 'nada') + ' e o código tem ' + n + ' ' + o); }
}
/* ---------- ajuda: cada tela, fase e passo da ficha tem a sua, e nenhuma sobra ---------- */
if (/const AJUDA = \{/.test(js)) {
  const trecho = (de, ate) => { const i = js.indexOf(de), j = js.indexOf(ate, i); return i < 0 || j < 0 ? '' : js.slice(i, j); }, todas = (x, re) => [...x.matchAll(re)].map(m => m[1]);
  const tem = new Set([...trecho('const AJUDA = {', '\n  };').matchAll(/^ {4}(?:'([\w.]+)'|(\w+)): \[/gm)].map(m => m[1] || m[2]));
  const fases = (de, ate) => todas(trecho(de, ate), /\be\.fase === '(\w+)'/g), passos = trecho('const PASSOS_FICHA = [', '];');
  const telas = new Set([...todas(trecho('function draw() {', '\n  }'), /case '(\w+)':/g).filter(v => v !== 'tri' && v !== 'desc' && v !== 'dir'), ...fases('function vTri(s) {', '\n  const confirmar').map(f => 'tri.' + f), ...fases('function vDir(s) {', '\n  const fechaMesa').map(f => 'dir.' + f), ...[['tri', 'function vTri(s) {', '\n  const confirmar'], ['dir', 'function vDir(s) {', '\n  const fechaMesa']].filter(([, de, ate]) => /\bvEspera\(/.test(trecho(de, ate))).map(x => x[0] + '.espera'), ...fases('function vExercicio() {', '\n  const rotuloTreino').map(f => 'treino.' + f),
    ...fases('function vDesc(s) {', '\n  function ladoDoPar').filter(f => f !== 'ficha').map(f => 'desc.' + f), ...(passos.match(/\{[^}]*\}/g) || []).map(o => /eixos:/.test(o) ? 'desc.notas' : 'desc.' + (o.match(/curto: '([^']+)'/) || [])[1])]);
  if (telas.size < 20) erros.push('ajuda: só achei ' + telas.size + ' telas no código; a conferência ficou cega');
  [...telas].filter(k => !tem.has(k)).forEach(k => erros.push('tela sem ajuda: ' + k)); [...tem].filter(k => !telas.has(k)).forEach(k => erros.push('ajuda de uma tela que não existe: ' + k));
} else erros.push('ajuda: a tabela AJUDA não está no script');

/* ---------- o ouvinte de clique lê alguns data-* antes do data-act: botão que tem os dois obedece ao primeiro, e a ação dele nunca acontece ---------- */
const ouvinte = js.slice(js.indexOf("document.addEventListener('click', e => {"), js.indexOf('switch (el.dataset.act)')), antes = [...new Set([...ouvinte.matchAll(/^ {4}if \(el\.dataset\.(\w+)(?: != null)?\)/gm)].map(m => m[1]))];
if (antes.length < 20) erros.push('clique: só achei ' + antes.length + ' nomes lidos antes do data-act; a conferência ficou cega');
const texto = l => l.replace(/\\'/g, ''); js.split('\n').forEach((l, i) => { for (const n of antes) if (new RegExp('data-act="[^>]*\\sdata-' + n + '="|\\sdata-' + n + '="[^>]*data-act="').test(texto(l)) || new RegExp("' data-l=\"' \\+ L \\+ '\" data-" + n + '=').test(l)) erros.push('botão com data-act e data-' + n + ', que o clique lê primeiro: linha ' + (i + 1) + ' do script'); });

/* ---------- o Safari anterior ao 16.4 não lê (?<= nem (?<!: uma só no script e o app inteiro abre em branco ---------- */
for (const m of html.matchAll(/\(\?<[=!]/g)) erro(m.index, 'expressão regular que deixa o app em branco no Safari antigo', html.slice(m.index - 30, m.index + 30));
/* ---------- um nome declarado duas vezes, ou uma chave a mais, e o app inteiro abre em branco: aqui se sabe na hora, com a linha ---------- */
for (const m of html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) try { new (require('vm').Script)(m[1], { filename: 'index.html', lineOffset: html.slice(0, m.index).split('\n').length - 1 }); } catch (e) { erros.push('script que não abre · ' + String(e.stack).split('\n').filter(l => l.trim()).slice(0, 1).concat(e.message).join(' · ')); }
console.log(erros.length ? erros.join('\n') + '\n' + erros.length + ' DESVIO(S) DO SISTEMA VISUAL' : 'sistema visual ok: ' + Object.keys(T).length + ' tokens · ' + nomes.length + ' ícones · ' + classes.size + ' classes · 2 temas · ' + EXCECOES.length + ' exceções justificadas · ' + limites + ' limites de encaixe descritos · menor contraste de texto ' + menor.toFixed(1).replace('.', ','));
process.exit(erros.length ? 1 : 0);

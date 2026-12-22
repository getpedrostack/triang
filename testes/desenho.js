// Verificador do sistema visual (DESIGN_SYSTEM.md): recusa valor solto na folha de estilo, estilo solto no script e par de cores sem contraste.
// uso: node testes/desenho.js [index.html]
const fs = require('fs'), arq = process.argv[2] || require('path').join(__dirname, '..', 'index.html'), html = fs.readFileSync(arq, 'utf8');

/* ---------- o que pode fugir da escala, uma a uma, com o motivo ---------- */
const LARGURAS = [359, 480, 599, 600, 1247, 1248];   // 600: tablet · 1248: duas colunas inteiras (1152 + 2 × 48) · 359: celular estreito · 480 (altura): celular deitado
const EXCECOES = [
  ['.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px', 'texto só para leitor de tela'],
  ['outline-offset:-1px', 'o anel de foco cobre o contorno de 1 px do campo'],
  ['.o-m{border:6px', 'miolo da opção marcada: anel de 6 num círculo de 24'],
  ['.s-jan{top:3px', 'faixa de 4 px centrada na régua de 10'],
  ['.clock-bar i{position:absolute;top:-1px', 'ponto de 12 px centrado na régua de 10'],
  ['margin-top:-10px', 'pegador de 24 px centrado no trilho de 4'],
  ['.pl{position:relative;display:block;height:var(--e6);margin-inline:6px', 'o ponto de 16 px não passa da borda da célula'],
  ['top:11px;height:var(--traco-f)', 'linha de 2 px no meio de 24'],
  ['.pl i.jA{margin-left:-14px', 'A e B na mesma nota: lado a lado, não um sobre o outro'],
  ['.pl i.jB{margin-left:-2px', 'idem'],
  ['.pl u{position:absolute;top:10px', 'barra de 4 px no meio de 24'],
  ['font-size:min(.75rem,max(12px,4vw))', 'etapas: crescem com a letra do aparelho até onde as quatro cabem'],
  ['font-size:min(.875rem,max(14px,2.2vw))', 'idem, de 600 px para cima'],
  ['font:600 .75rem/1rem var(--fonte);color:var(--sobre-amostra)', 'letra dentro do selo da amostra'],
  ['font:600 1rem/1rem var(--fonte);letter-spacing:.08em', 'assinatura da marca'],
  ['font:500 .75rem/.75rem var(--fonte);letter-spacing:.08em', 'assinatura da marca'],
  ['line-height:1.5rem', 'o dia (22 px) na linha do título da sessão (24)'],
  ['z-index:1;', 'o ponto do relógio sobre a faixa da janela de prova'],
];
/* texto e controle sobre o fundo em que aparecem: 4,5 para texto, 3 para o contorno que identifica um campo */
const PARES = [...['bg', 's1', 's2', 's3', 'selecao'].flatMap(f => [['ink', f, 7], ['ink-2', f, 4.5], ['ink-3', f, 4.5], ['acao', f, 4.5], ['atencao', f, 4.5], ['erro', f, 4.5]]),
  ['sobre-acao', 'acao', 4.5], ['sobre-acao', 'acao-cursor', 4.5], ['sobre-acao', 'acao-toque', 4.5], ['sobre-amostra', 'a', 4.5], ['sobre-amostra', 'b', 4.5], ['sobre-atencao', 'atencao', 4.5], ['sobre-erro', 'erro', 4.5],
  ...['bg', 's1'].flatMap(f => [['contorno', f, 3], ['a', f, 3], ['b', f, 3]])];

/* ---------- folha: os índices continuam os do arquivo; comentários, tokens e fonte viram espaço ---------- */
const branco = m => m.replace(/[^\n]/g, ' '), ini = html.indexOf('<style>') + 7, fim = html.indexOf('</style>');
const folha = html.slice(ini, fim), semCom = folha.replace(/\/\*[\s\S]*?\*\//g, branco), js = html.slice(html.indexOf('<script>', fim));
let css = semCom.replace(/:root\{[^}]*\}/g, branco); const erros = [], usadas = new Set();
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
cada(/(?:linear|radial|conic)-gradient\(/g, (m, i) => { if (!/repeating-|var\(--linha\),var\(--linha\)|--n\)/.test(css.slice(m.index - 10, m.index + 160))) erro(i, 'degradê', css.slice(m.index - 30, m.index + 60)); });

/* ---------- tokens: todo definido é usado, todo usado é definido ---------- */
const raiz = semCom.match(/:root\{[^}]*\}/)[0], T = Object.fromEntries([...raiz.matchAll(/--([\w-]+)\s*:\s*([^;}]+)/g)].map(m => [m[1], m[2].trim()]));
const usa = new Set([...html.matchAll(/var\(--([\w-]+)/g)].map(m => m[1])), postos = new Set([...js.matchAll(/--([a-z][\w-]*)\s*[:'"]/g)].map(m => m[1]));
Object.keys(T).filter(k => !usa.has(k)).forEach(k => erros.push('token sem uso: --' + k));
const LOCAIS = ['pe', 'larg'];   // medida que muda com o lugar: --pe, o que a barra de ações cobre embaixo; --larg, a largura do próprio aviso
LOCAIS.filter(k => !new RegExp('--' + k + ':').test(semCom)).forEach(k => erros.push('medida local sem uso: --' + k));
[...usa].filter(k => !(k in T) && !postos.has(k) && !LOCAIS.includes(k) && !/^i-/.test(k)).forEach(k => erros.push('token sem definição: --' + k));
const lum = h => { const [r, g, b] = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(v => v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4); return .2126 * r + .7152 * g + .0722 * b; };
const razao = (a, b) => { const x = lum(T[a]), y = lum(T[b]); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }; let menor = 99;
for (const [a, b, min] of PARES) { if (!T[a] || !T[b]) { erros.push('par de cores sem token: ' + a + ' / ' + b); continue; } const r = razao(a, b); if (min === 4.5) menor = Math.min(menor, r); if (r < min) erros.push('contraste ' + r.toFixed(2) + ' < ' + min + ': --' + a + ' sobre --' + b); }

/* ---------- script: estilo solto, ícone improvisado, classe sem estilo e estilo sem uso ---------- */
const ondeJs = i => onde(html.length - js.length + i);
for (const m of js.matchAll(/style="([^"]*)/g)) if (!/^--/.test(m[1])) erros.push('linha ' + ondeJs(m.index) + ' · estilo solto no script: ' + m[0].slice(0, 90));
const semComJs = js.replace(/\/\*[\s\S]*?\*\//g, branco).replace(/(^|[^:'"\\])\/\/[^\n]*/g, branco);
for (const m of semComJs.matchAll(/[✓✔✕✖✗✘●○◆▲▼►◄★☆☐☑⚠]|\p{Extended_Pictographic}\uFE0F/gu)) erros.push('linha ' + ondeJs(m.index) + ' · símbolo no lugar de ícone: ' + m[0]);
const icones = js.match(/const ICO = \{([\s\S]*?)\};/)[1], nomes = [...icones.matchAll(/(?:^|,)\s*'?([\w-]+)'?\s*:\s*(?:CIRC \+ )?'/g)].map(m => m[1]);
for (const m of js.matchAll(/\bico\('([\w-]+)'/g)) if (!nomes.includes(m[1])) erros.push('linha ' + ondeJs(m.index) + ' · ícone que não existe: ' + m[1]);
nomes.filter(n => js.split(new RegExp("'" + n + "'|\\b" + n + '\\b')).length < 3).forEach(n => erros.push('ícone sem uso: ' + n));
const classes = new Set([...css.replace(/url\([^)]*\)/g, '').matchAll(/\.([a-zA-Z][\w-]*)/g)].map(m => m[1])), corpo = html.slice(html.indexOf('<body'));
[...classes].filter(c => !new RegExp('(?<![\\w-])' + c + '(?![\\w-])').test(corpo)).forEach(c => erros.push('classe sem uso: .' + c));

console.log(erros.length ? erros.join('\n') + '\n' + erros.length + ' DESVIO(S) DO SISTEMA VISUAL' : 'sistema visual ok: ' + Object.keys(T).length + ' tokens · ' + nomes.length + ' ícones · ' + classes.size + ' classes · ' + EXCECOES.length + ' exceções justificadas · menor contraste de texto ' + menor.toFixed(1).replace('.', ','));
process.exit(erros.length ? 1 : 0);

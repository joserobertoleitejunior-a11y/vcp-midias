// Motor do Estúdio da ponte: transforma o roteiro da Muse num vídeo no estilo apresentador.
// A Muse decide cenas, poses, títulos, gráficos e legendas; o motor só aplica o padrão visual:
// o traço do Zé se desenha, o contorno vira a moldura, títulos se escrevem traço a traço,
// gráficos nascem do gesto dele e a legenda acende palavra por palavra.
const NS = 'http://www.w3.org/2000/svg';
const FUNDO = '#181818', CREME = '#fceab4', OURO = '#d9b45a', OURO2 = '#f3d27c', TINTA = '#0d0d0d';
const W = 1080, H = 1920, PISO = 1866, ESQ = 28;
const COL = { x0: 676, x1: 1004, y0: 560, y1: 1310 }; // coluna dos gráficos
const WHATS = 'CHAMA NO WHATSAPP  (15) 99668-8070';
const CTA_PADRAO = ['QUER UM VÍDEO', 'ASSIM PRO *SEU*?'];
const svg = document.getElementById('s');
const trab = new URLSearchParams(location.search).get('trabalho');

const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const fase = (t, a, b) => cl((t - a) / (b - a));
const io = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const sai = (x) => 1 - Math.pow(1 - x, 3);
const igual = (a, b) => JSON.stringify(a ?? null) === JSON.stringify(b ?? null);
function el(tag, at = {}, pai = svg) {
  const e = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(at)) e.setAttribute(k, v);
  pai.appendChild(e); return e;
}
function retArred(x0, y0, x1, y1, r) {
  const cy = (y0 + y1) / 2;
  return `M${x0},${cy} V${y0 + r} A${r},${r} 0 0 1 ${x0 + r},${y0} H${x1 - r} A${r},${r} 0 0 1 ${x1},${y0 + r} V${y1 - r} A${r},${r} 0 0 1 ${x1 - r},${y1} H${x0 + r} A${r},${r} 0 0 1 ${x0},${y1 - r} Z`;
}
function tracar(p, x) {
  if (!p._L) p._L = p.getTotalLength() || 1;
  p.setAttribute('stroke-dasharray', `${p._L} ${p._L}`);
  p.setAttribute('stroke-dashoffset', p._L * (1 - x));
}
const medidor = document.createElement('canvas').getContext('2d');
function largura(txt, px, peso = 800, fam = '"Barlow Condensed"') { medidor.font = `${peso} ${px}px ${fam}`; return medidor.measureText(txt.replace(/\*/g, '')).width; }
function quebrar(txt, px, max, peso, fam) { // quebra em linhas que cabem em max px
  const out = []; let cur = '';
  for (const p of String(txt).split(/\s+/).filter(Boolean)) {
    const tent = cur ? cur + ' ' + p : p;
    if (cur && largura(tent, px, peso, fam) > max) { out.push(cur); cur = p; } else cur = tent;
  }
  if (cur) out.push(cur); return out;
}
function encaixar(txt, px, max, maxLinhas, minPx, peso, fam) {
  for (let s = px; s >= minPx; s -= 2) { const l = quebrar(txt, s, max, peso, fam); if (l.length <= maxLinhas && l.every((x) => largura(x, s, peso, fam) <= max)) return { px: s, linhas: l }; }
  return { px: minPx, linhas: quebrar(txt, minPx, max, peso, fam) };
}
function comOuro(textEl, txt, cor = CREME) { // *palavra* em dourado
  for (const parte of String(txt).split(/(\*[^*]+\*)/)) {
    if (!parte) continue;
    const s = el('tspan', {}, textEl), ouro = parte.startsWith('*');
    s.textContent = ouro ? parte.slice(1, -1) : parte;
    if (ouro) { s.setAttribute('fill', OURO2); s.setAttribute('stroke', OURO2); } else if (cor !== CREME) { s.setAttribute('fill', cor); s.setAttribute('stroke', cor); }
  }
}

let R, DUR, cenas, quadro = () => {};

async function montar() {
  R = await (await fetch(`/${trab}/roteiro.json`)).json();
  cenas = R.cenas; DUR = R.duracaoTotal;
  const defs = el('defs');
  defs.innerHTML = `
  <radialGradient id="luz" cx="50%" cy="50%" r="50%"><stop offset="0" stop-color="${OURO}" stop-opacity=".16"/><stop offset="1" stop-color="${OURO}" stop-opacity="0"/></radialGradient>
  <radialGradient id="vinheta" cx="50%" cy="42%" r="75%"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>
  <filter id="brilho" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`;
  el('rect', { width: W, height: H, fill: FUNDO });
  // fotos de fundo (reais, já tratadas no duotom): cenas seguidas com o mesmo fundo viram um bloco só
  const blocosFundo = [];
  cenas.forEach((c, i) => {
    const ult = blocosFundo[blocosFundo.length - 1];
    if (ult && ult.arq === (c.fundoArq || null)) { ult.fim = c.t1; return; }
    blocosFundo.push({ arq: c.fundoArq || null, ini: c.t0, fim: c.t1, primeiro: i === 0 });
  });
  const gFundo = el('g');
  await Promise.all(blocosFundo.filter((b) => b.arq).map(async (b, k) => {
    const url = `/${trab}/${b.arq}`;
    const im = new Image(); im.src = url; await im.decode().catch(() => {});
    b.el = el('image', { href: url, x: 0, y: 0, width: W, height: H, preserveAspectRatio: 'xMidYMid slice', opacity: 0 }, gFundo);
    b.dir = k % 2 ? -1 : 1;
  }));
  const luz = el('ellipse', { cx: 330, cy: 1330, rx: 520, ry: 700, fill: 'url(#luz)' });
  const luzCol = el('ellipse', { cx: 840, cy: 930, rx: 330, ry: 520, fill: 'url(#luz)' });
  const MOLD = [44, 44, 1036, 1876, 34];
  const molduraFinal = el('path', { d: retArred(...MOLD), fill: 'none', stroke: OURO, 'stroke-width': 3, opacity: 0 });
  const fio = el('path', { fill: 'none', stroke: OURO2, 'stroke-width': 3.2, 'stroke-linejoin': 'round', filter: 'url(#brilho)', opacity: 0 });

  // cabeçalho fixo
  const cab = el('g', { opacity: 0 });
  el('text', { x: 96, y: 128, class: 'tb', 'font-size': 28, 'letter-spacing': 4, fill: CREME }, cab).textContent = 'VIBE CODING PROCESS';
  const selo = String(R.selo || 'TUTORIAL').toUpperCase().slice(0, 14);
  const ws = largura(selo, 28, 800) + 3 * selo.length + 44;
  el('rect', { x: 984 - ws, y: 96, width: ws, height: 46, rx: 23, fill: 'none', stroke: OURO, 'stroke-width': 2 }, cab);
  el('text', { x: 984 - ws / 2, y: 128, class: 'tt', 'font-size': 28, 'letter-spacing': 3, fill: OURO2, 'text-anchor': 'middle' }, cab).textContent = selo;

  // blocos de título e subtítulo (cenas seguidas com o mesmo título viram um bloco só)
  const inicioCena = (i) => (i === 0 ? 3.7 : cenas[i].t0 + 0.05);
  const blocos = [];
  cenas.forEach((c, i) => {
    const tit = c.titulo || (c.cta ? CTA_PADRAO : null);
    const sub = c.cta ? WHATS : c.subtitulo || null;
    const ult = blocos[blocos.length - 1];
    if (ult && igual(ult.tit, tit) && igual(ult.sub, sub)) { ult.fim = c.t1; return; }
    blocos.push({ tit, sub, ini: inicioCena(i), fim: c.t1, cta: !!c.cta });
  });
  const gTit = el('g');
  for (const b of blocos) {
    b.linhas = (b.tit || []).map((ln, j) => {
      let px = 116; while (px > 70 && largura(ln, px) > 900) px -= 4;
      const t = el('text', { x: 96, y: 300 + j * 112, class: 'tt', 'font-size': px, fill: CREME, 'fill-opacity': 0, stroke: CREME, 'stroke-width': 2.2, 'stroke-dasharray': '700 700', 'stroke-dashoffset': 700 }, gTit);
      comOuro(t, ln); return t;
    });
    if (b.sub) {
      const px = b.cta ? 46 : 34;
      b.subEl = el('text', { x: 98, y: b.tit && b.tit.length === 1 ? 370 : 480, class: b.cta ? 'tt' : 'tb', 'font-size': px, fill: b.cta ? OURO2 : CREME, opacity: 0 }, gTit);
      b.subEl.textContent = b.sub;
    }
  }

  // ---------- poses do Zé ----------
  const nomesPoses = [...new Set(cenas.map((c) => c.pose))];
  const gZe = el('g');
  const poses = {};
  async function carregar(nome, arq) {
    const s = await (await fetch(`/${trab}/poses/${nome}/${arq}.svg`)).text();
    return { ds: [...s.matchAll(/<path d="([^"]+)"/g)].map((m) => m[1]), tr: s.match(/<g transform="([^"]+)"/)[1] };
  }
  for (const nome of nomesPoses) {
    const meta = await (await fetch(`/${trab}/poses/${nome}/meta.json`)).json();
    const [sil, tin] = await Promise.all([carregar(nome, 'silhueta'), carregar(nome, 'tinta')]);
    const [x0, y0, x1, y1] = meta.caixa;
    const K = Math.min(1130 / (y1 - y0), 640 / (x1 - x0));
    const base = `translate(${ESQ - x0 * K},${PISO - y1 * K}) scale(${K})`;
    const g = el('g', { opacity: 0 }, gZe), dentro = el('g', { transform: sil.tr }, g);
    const u = 1 / (0.1 * K);
    const p = {
      g, base, K,
      ponta: { x: ESQ + (meta.ponta[0] - x0) * K, y: PISO - (y1 - meta.ponta[1]) * K },
      pe: { x: ESQ + ((x1 - x0) * K) / 2, y: PISO },
      sil: el('path', { d: sil.ds[0], fill: CREME, 'fill-opacity': 0 }, dentro),
      tinta: tin.ds.map((d) => el('path', { d, fill: TINTA, 'fill-opacity': 0, stroke: CREME, 'stroke-width': 1.6 * u, 'stroke-linejoin': 'round' }, dentro)),
      cont: sil.ds.map((d) => el('path', { d, fill: 'none', stroke: CREME, 'stroke-width': 4 * u, 'stroke-linejoin': 'round' }, dentro)),
      trechos: [],
    };
    g.setAttribute('transform', base);
    for (const q of p.tinta) { const bb = q.getBBox(); q._y = -(bb.y + bb.height); }
    const ys = p.tinta.map((q) => q._y).sort((a, b) => a - b);
    for (const q of p.tinta) q._ordem = ys.indexOf(q._y) / Math.max(1, ys.length);
    poses[nome] = p;
  }
  cenas.forEach((c) => { // trechos contínuos de cada pose
    const tr = poses[c.pose].trechos, ult = tr[tr.length - 1];
    if (ult && Math.abs(ult[1] - c.t0) < 1e-6) ult[1] = c.t1; else tr.push([c.t0, c.t1]);
  });
  const poseEm = (t) => poses[(cenas.find((c) => t >= c.t0 && t < c.t1) || cenas[cenas.length - 1]).pose];

  // o contorno da primeira pose se desfaz e vira a moldura
  const p0 = poses[cenas[0].pose];
  const contorno = p0.cont.reduce((a, b) => (b.getTotalLength() > a.getTotalLength() ? b : a));
  const N = 420, m = contorno.getCTM(), L = contorno.getTotalLength();
  let src = Array.from({ length: N }, (_, i) => { const q = contorno.getPointAtLength((L * i) / N); return { x: m.a * q.x + m.c * q.y + m.e, y: m.b * q.x + m.d * q.y + m.f }; });
  const area = (ps) => ps.reduce((s, p, i) => { const q = ps[(i + 1) % ps.length]; return s + p.x * q.y - q.x * p.y; }, 0);
  const molde = el('path', { d: retArred(...MOLD), fill: 'none' });
  const LM = molde.getTotalLength();
  const dst = Array.from({ length: N }, (_, i) => molde.getPointAtLength((LM * i) / N));
  molde.remove();
  if (Math.sign(area(src)) !== Math.sign(area(dst))) src.reverse();
  let melhor = 0, menor = Infinity;
  for (let o = 0; o < N; o += 3) { let s = 0; for (let i = 0; i < N; i += 7) { const a = src[i], b = dst[(i + o) % N]; s += Math.hypot(a.x - b.x, a.y - b.y); } if (s < menor) { menor = s; melhor = o; } }
  let i0 = 0, dmin = Infinity;
  src.forEach((q, i) => { const d = Math.hypot(q.x - p0.ponta.x, q.y - p0.ponta.y); if (d < dmin) { dmin = d; i0 = i; } });
  const fioPts = src.map((a, i) => {
    const b = dst[(i + melhor) % N], mx = (a.x + b.x) / 2, my = (a.y + b.y) / 2, dist = Math.hypot(b.x - a.x, b.y - a.y);
    let vx = mx - 330, vy = my - 1300; const vn = Math.hypot(vx, vy) || 1; vx /= vn; vy /= vn;
    return { a, b, c: { x: mx + vx * dist * 0.28, y: my + vy * dist * 0.28 }, atraso: (Math.min((i - i0 + N) % N, (i0 - i + N) % N) / (N / 2)) * 0.75 };
  });

  // ---------- gráficos ----------
  const gGraf = el('g');
  const faisca = el('circle', { r: 0, fill: 'none', stroke: OURO2, 'stroke-width': 3, opacity: 0 });
  const grafs = [];
  cenas.forEach((c, i) => {
    if (!c.grafico) return;
    const ult = grafs[grafs.length - 1];
    if (ult && ult.fim === c.t0 && igual(ult.def, c.grafico)) { ult.fim = c.t1; return; }
    const gi = i === 0 ? 4.6 : c.t0 + 0.3;
    grafs.push({ def: c.grafico, ini: gi, fim: c.t1, ultimo: i === cenas.length - 1 });
  });
  for (const gr of grafs) { gr.g = el('g', { opacity: 0 }, gGraf); gr.anim = construir(gr.def, gr.g); }
  function construir(def, g) {
    if (def.tipo === 'fluxo') return fluxo(def, g);
    if (def.tipo === 'lista') return lista(def, g);
    if (def.tipo === 'numero') return numero(def, g);
    return cartao(def, g);
  }
  function no(g, y0, y1, nome, sub) {
    const o = { y0, y1 };
    o.fundo = el('path', { d: retArred(COL.x0, y0, COL.x1, y1, 24), fill: OURO, 'fill-opacity': 0 }, g);
    o.borda = el('path', { d: retArred(COL.x0, y0, COL.x1, y1, 24), fill: 'none', stroke: OURO, 'stroke-width': 3 }, g);
    const cx = (COL.x0 + COL.x1) / 2;
    let px = 58; while (px > 34 && largura(nome, px) > 290) px -= 2;
    o.t1 = el('text', { x: cx, y: y0 + (sub ? 70 : 78), class: 'tt', 'font-size': px, fill: CREME, 'text-anchor': 'middle', opacity: 0 }, g); o.t1.textContent = nome;
    if (sub) { o.t2 = el('text', { x: cx, y: y0 + 106, class: 'tb', 'font-size': 26, fill: OURO2, 'text-anchor': 'middle', opacity: 0 }, g); o.t2.textContent = sub; }
    o.anim = (t, a, pulso = 0) => {
      tracar(o.borda, io(fase(t, a, a + 0.8)));
      o.fundo.setAttribute('fill-opacity', Math.max(0.07 * fase(t, a + 0.6, a + 1.0), 0.22 * pulso));
      o.borda.setAttribute('stroke', pulso > 0 ? OURO2 : OURO); o.borda.setAttribute('stroke-width', 3 + 3 * pulso);
      o.t1.setAttribute('opacity', fase(t, a + 0.5, a + 0.9)); if (o.t2) o.t2.setAttribute('opacity', fase(t, a + 0.7, a + 1.1));
    };
    return o;
  }
  function ficha(g) {
    const f = el('g', { opacity: 0, filter: 'url(#brilho)' }, g);
    el('rect', { x: -15, y: -19, width: 30, height: 38, rx: 5, fill: OURO2 }, f);
    el('path', { d: 'M-8,-7 H8 M-8,1 H8 M-8,9 H3', stroke: FUNDO, 'stroke-width': 3, 'stroke-linecap': 'round' }, f);
    return f;
  }
  function fluxo(def, g) {
    const lista = (def.nos || []).slice(0, 4).map((n) => (Array.isArray(n) ? n : [n, '']));
    const n = Math.max(2, lista.length), alt = 124, passo = (COL.y1 - COL.y0 - alt) / (n - 1);
    const nos = lista.map(([nome, sub], i) => no(g, COL.y0 + i * passo, COL.y0 + i * passo + alt, nome, sub));
    const LD = 792, LS = 888, faixas = [];
    for (let i = 0; i < nos.length - 1; i++) faixas.push({ d: `M${LD},${nos[i].y1} V${nos[i + 1].y0}`, i, sobe: false });
    for (let i = nos.length - 1; i > 0; i--) faixas.push({ d: `M${LS},${nos[i].y0} V${nos[i - 1].y1}`, i, sobe: true });
    for (const f of faixas) {
      f.p = el('path', { d: f.d, fill: 'none', stroke: OURO, 'stroke-width': 3, 'stroke-linecap': 'round' }, g);
      const [x, ya, yb] = f.d.match(/[\d.]+/g).map(Number), dir = yb > ya ? 1 : -1;
      f.seta = el('path', { d: `M${x - 11},${yb - dir * 16} L${x},${yb - dir * 2} L${x + 11},${yb - dir * 16}`, fill: 'none', stroke: OURO, 'stroke-width': 3, 'stroke-linecap': 'round', 'stroke-linejoin': 'round', opacity: 0 }, g);
    }
    const rIda = def.ida ? el('text', { x: LD - 16, y: (nos[0].y1 + nos[1].y0) / 2 + 9, class: 'tb', 'font-size': 26, fill: CREME, 'text-anchor': 'end', opacity: 0 }, g) : null;
    if (rIda) rIda.textContent = def.ida;
    const rVolta = def.volta ? el('text', { x: LS + 16, y: (nos[nos.length - 2].y1 + nos[nos.length - 1].y0) / 2 + 9, class: 'tb', 'font-size': 26, fill: CREME, opacity: 0 }, g) : null;
    if (rVolta) rVolta.textContent = def.volta;
    const fic = ficha(g);
    return (t, a, b) => {
      const dur = b - a, tIda = a + 1.4, tVolta = a + 1.4 + Math.max(1.2, (dur - 1.8) * 0.45), passoT = Math.max(0.5, (dur - 1.8) * 0.45 / Math.max(1, nos.length - 1));
      const chegadas = nos.map(() => []);
      let pos = null;
      faixas.forEach((f, k) => {
        const ida = !f.sobe, j = ida ? k : k - (nos.length - 1), ini = (ida ? tIda : tVolta) + j * passoT;
        if (ida) chegadas[f.i + 1].push(ini + passoT); else chegadas[f.i - 1].push(ini + passoT);
        if (t >= ini && t < ini + passoT) pos = f.p.getPointAtLength(f.p.getTotalLength() * io(fase(t, ini, ini + passoT)));
        tracar(f.p, io(fase(t, a + 1.0 + k * 0.1, a + 1.5 + k * 0.1))); f.seta.setAttribute('opacity', fase(t, a + 1.4 + k * 0.1, a + 1.6 + k * 0.1));
      });
      nos.forEach((o, i) => {
        const pulso = Math.max(0, ...chegadas[i].map((c) => (t >= c && t < c + 0.5 ? 1 - (t - c) / 0.5 : 0)));
        o.anim(t, a + [0, 0.5, 0.8, 1.0][i] * 0.9, pulso);
      });
      if (rIda) rIda.setAttribute('opacity', fase(t, tIda - 0.2, tIda + 0.2));
      if (rVolta) rVolta.setAttribute('opacity', fase(t, tVolta - 0.2, tVolta + 0.2));
      if (pos) { fic.setAttribute('transform', `translate(${pos.x},${pos.y})`); fic.setAttribute('opacity', 1); } else fic.setAttribute('opacity', 0);
    };
  }
  function lista(def, g) {
    const itens = (def.itens || []).slice(0, 4);
    const alt = 124, passo = 150;
    const cards = itens.map((txt, i) => {
      const y0 = COL.y0 + i * passo, y1 = y0 + alt, o = {};
      o.borda = el('path', { d: retArred(COL.x0, y0, COL.x1, y1, 22), fill: 'none', stroke: OURO, 'stroke-width': 3 }, g);
      o.circ = el('circle', { cx: 724, cy: (y0 + y1) / 2, r: 22, fill: 'none', stroke: OURO2, 'stroke-width': 3, transform: `rotate(-90 724 ${(y0 + y1) / 2})` }, g);
      o.check = el('path', { d: `M713,${(y0 + y1) / 2} l8,8 l15,-17`, fill: 'none', stroke: OURO2, 'stroke-width': 4, 'stroke-linecap': 'round', 'stroke-linejoin': 'round' }, g);
      const enc = encaixar(String(txt), 42, 220, 2, 28, 700);
      o.txt = el('text', { x: 762, y: (y0 + y1) / 2 + (enc.linhas.length === 1 ? enc.px * 0.35 : -enc.px * 0.18), class: 'tt', 'font-size': enc.px, fill: CREME, opacity: 0 }, g);
      enc.linhas.forEach((ln, j) => { const s = el('tspan', { x: 762, dy: j ? enc.px * 1.02 : 0 }, o.txt); s.textContent = ln; });
      return o;
    });
    return (t, a) => cards.forEach((o, i) => {
      const s = a + i * 0.45;
      tracar(o.borda, io(fase(t, s, s + 0.7))); tracar(o.circ, io(fase(t, s + 0.4, s + 0.8))); tracar(o.check, io(fase(t, s + 0.7, s + 1.0)));
      o.txt.setAttribute('opacity', fase(t, s + 0.5, s + 0.9));
    });
  }
  function numero(def, g) {
    const v = String(def.valor || ''), cx = (COL.x0 + COL.x1) / 2;
    let px = 210; while (px > 80 && largura(v, px) > 320) px -= 6;
    const big = el('text', { x: cx, y: 960, class: 'tt', 'font-size': px, fill: OURO2, 'fill-opacity': 0, stroke: OURO2, 'stroke-width': 2.5, 'stroke-dasharray': '900 900', 'stroke-dashoffset': 900, 'text-anchor': 'middle' }, g);
    big.textContent = v;
    const enc = encaixar(String(def.rotulo || ''), 38, 320, 3, 28, 600, 'Barlow');
    const rot = el('text', { x: cx, y: 1040, class: 'tb', 'font-size': enc.px, fill: CREME, 'text-anchor': 'middle', opacity: 0 }, g);
    enc.linhas.forEach((ln, j) => { const s = el('tspan', { x: cx, dy: j ? enc.px * 1.2 : 0 }, rot); s.textContent = ln; });
    const linha = el('path', { d: `M${COL.x0 + 40},1000 H${COL.x1 - 40}`, stroke: OURO, 'stroke-width': 3, 'stroke-linecap': 'round' }, g);
    return (t, a) => {
      big.setAttribute('stroke-dashoffset', 900 * (1 - io(fase(t, a, a + 1.2)))); big.setAttribute('fill-opacity', io(fase(t, a + 0.9, a + 1.5)));
      tracar(linha, io(fase(t, a + 0.8, a + 1.3))); rot.setAttribute('opacity', fase(t, a + 1.1, a + 1.6));
    };
  }
  function cartao(def, g) {
    const linhas = (def.linhas || []).slice(0, 5);
    const y0 = 640, y1 = y0 + 80 + linhas.length * 92;
    const borda = el('path', { d: retArred(COL.x0, y0, COL.x1, y1, 26), fill: 'none', stroke: OURO, 'stroke-width': 3 }, g);
    const fundo = el('path', { d: retArred(COL.x0, y0, COL.x1, y1, 26), fill: OURO, 'fill-opacity': 0 }, g);
    const ts = linhas.map((txt, i) => {
      const enc = encaixar(String(txt), 40, 250, 1, 26, 700);
      const y = y0 + 84 + i * 92;
      const tr = el('path', { d: `M704,${y - 12} h18`, stroke: OURO2, 'stroke-width': 4, 'stroke-linecap': 'round', opacity: 0 }, g);
      const t = el('text', { x: 738, y, class: 'tt', 'font-size': enc.px, fill: CREME, opacity: 0 }, g); comOuro(t, enc.linhas.join(' '));
      return { t, tr };
    });
    return (t, a) => {
      tracar(borda, io(fase(t, a, a + 0.9))); fundo.setAttribute('fill-opacity', 0.06 * fase(t, a + 0.7, a + 1.1));
      ts.forEach((o, i) => { const s = a + 0.8 + i * 0.4; o.t.setAttribute('opacity', fase(t, s, s + 0.35)); o.tr.setAttribute('opacity', fase(t, s, s + 0.2)); });
    };
  }

  // ---------- legenda karaokê ----------
  const gLeg = el('g');
  const legendas = cenas.map((c) => {
    if (!c.legenda) return null;
    const enc = encaixar(String(c.legenda), 66, 318, 3, 46, 800);
    const pals = enc.linhas.flatMap((ln, li) => ln.split(' ').map((p) => ({ p, li })));
    return { ...enc, pals, a: c.t0, b: c.t1 };
  });
  function legenda(t) {
    gLeg.replaceChildren();
    const i = cenas.findIndex((c) => t >= c.t0 && t < c.t1), c = legendas[i];
    if (!c) return;
    const k = fase(t, c.a, c.a + (c.b - c.a) * 0.72) * c.pals.length;
    const ent = sai(fase(t, c.a, c.a + 0.25)), saida = i === cenas.length - 1 ? 1 : 1 - fase(t, c.b - 0.2, c.b);
    let ouroAberto = false;
    c.linhas.forEach((_, li) => {
      const tx = el('text', { x: COL.x0, y: 1474 + li * c.px * 1.09, class: 'tt', 'font-size': c.px, opacity: ent * saida, transform: `translate(0,${(1 - ent) * 24})` }, gLeg);
      c.pals.forEach((w, idx) => {
        if (w.li !== li) return;
        const abre = w.p.startsWith('*'), fecha = w.p.endsWith('*') || w.p.match(/\*[.,!?:;]?$/);
        const ouro = ouroAberto || abre; if (abre) ouroAberto = true; if (fecha) ouroAberto = false;
        const ativa = idx === Math.floor(k), dita = idx < k;
        const s = el('tspan', { fill: ativa || ouro ? OURO2 : CREME, 'fill-opacity': dita || ativa ? 1 : 0.32 }, tx);
        s.textContent = w.p.replace(/\*/g, '') + ' ';
      });
    });
  }

  const rod = el('text', { x: 1004, y: 1838, class: 'tb', 'font-size': 26, fill: CREME, 'fill-opacity': 0.7, 'text-anchor': 'end', opacity: 0 });
  rod.textContent = '@vibecodingprocess';
  const vin = el('rect', { width: W, height: H, fill: 'url(#vinheta)', 'pointer-events': 'none' });
  svg.insertBefore(gZe, vin); svg.insertBefore(faisca, vin); svg.appendChild(gLeg); // Zé por cima dos gráficos, legenda por cima de tudo

  // ---------- quadro ----------
  quadro = (t) => {
    svg.style.transformOrigin = '50% 52%';
    svg.style.transform = `scale(${1 + 0.035 * io(cl(t / DUR))})`;
    cab.setAttribute('opacity', fase(t, 0.3, 1.1)); luz.setAttribute('opacity', fase(t, 0.6, 2.6));
    for (const b of blocosFundo) {
      if (!b.el) continue;
      const fimV = Math.abs(b.fim - DUR) < 1e-6;
      const ent = b.primeiro ? fase(t, 0.8, 2.6) : fase(t, b.ini - 0.3, b.ini + 0.5);
      const sai = fimV ? 0 : fase(t, b.fim - 0.3, b.fim + 0.5);
      const vis = t >= b.ini - 0.3 && t <= b.fim + 0.5 ? Math.min(ent, 1 - sai) : 0;
      b.el.setAttribute('opacity', (0.92 * vis).toFixed(3));
      if (!vis) continue;
      const u = cl((t - b.ini) / Math.max(1, b.fim - b.ini)); // movimento lento (Ken Burns) durante o bloco
      const esc = 1.05 + 0.07 * u, dx = b.dir * (18 - 36 * u);
      b.el.setAttribute('transform', `translate(${W / 2 + dx} ${H / 2}) scale(${esc.toFixed(4)}) translate(${-W / 2} ${-H / 2})`);
    }
    // poses
    const resp = 1 + 0.006 * Math.sin((t * 2 * Math.PI) / 3.4), ang = 0.35 * Math.sin((t * 2 * Math.PI) / 5.1);
    for (const p of Object.values(poses)) {
      let vis = 0, desenho = 0, cheio = 0, tracoTinta = 0;
      for (const [a, b] of p.trechos) {
        if (t < a - 0.01 || t > b + 0.2) continue;
        const final = Math.abs(b - DUR) < 1e-6;
        const entrada = a === 0 ? 1 : fase(t, a - 0.05, a + 0.15);
        const saidaV = final ? 1 : 1 - fase(t, b - 0.15, b + 0.15);
        vis = Math.max(vis, Math.min(entrada, saidaV));
        if (a === 0) { desenho = io(fase(t, 0.4, 2.1)); cheio = io(fase(t, 2.3, 3.1)); tracoTinta = -1; }
        else { desenho = io(fase(t, a, a + 0.6)); cheio = io(fase(t, a + 0.2, a + 0.55)); tracoTinta = desenho; }
      }
      p.g.setAttribute('opacity', vis); p.g.style.display = vis > 0 ? '' : 'none';
      if (!vis) continue;
      p.g.setAttribute('transform', `rotate(${ang} ${p.pe.x} ${p.pe.y}) translate(${p.pe.x} ${p.pe.y}) scale(1 ${resp}) translate(${-p.pe.x} ${-p.pe.y}) ${p.base}`);
      for (const c of p.cont) tracar(c, desenho);
      p.sil.setAttribute('fill-opacity', cheio);
      for (const q of p.tinta) {
        if (tracoTinta < 0) { const a = 1.1 + q._ordem * 1.1; tracar(q, io(fase(t, a, a + 0.7))); } else tracar(q, tracoTinta);
        q.setAttribute('fill-opacity', cheio);
        q.setAttribute('stroke-opacity', 1 - 0.85 * cheio);
      }
    }
    // fio que vira moldura
    if (t >= 3.0 && t < 4.9) {
      const pts = fioPts.map((q) => {
        const x = io(fase(t, 3.0 + q.atraso, 4.0 + q.atraso)), u = 1 - x;
        return `${(u * u * q.a.x + 2 * u * x * q.c.x + x * x * q.b.x).toFixed(1)},${(u * u * q.a.y + 2 * u * x * q.c.y + x * x * q.b.y).toFixed(1)}`;
      });
      fio.setAttribute('d', 'M' + pts.join(' L') + ' Z'); fio.setAttribute('opacity', 1);
    } else fio.setAttribute('opacity', 0);
    molduraFinal.setAttribute('opacity', t >= 4.9 ? 1 : 0);
    // títulos
    for (const b of blocos) {
      const ultimo = Math.abs(b.fim - DUR) < 1e-6;
      const sair = ultimo ? 0 : fase(t, b.fim - 0.25, b.fim);
      const ativo = t >= b.ini - 0.01 && t <= b.fim;
      b.linhas.forEach((tx, j) => {
        const a = b.ini + j * 0.45;
        tx.setAttribute('stroke-dashoffset', 700 * (1 - io(fase(t, a, a + 1.1))));
        tx.setAttribute('fill-opacity', io(fase(t, a + 0.8, a + 1.4)));
        tx.setAttribute('opacity', ativo ? 1 - sair : 0);
      });
      if (b.subEl) b.subEl.setAttribute('opacity', ativo ? fase(t, b.ini + 1.2, b.ini + 1.7) * (1 - sair) : 0);
    }
    // gráficos e a faísca no gesto
    let fz = -1, pf = null;
    for (const gr of grafs) {
      const ativo = t >= gr.ini - 0.35 && t <= gr.fim;
      const sair = gr.ultimo ? 0 : fase(t, gr.fim - 0.3, gr.fim);
      gr.g.setAttribute('opacity', ativo ? 1 - sair : 0);
      if (ativo) gr.anim(t, gr.ini, gr.fim);
      if (t >= gr.ini - 0.35 && t < gr.ini + 0.4) { fz = fase(t, gr.ini - 0.35, gr.ini + 0.4); pf = poseEm(t).ponta; }
    }
    if (pf && fz > 0 && fz < 1) { faisca.setAttribute('cx', pf.x + 6); faisca.setAttribute('cy', pf.y); faisca.setAttribute('r', 6 + 46 * sai(fz)); faisca.setAttribute('opacity', 1 - fz); }
    else faisca.setAttribute('opacity', 0);
    luzCol.setAttribute('opacity', grafs.some((g) => t >= g.ini && t <= g.fim) ? 1 : 0.4);
    rod.setAttribute('opacity', fase(t, 5.0, 5.6));
    legenda(t);
  };
}

window.pronto = (async () => {
  await Promise.all(['800 116px "Barlow Condensed"', '700 40px "Barlow Condensed"', '600 30px Barlow'].map((f) => document.fonts.load(f)));
  await montar();
  window.DURACAO = DUR;
  quadro(0);
  return true;
})();
window.desenharQuadro = (t) => quadro(t);

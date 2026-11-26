// Gera motion/smv_institucional/index.html: vídeo institucional animado da SMV360° (animação 2D, v2, 1920x1080).
// Personagens articulados (cotovelo/joelho), mascote com estica-e-amassa, camadas com paralaxe e desfoque,
// transições da marca, títulos letra a letra, partículas e granulado. Animação com GSAP (HyperFrames).
// Roteiro: contexto geral/smv_institucional_roteiro.md. A v1 (9:16, simples) está em scripts/smv_institucional_v1_9x16.js.
// Uso: node scripts/smv_institucional.js   (a partir da raiz do projeto)
// Tempos: estimados a ~150 palavras/min até a narração ser gravada. Ao receber a voz, ajustar SHOTS (início/fim de cada plano).
'use strict';
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '..');
// FORMATO=reels gera a versão vertical 1080x1920: o "mundo" das cenas continua 1920x1080 e cada plano ganha um enquadramento vertical (VCAM)
const VERT = process.env.FORMATO === 'reels';
const OUT = path.join(RAIZ, 'motion', VERT ? 'smv_institucional_reels' : 'smv_institucional');
const W = 1920, H = 1080;                       // mundo
const SW = VERT ? 1080 : 1920, SH = VERT ? 1920 : 1080; // tela
const Y0 = VERT ? -720 : 0, HH = VERT ? 3100 : H, YB = Y0 + HH; // área desenhada (estendida para cima e para baixo no vertical)
const FULL = `x="0" y="${Y0}" width="${W}" height="${HH}"`;
const V = (h, v) => VERT ? v : h;
// enquadramento vertical por plano: [centro x, centro y, zoom] no mundo; o centro vai para (540, 740) da tela
const VCAM = { s1: [960, 600, 1.2], s2a: [980, 600, 1.15], s2b: [960, 500, 1.1], s2c: [960, 640, 1.2], s2d: [980, 700, 1.3], s2e: [1000, 640, .9], s2f: [960, 640, 1.3], s3a: [960, 560, .85], s3b: [946, 450, 1.15], s3c: [960, 560, 1.25], s3d: [960, 560, 1.0], s3e: [980, 640, 1.25], s3f: [960, 600, .85], s4a: [960, 640, 1.2], s4b: [900, 560, .85], s4c: [960, 600, .95], s5: [960, 640, .78], s5d: [960, 560, 1.05], s6a: [960, 620, 1.3], s6b: [960, 640, .82], s6c: [960, 560, .72], s6d: [960, 480, 1.25] };
// cor para estender o cenário acima e abaixo (vertical)
const EXT = { gym: ['#0d0b11', '#b06c3a'], studio: ['#0f0d10', '#b06c3a'], free: ['#100e12', '#2a2c31'] };
const EXTS = { s2c: 'gym', s2d: 'gym', s2f: 'gym', s4a: 'gym', s6a: 'gym', s3f: 'studio', s6b: 'studio', s3e: 'free' };
const ext = sid => VERT && EXTS[sid] ? `<rect x="0" y="${Y0}" width="${W}" height="${-Y0}" fill="${EXT[EXTS[sid]][0]}"/><rect x="0" y="${H}" width="${W}" height="${YB - H}" fill="${EXT[EXTS[sid]][1]}"/>` : '';

// ---------- utilidades ----------
let SEED = 7;
function seed(n) { SEED = n; }
function rnd() { SEED |= 0; SEED = SEED + 0x6D2B79F5 | 0; let t = Math.imul(SEED ^ SEED >>> 15, 1 | SEED); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }
const f = n => Math.round(n * 100) / 100;
const q = s => JSON.stringify(s);
const P = { green: '#19b84a', lime: '#b5d31a', yellow: '#f4d01e', orange: '#ff8c1a', red: '#ff3a1f', teal: '#14a6bd', pink: '#ff4fa3', purple: '#9b5cff' };
const PAL = [P.green, P.lime, P.yellow, P.orange, P.red, P.teal, P.pink];
const STOPS = [[0x19, 0xb8, 0x4a], [0xb5, 0xd3, 0x1a], [0xff, 0x8c, 0x1a], [0xff, 0x3a, 0x1f]];
function gcol(i, n) { // cor do degradê da marca na posição i de n
  const t = n <= 1 ? 0 : i / (n - 1) * (STOPS.length - 1), k = Math.min(STOPS.length - 2, Math.floor(t)), u = t - k;
  return '#' + STOPS[k].map((c, j) => Math.round(c + (STOPS[k + 1][j] - c) * u).toString(16).padStart(2, '0')).join('');
}

// ---------- linha do tempo (código JS emitido) ----------
const A = [];
const HIDE = new Set();
// deixas de efeito sonoro: [tempo, som, ganho] -> motion/smv_institucional/sfx_deixas.json (usado por scripts/smv_institucional_sfx.js)
const CUES = [];
function cue(t, som, g = 1) { CUES.push([f(t), som, f(g)]); }
const USED = new Set();
const use = sel => sel.split(',').forEach(x => USED.add(x.trim()));
function T(sel, from, to, at, dur, ease = 'sine.inOut', extra = '') {
  use(sel);
  A.push(`tl.fromTo(${q(sel)},{attr:{transform:${q(from)}}},{attr:{transform:${q(to)}},duration:${f(dur)},ease:${q(ease)},immediateRender:false${extra}},${f(at)});`);
}
function O(sel, from, to, at, dur, ease = 'power2.out', extra = '') {
  if (from === 0) HIDE.add(sel);
  A.push(`tl.fromTo(${q(sel)},{opacity:${from}},{opacity:${to},duration:${f(dur)},ease:${q(ease)},immediateRender:false${extra}},${f(at)});`);
}
function G(sel, from, to, at) {
  if (from && from.opacity === 0) HIDE.add(sel);
  A.push(`tl.fromTo(${q(sel)},${JSON.stringify(from)},${JSON.stringify(Object.assign({ immediateRender: false }, to))},${f(at)});`);
}
function AT(sel, attr, from, to, at, dur, ease = 'power2.inOut') {
  A.push(`tl.fromTo(${q(sel)},{attr:{${q(attr)}:${q(from)}}},{attr:{${q(attr)}:${q(to)}},duration:${f(dur)},ease:${q(ease)},immediateRender:false},${f(at)});`);
}
function KF(sel, frames, at) { A.push(`tl.to(${q(sel)},{keyframes:${JSON.stringify(frames)},immediateRender:false},${f(at)});`); }
function blink(sel, at) { T(sel, 'scale(1,1)', 'scale(1,0.08)', at, 0.07, 'none'); T(sel, 'scale(1,0.08)', 'scale(1,1)', at + 0.09, 0.08, 'none'); }
function cam(id, from, to, at, dur, ease = 'none') { G(`#${id} .cam`, from, Object.assign({ duration: dur, ease }, to), at); }
function shake(id, at, amp = 16, n = 7) {
  seed(Math.round(at * 100));
  const fr = []; for (let i = 0; i < n; i++) { const k = 1 - i / n; fr.push({ x: f((rnd() - .5) * 2 * amp * k), y: f((rnd() - .5) * 2 * amp * k), duration: .045 }); }
  fr.push({ x: 0, y: 0, duration: .06 });
  KF(`#${id} .shk`, fr, at);
}
function flash(id, at, peak = .85) { cue(at, 'impact', Math.min(1, peak + .2)); O(`#${id}-fl`, 0, peak, at, .05, 'none'); O(`#${id}-fl`, peak, 0, at + .06, .4, 'power2.out'); }
function mouth(id, at) { O(`#${id} .m2`, 0, 1, at, .06, 'none'); O(`#${id} .m1`, 1, 0, at, .06, 'none'); }
// caminhada vista de frente: perna que levanta encurta (escala da canela), braços balançam, corpo quica
function walk(id, a, b, step = .34, som = null) {
  const n = Math.max(1, Math.round((b - a) / step) - 1), r = `,repeat:${n},yoyo:true`;
  // um passo a cada troca de perna; o segundo pé um pouco mais fraco para não soar mecânico
  if (som) for (let k = 0; k <= n + 1; k++) cue(a + k * step + .03, som.s, f(som.g * (k % 2 ? .82 : 1)));
  T(`#${id} .shin-l`, 'scale(1,1)', 'scale(1,0.78)', a, step, 'sine.inOut', r);
  T(`#${id} .shin-r`, 'scale(1,0.78)', 'scale(1,1)', a, step, 'sine.inOut', r);
  T(`#${id} .leg-l`, 'rotate(-3)', 'rotate(4)', a, step, 'sine.inOut', r);
  T(`#${id} .leg-r`, 'rotate(-4)', 'rotate(3)', a, step, 'sine.inOut', r);
  T(`#${id} .arm-l`, 'rotate(16)', 'rotate(2)', a, step, 'sine.inOut', r);
  T(`#${id} .arm-r`, 'rotate(-2)', 'rotate(-16)', a, step, 'sine.inOut', r);
  T(`#${id} .fore-l`, 'rotate(-30)', 'rotate(-6)', a, step, 'sine.inOut', r);
  T(`#${id} .fore-r`, 'rotate(6)', 'rotate(30)', a, step, 'sine.inOut', r);
  T(`#${id} .bob`, 'translate(0,0)', 'translate(0,-10)', a, step / 2, 'sine.inOut', `,repeat:${n * 2 + 1},yoyo:true`);
}
// pulo do mascote com antecipação, estica-e-amassa e aterrissagem
function tjump(id, at, h = 130, times = 1, gap = .85) {
  for (let k = 0; k < times; k++) {
    const t0 = at + k * gap;
    cue(t0 + .1, 'pop', .45); cue(t0 + .6, 'tap', .55);
    T(`#${id} .tsq`, 'scale(1,1)', 'scale(1.16,0.82)', t0, .12, 'power2.out');
    T(`#${id} .tsq`, 'scale(1.16,0.82)', 'scale(0.88,1.14)', t0 + .12, .1, 'power2.out');
    T(`#${id} .bob`, 'translate(0,0)', `translate(0,${-h})`, t0 + .12, .26, 'power2.out');
    T(`#${id} .tsh`, 'scale(1,1)', 'scale(0.55,0.55)', t0 + .12, .26, 'power2.out');
    T(`#${id} .tsq`, 'scale(0.88,1.14)', 'scale(1,1)', t0 + .22, .18, 'sine.out');
    T(`#${id} .bob`, `translate(0,${-h})`, 'translate(0,0)', t0 + .38, .22, 'power2.in');
    T(`#${id} .tsh`, 'scale(0.55,0.55)', 'scale(1,1)', t0 + .38, .22, 'power2.in');
    T(`#${id} .tsq`, 'scale(1,1)', 'scale(1.14,0.86)', t0 + .6, .06, 'power1.out');
    T(`#${id} .tsq`, 'scale(1.14,0.86)', 'scale(1,1)', t0 + .66, .2, 'back.out(3)');
  }
}

// ---------- definições SVG compartilhadas ----------
function defs() {
  const bk = PAL.map((c, i) => `<radialGradient id="gBk${i}"><stop offset="0" stop-color="${c}" stop-opacity=".9"/><stop offset=".6" stop-color="${c}" stop-opacity=".35"/><stop offset="1" stop-color="${c}" stop-opacity="0"/></radialGradient>`).join('');
  return `<svg width="0" height="0" style="position:absolute"><defs>${bk}
<radialGradient id="gBkW"><stop offset="0" stop-color="#fff4dc" stop-opacity=".9"/><stop offset=".6" stop-color="#ffd9a0" stop-opacity=".3"/><stop offset="1" stop-color="#ffd9a0" stop-opacity="0"/></radialGradient>
<radialGradient id="gAura"><stop offset="0" stop-color="#ffe27a" stop-opacity=".65"/><stop offset=".45" stop-color="#ff8c1a" stop-opacity=".25"/><stop offset="1" stop-color="#19b84a" stop-opacity="0"/></radialGradient>
<linearGradient id="gRay" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff1d0" stop-opacity=".55"/><stop offset="1" stop-color="#ffcf8a" stop-opacity="0"/></linearGradient>
<linearGradient id="gTri" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#19b84a"/><stop offset=".38" stop-color="#b5d31a"/><stop offset=".68" stop-color="#ff8c1a"/><stop offset="1" stop-color="#ff3a1f"/></linearGradient>
<linearGradient id="gTriV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4fd05a"/><stop offset=".35" stop-color="#c2d81e"/><stop offset=".7" stop-color="#ff9a1c"/><stop offset="1" stop-color="#ff4a22"/></linearGradient>
<linearGradient id="gShadeV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".28"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="gShade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".28"/></linearGradient>
<linearGradient id="gBody" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".14"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".26"/></linearGradient>
<linearGradient id="gRain" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#19b84a"/><stop offset=".25" stop-color="#b5d31a"/><stop offset=".5" stop-color="#ff8c1a"/><stop offset=".75" stop-color="#ff3a1f"/><stop offset="1" stop-color="#14a6bd"/></linearGradient>
<linearGradient id="gRainU" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1920" y2="0"><stop offset="0" stop-color="#19b84a"/><stop offset=".3" stop-color="#b5d31a"/><stop offset=".55" stop-color="#ff8c1a"/><stop offset=".8" stop-color="#ff3a1f"/><stop offset="1" stop-color="#14a6bd"/></linearGradient>
<linearGradient id="gWood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4e2b17"/><stop offset="1" stop-color="#b06c3a"/></linearGradient>
<linearGradient id="gWallL" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#eadbe6"/><stop offset="1" stop-color="#c7b3cf"/></linearGradient>
<linearGradient id="gWallR" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#f3e8ea"/><stop offset="1" stop-color="#cdbfcc"/></linearGradient>
<linearGradient id="gCeil" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d0b11"/><stop offset="1" stop-color="#2e1f30"/></linearGradient>
<linearGradient id="gNight" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#060918"/><stop offset=".6" stop-color="#18133c"/><stop offset="1" stop-color="#3b1c4c"/></linearGradient>
<linearGradient id="gDusk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1b1645"/><stop offset=".55" stop-color="#7a3a6b"/><stop offset="1" stop-color="#ff9a4a"/></linearGradient>
<linearGradient id="gDawn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b2a5a"/><stop offset=".55" stop-color="#ff8f5a"/><stop offset="1" stop-color="#ffd38a"/></linearGradient>
<linearGradient id="gGlass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffd7a0"/><stop offset="1" stop-color="#ff7aa8"/></linearGradient>
<linearGradient id="gSepia" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#dcb98d"/><stop offset="1" stop-color="#b48a5c"/></linearGradient>
<radialGradient id="gWarm"><stop offset="0" stop-color="#ffe2b0" stop-opacity=".95"/><stop offset="1" stop-color="#ffb060" stop-opacity="0"/></radialGradient>
<radialGradient id="gVig" cx=".5" cy=".5" r=".72"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".72"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="18" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
<filter id="blur12" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter>
</defs></svg>`;
}

// ---------- registro de personagens (para a vida "parada": respirar, piscar, balançar) ----------
let CUR = null;
const CHARS = {};
function reg(id, kind, x) { (CHARS[CUR] = CHARS[CUR] || []).push(Object.assign({ id, kind }, x)); }

// ---------- personagens ----------
// Pessoa estilizada, de frente; origem nos pés. Grupos: .pos .bob .leg-l/.shin-l .breath .head/.hsw .arm-l/.fore-l .eyes .blink .m1/.m2 .pony
function person(o) {
  const sil = !!o.sil, back = sil || !!o.back;
  reg(o.id, 'p', { closed: o.face === 'closed' || back, pony: o.hair === 'curlyPony' && !sil });
  const sk = o.skin || '#c99a74', hc = o.hairColor || '#2a1d17', top = o.topColor || '#1b1c22', pants = o.pants || '#1a1c24', shoes = o.shoes || '#f2f2f2';
  const S = c => sil ? '#0b0910' : c;
  const sit = o.pose === 'sit', hipY = sit ? -180 : -250, thigh = sit ? 44 : 118, shin = sit ? 128 : 120;
  const tt = hipY - 222, sh = tt + 26, hy = tt - 30;
  const ar = o.armRot || [8, -8], fr = o.foreRot || [-10, 10];
  const leg = (side, x) => `<g transform="translate(${x},${hipY})"><g class="leg-${side}" transform="rotate(0)"><rect x="-25" y="-6" width="50" height="${thigh + 18}" rx="25" fill="${S(pants)}"/>
<g transform="translate(0,${thigh})"><g class="shin-${side}" transform="scale(1,1)"><rect x="-23" y="-6" width="46" height="${shin}" rx="23" fill="${S(pants)}"/><ellipse cx="${side === 'l' ? -6 : 6}" cy="${shin - 4}" rx="36" ry="17" fill="${S(shoes)}"/></g></g></g></g>`;
  const upper = o.top === 'hoodie'
    ? `<rect x="-21" y="-12" width="42" height="124" rx="21" fill="${S(top)}"/>`
    : `<rect x="-19" y="40" width="38" height="72" rx="19" fill="${S(sk)}"/><rect x="-22" y="-12" width="44" height="80" rx="22" fill="${S(top)}"/>`;
  const fore = `<rect x="-17" y="-10" width="34" height="116" rx="17" fill="${S(o.top === 'hoodie' ? top : sk)}"/>${o.top === 'hoodie' && !sil ? '<rect x="-18" y="86" width="36" height="14" rx="7" fill="#000" opacity=".15"/>' : ''}<circle cx="0" cy="110" r="21" fill="${S(sk)}"/>`;
  const arm = (side, x, r, fr2) => `<g transform="translate(${x},${sh})"><g class="arm-${side}" transform="rotate(${r})">${upper}<g transform="translate(0,100)"><g class="fore-${side}" transform="rotate(${fr2})">${fore}</g></g></g></g>`;
  let det = '';
  if (!sil) {
    if (o.top === 'polo') det = `<path d="M-30,${tt + 4} L0,${tt + 46} L30,${tt + 4}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="7" stroke-linejoin="round"/><path d="M38,${tt + 74} l20,-34 l20,34 z" fill="url(#gTri)"/>`;
    else if (o.top === 'hoodie') det = `<path d="M-62,${tt + 8} Q0,${tt + 74} 62,${tt + 8}" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="20" stroke-linecap="round"/><rect x="-60" y="${tt + 130}" width="120" height="62" rx="20" fill="#000" fill-opacity=".14"/><path d="M-16,${tt + 40} v52 M16,${tt + 40} v52" stroke="#eee" stroke-width="5" stroke-linecap="round"/>`;
    else det = `<path d="M-30,${tt + 2} Q0,${tt + 32} 30,${tt + 2}" stroke="#000" stroke-opacity=".22" stroke-width="7" fill="none"/>`;
    if (o.badge) det += `<path d="M-30,${tt + 6} L-4,${tt + 104} L22,${tt + 6}" fill="none" stroke="${P.teal}" stroke-width="5"/><rect x="-20" y="${tt + 100}" width="32" height="40" rx="5" fill="#f4f4f4"/>`;
    det += `<path d="M-78,${tt + 50} Q-88,${tt + 130} -78,${tt + 205}" stroke="#fff" stroke-opacity=".2" stroke-width="6" fill="none" stroke-linecap="round"/>`;
  }
  let hairB = '', hairF = '';
  const hs = o.hair || 'short';
  if (hs === 'curlyPony') {
    hairB = `<g transform="translate(46,-138)"><g class="pony" transform="rotate(0)">` + [[6, -12, 28], [34, 10, 26], [50, 40, 24], [54, 70, 22], [48, 96, 18]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${S(hc)}"/>`).join('') + `</g></g>`;
    for (let a = 195; a <= 345; a += 18) { const rad = a * Math.PI / 180; hairF += `<circle cx="${f(70 * Math.cos(rad))}" cy="${f(-72 + 80 * Math.sin(rad))}" r="25" fill="${S(hc)}"/>`; }
    hairF += `<ellipse cx="0" cy="-132" rx="60" ry="26" fill="${S(hc)}"/>`;
  } else if (hs === 'bun') {
    hairB = `<circle cx="0" cy="-160" r="32" fill="${S(hc)}"/>`;
    hairF = `<path d="M-72,-70 C-80,-150 -30,-160 0,-158 C30,-160 80,-150 72,-70 C66,-118 34,-128 0,-128 C-34,-128 -66,-118 -72,-70 Z" fill="${S(hc)}"/>`;
  } else if (hs === 'long') {
    hairB = `<rect x="-82" y="-130" width="164" height="150" rx="60" fill="${S(hc)}"/>`;
    hairF = `<path d="M-74,-60 C-84,-150 -30,-162 0,-160 C30,-162 84,-150 74,-60 C68,-110 34,-128 0,-128 C-34,-128 -68,-110 -74,-60 Z" fill="${S(hc)}"/>`;
  } else if (hs === 'afro') {
    hairB = `<circle cx="0" cy="-96" r="96" fill="${S(hc)}"/>`;
    hairF = `<path d="M-70,-90 C-70,-150 70,-150 70,-90 C50,-120 -50,-120 -70,-90 Z" fill="${S(hc)}"/>`;
  } else if (hs === 'buzz') {
    hairF = `<path d="M-70,-92 C-72,-150 72,-150 70,-92 C52,-124 -52,-124 -70,-92 Z" fill="${S(hc)}" fill-opacity=".92"/>`;
  } else {
    hairF = `<path d="M-72,-78 C-80,-150 -30,-170 8,-166 C56,-162 80,-132 72,-78 C64,-112 30,-126 0,-124 C-34,-122 -62,-110 -72,-78 Z" fill="${S(hc)}"/>`;
    if (o.grey && !sil) hairF += `<rect x="-75" y="-106" width="10" height="32" rx="5" fill="#a29c95"/><rect x="65" y="-106" width="10" height="32" rx="5" fill="#a29c95"/>`;
  }
  if (back) hairF = `<ellipse cx="0" cy="-74" rx="71" ry="77" fill="${S(hc)}"/>` + hairF;
  const MOUTH = {
    smile: `<path d="M-20,-38 Q0,-20 20,-38" stroke="#6b2a1c" stroke-width="5.5" fill="none" stroke-linecap="round"/>`,
    big: `<path d="M-26,-42 Q0,-6 26,-42 Z" fill="#6b2a1c"/><path d="M-20,-41 L20,-41 L17,-34 L-17,-34 Z" fill="#fff"/>`,
    wow: `<ellipse cx="0" cy="-32" rx="10" ry="13" fill="#5a2016"/>`,
    shy: `<path d="M-12,-36 Q0,-27 12,-36" stroke="#6b2a1c" stroke-width="5" fill="none" stroke-linecap="round"/>`,
    closed: `<path d="M-16,-38 Q0,-26 16,-38" stroke="#6b2a1c" stroke-width="5" fill="none" stroke-linecap="round"/>`,
  };
  let face = '';
  if (!back) {
    const fc = o.face || 'smile';
    const eyes = fc === 'closed'
      ? `<path d="M-34,-2 Q-25,7 -16,-2 M16,-2 Q25,7 34,-2" stroke="#1d1410" stroke-width="5" fill="none" stroke-linecap="round"/>`
      : `<ellipse cx="-25" cy="0" rx="8.5" ry="11" fill="#1d1410"/><ellipse cx="25" cy="0" rx="8.5" ry="11" fill="#1d1410"/><circle cx="-22" cy="-4" r="3" fill="#fff"/><circle cx="28" cy="-4" r="3" fill="#fff"/>`;
    const browY = fc === 'shy' || fc === 'wow' ? -110 : -104;
    face = `<g transform="translate(0,-76)"><g class="eyes" transform="translate(0,0)"><g class="blink" transform="scale(1,1)">${eyes}</g></g></g>
<path d="M-38,${browY} Q-25,${browY - 8} -12,${browY + 1} M12,${browY + 1} Q25,${browY - 8} 38,${browY}" stroke="${hc}" stroke-width="6" fill="none" stroke-linecap="round"/>
<ellipse cx="-44" cy="-50" rx="13" ry="7" fill="#ff6a6a" opacity=".3"/><ellipse cx="44" cy="-50" rx="13" ry="7" fill="#ff6a6a" opacity=".3"/>
<g class="m1">${MOUTH[fc] || ''}</g><g class="m2" opacity="0">${MOUTH[o.face2 || 'big']}</g>`;
  }
  const rim = sil ? '' : `<path d="M-62,-112 Q-80,-72 -60,-28" stroke="#fff" stroke-opacity=".22" stroke-width="5" fill="none" stroke-linecap="round"/>`;
  const head = `<g transform="translate(0,${hy})"><g class="head" transform="rotate(0)"><g class="hsw" transform="rotate(0)">${hairB}
<ellipse cx="-70" cy="-66" rx="14" ry="18" fill="${S(sk)}"/><ellipse cx="70" cy="-66" rx="14" ry="18" fill="${S(sk)}"/>
<ellipse cx="0" cy="-72" rx="70" ry="76" fill="${S(sk)}"/>${sil ? '' : '<ellipse cx="20" cy="-62" rx="52" ry="64" fill="#000" fill-opacity=".06"/>'}${rim}${face}${hairF}</g></g></g>`;
  return `<g id="${o.id}" transform="translate(${o.x},${o.y}) scale(${o.s || 1})"><ellipse cx="0" cy="4" rx="100" ry="18" fill="#000" opacity="${sil ? 0 : .3}"/>
<g class="pos" transform="${o.pos || 'translate(0,0)'}"><g class="bob" transform="translate(0,0)">
${leg('l', -30)}${leg('r', 30)}
<g class="breath" transform="translate(0,0)">
<rect x="-19" y="${tt - 40}" width="38" height="52" rx="12" fill="${S(sk)}"/>
<rect x="-88" y="${tt}" width="176" height="232" rx="58" fill="${S(top)}"/>${sil ? '' : `<rect x="-88" y="${tt}" width="176" height="232" rx="58" fill="url(#gBody)"/>`}${det}
${head}${arm('l', -84, ar[0], fr[0])}${arm('r', 84, ar[1], fr[1])}
</g></g></g></g>`;
}

// Mascote "Tri" (nome provisório). Grupos: .pos .bob .thov (flutuar) .tsq (estica-e-amassa) .tarm-l/r .blink .pup .m1/.m2 .aura .tw .tsh
function tri(o) {
  // v2 (26/11): simétrico. Degradê vertical, olhos e pupilas centrados, braços iguais saindo das laterais (atrás do corpo),
  // pernas presas ao corpo, faixa interna igual dos dois lados (como o símbolo da logo).
  const sil = !!o.sil, closed = !!o.closed;
  reg(o.id, 't', { closed: closed || sil, sil });
  const body = 'M-18,-236 Q0,-262 18,-236 L128,-62 Q142,-36 112,-36 L-112,-36 Q-142,-36 -128,-62 Z';
  const eyes = closed
    ? `<path d="M-54,-2 Q-34,13 -14,-2 M14,-2 Q34,13 54,-2" stroke="#14161c" stroke-width="7" fill="none" stroke-linecap="round"/>`
    : `<ellipse cx="-34" cy="0" rx="23" ry="27" fill="#fff"/><ellipse cx="34" cy="0" rx="23" ry="27" fill="#fff"/><g class="pup" transform="translate(0,0)"><circle cx="-34" cy="4" r="13" fill="#14161c"/><circle cx="34" cy="4" r="13" fill="#14161c"/><circle cx="-29" cy="-2" r="4.5" fill="#fff"/><circle cx="39" cy="-2" r="4.5" fill="#fff"/></g>`;
  const inner = sil
    ? `<path d="${body}" fill="#0b0910" stroke="url(#gTri)" stroke-width="7" filter="url(#glow)" class="tglow"/>`
    : `<path d="${body}" fill="url(#gTriV)"/>
<path d="M0,-200 L92,-64 L-92,-64 Z" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="11" stroke-linejoin="round"/>
<path d="${body}" fill="url(#gShadeV)"/>
<path d="M-34,-176 Q-20,-206 -6,-222" stroke="#fff" stroke-opacity=".5" stroke-width="7" fill="none" stroke-linecap="round"/>
<g transform="translate(0,-122)"><g class="eyes" transform="translate(0,0)"><g class="blink" transform="scale(1,1)">${eyes}</g></g></g>
<path d="M-48,-160 Q-34,-168 -20,-161 M20,-161 Q34,-168 48,-160" stroke="#3a1208" stroke-width="5" fill="none" stroke-linecap="round" opacity=".75"/>
<g class="m1"><path d="M-15,-78 Q0,-64 15,-78" stroke="#3a1208" stroke-width="5" fill="none" stroke-linecap="round"/></g>
<g class="m2" opacity="0"><path d="M-20,-84 Q0,-52 20,-84 Z" fill="#3a1208"/><path d="M-10,-64 Q0,-58 10,-64 Q0,-55 -10,-64" fill="#ff6a6a"/></g>
<ellipse cx="-62" cy="-84" rx="12" ry="7" fill="#ff3a6a" opacity=".35"/><ellipse cx="62" cy="-84" rx="12" ry="7" fill="#ff3a6a" opacity=".35"/>
<g transform="translate(-44,-206)"><path class="tw" d="M0,-16 L4,-4 L16,0 L4,4 L0,16 L-4,4 L-16,0 L-4,-4 Z" fill="#fff" transform="scale(0)"/></g>`;
  const armC = sil ? '#0b0910' : '#f08a1c';
  const ar = o.armRot || [40, -40];
  const legC = sil ? '#0b0910' : '#2a3240', footC = sil ? '#0b0910' : '#1b212b';
  const arm = (side, x, r) => `<g transform="translate(${x},-100)"><g class="tarm-${side}" transform="rotate(${r})"><rect x="-11" y="-6" width="22" height="66" rx="11" fill="${armC}"/><circle cx="0" cy="62" r="14" fill="${armC}"/></g></g>`;
  const leg = (side, x) => `<g transform="translate(${x},-52)"><g class="tleg-${side}" transform="rotate(0)"><rect x="-15" y="0" width="30" height="54" rx="14" fill="${legC}"/><ellipse cx="${side === 'l' ? -5 : 5}" cy="52" rx="24" ry="12" fill="${footC}"/></g></g>`;
  return `<g id="${o.id}" transform="translate(${o.x},${o.y}) scale(${o.s || 1})"><ellipse class="tsh" transform="scale(1,1)" cx="0" cy="4" rx="112" ry="16" fill="#000" opacity="${sil ? 0 : .32}"/>
<g class="pos" transform="${o.pos || 'translate(0,0)'}"><g class="bob" transform="translate(0,0)"><g class="thov" transform="translate(0,0)"><g class="tsq" transform="scale(1,1)">
${sil ? '' : '<ellipse class="aura" cx="0" cy="-140" rx="200" ry="180" fill="url(#gAura)" opacity=".45"/>'}
${leg('l', -46)}${leg('r', 46)}${arm('l', -100, ar[0])}${arm('r', 100, ar[1])}
${inner}</g></g></g></g></g>`;
}

const COACH = { skin: '#9a6440', hair: 'curlyPony', hairColor: '#24170f', top: 'polo', topColor: '#1b1c22', pants: '#16171d', shoes: '#f5f5f5', badge: true };
const ALUNO = { skin: '#c99a74', hair: 'short', grey: true, hairColor: '#2b2420', top: 'hoodie', topColor: '#8a8f99', pants: '#2e3240', shoes: '#dcdcdc' };
const coach = o => person(Object.assign({}, COACH, o));
const aluno = o => person(Object.assign({}, ALUNO, o));
const EXTRAS = [
  { skin: '#e0b48f', hair: 'bun', hairColor: '#5a3a22', top: 'tee', topColor: P.green },
  { skin: '#7a4a2c', hair: 'afro', hairColor: '#1a120c', top: 'tee', topColor: P.orange },
  { skin: '#f0c9a6', hair: 'long', hairColor: '#3a2416', top: 'tee', topColor: '#5ec8ef' },
  { skin: '#b07a52', hair: 'buzz', hairColor: '#1d1510', top: 'polo', topColor: '#1b1c22' },
  { skin: '#d9a882', hair: 'short', hairColor: '#2a1d17', top: 'tee', topColor: '#9aa0a8' },
  { skin: '#8c5a3a', hair: 'long', hairColor: '#120c08', top: 'tee', topColor: P.pink },
  { skin: '#c48c62', hair: 'bun', hairColor: '#24170f', top: 'tee', topColor: P.lime },
  { skin: '#e8bf9a', hair: 'buzz', hairColor: '#6b4a2a', top: 'tee', topColor: P.teal },
];
const extra = (i, o) => person(Object.assign({ face: ['smile', 'big', 'smile', 'smile', 'big'][i % 5] }, EXTRAS[i % EXTRAS.length], o));

// ---------- efeitos ----------
const vig = `<rect ${FULL} fill="url(#gVig)"/>`;
// luzes desfocadas (primeiro plano), cada uma com deriva própria
function bokeh(sid, n, sd, a, b, opts = {}) {
  seed(sd);
  let s = '';
  for (let i = 0; i < n; i++) {
    const r = (opts.rmin || 40) + rnd() * ((opts.rmax || 110) - (opts.rmin || 40)), x = rnd() * W, y = (opts.ymin || 0) + rnd() * ((opts.ymax || H) - (opts.ymin || 0));
    const g = opts.warm ? 'gBkW' : `gBk${Math.floor(rnd() * PAL.length)}`;
    s += `<circle id="${sid}-bk${i}" cx="${f(x)}" cy="${f(y)}" r="${f(r)}" fill="url(#${g})" opacity="${f((opts.op || .35) * (.5 + rnd() * .5))}"/>`;
    G(`#${sid}-bk${i}`, { x: 0, y: 0 }, { x: f((rnd() - .5) * 160), y: f(-60 - rnd() * 160), duration: f(b - a), ease: 'none' }, a);
  }
  return s;
}
// poeira/partículas pequenas subindo devagar
function dust(sid, n, sd, a, b, box, col = '#ffe7c0') {
  seed(sd);
  let s = '';
  for (let i = 0; i < n; i++) {
    s += `<circle id="${sid}-du${i}" cx="${f(box[0] + rnd() * box[2])}" cy="${f(box[1] + rnd() * box[3])}" r="${f(1.6 + rnd() * 3.2)}" fill="${col}" opacity="${f(.35 + rnd() * .55)}"/>`;
    G(`#${sid}-du${i}`, { x: 0, y: 0 }, { x: f((rnd() - .5) * 70), y: f(-40 - rnd() * 120), duration: f(b - a), ease: 'sine.inOut' }, a);
  }
  return s;
}
// raios de luz volumétricos a partir de um ponto
function rays(id, cx, cy, n, len, spread, base, op = .28) {
  let s = `<g id="${id}" style="mix-blend-mode:screen">`;
  for (let i = 0; i < n; i++) { const a = (base - spread / 2 + spread * i / Math.max(1, n - 1)) * Math.PI / 180, w = 40 + (i % 3) * 30; const x2 = cx + Math.cos(a) * len, y2 = cy + Math.sin(a) * len, nx = -Math.sin(a) * w, ny = Math.cos(a) * w; s += `<polygon class="ry" points="${f(cx)},${f(cy)} ${f(x2 + nx)},${f(y2 + ny)} ${f(x2 - nx)},${f(y2 - ny)}" fill="url(#gRay)" opacity="${op}"/>`; }
  return s + '</g>';
}
function sparks(id, cx, cy, n = 10, r1 = 40, r2 = 120) {
  let s = `<g id="${id}" transform="translate(${cx},${cy}) scale(0)" filter="url(#glow)">`;
  for (let i = 0; i < n; i++) s += `<line x1="0" y1="${-r1}" x2="0" y2="${-r2}" stroke="${PAL[i % PAL.length]}" stroke-width="10" stroke-linecap="round" transform="rotate(${f(i * 360 / n)})"/>`;
  return s + '</g>';
}
function burst(id, cx, cy, at, sc = 1.3) { cue(at, 'sparkle', .7); T(`#${id}`, `translate(${cx},${cy}) scale(0)`, `translate(${cx},${cy}) scale(${sc})`, at, .4, 'power3.out'); O(`#${id}`, 1, 0, at + .45, .4); }

// títulos letra a letra (cada letra com a sua cor do degradê, quando colorido)
function kt(id, text, cls, style = '', colored = false) {
  const ch = [...text]; const n = ch.filter(c => c !== ' ').length; let k = 0;
  return `<p id="${id}" class="${cls} kt" style="${style}">` + ch.map(c => c === ' ' ? '<span class="sp">&nbsp;</span>' : `<span class="ch" style="${colored ? `color:${gcol(k++, n)}` : ''}">${c}</span>`).join('') + '</p>';
}
function ktIn(id, at, mode = 'up', each = .035) {
  cue(at, mode === 'blur' ? 'shimmer' : 'swish', mode === 'blur' ? .6 : .5);
  const fromM = { up: { y: 110, opacity: 0, rotation: 10 }, blur: { opacity: 0, scale: 1.8, filter: 'blur(14px)' }, drop: { y: -140, opacity: 0, rotation: -14 } }[mode];
  const toM = { up: { y: 0, opacity: 1, rotation: 0 }, blur: { opacity: 1, scale: 1, filter: 'blur(0px)' }, drop: { y: 0, opacity: 1, rotation: 0 } }[mode];
  G(`#${id} .ch`, fromM, Object.assign({}, toM, { duration: .55, ease: mode === 'blur' ? 'power3.out' : 'back.out(1.8)', stagger: each }), at);
}

// ---------- cenários (1920x1080) ----------
function bgGym(o = {}) {
  let s = `<polygon points="0,0 1920,0 1920,250 1240,420 680,420 0,250" fill="url(#gCeil)"/>
<polygon points="0,250 680,420 680,600 0,880" fill="url(#gWallL)"/><polygon points="1920,250 1240,420 1240,600 1920,880" fill="url(#gWallR)"/>
<rect x="680" y="420" width="560" height="180" fill="#e4dbe6"/><rect x="860" y="448" width="200" height="100" fill="#fff8e6" opacity=".85"/>
<polygon points="0,880 680,600 1240,600 1920,880 1920,1080 0,1080" fill="url(#gWood)"/>`;
  for (let i = -9; i <= 9; i++) s += `<line x1="${960 + i * 30}" y1="600" x2="${960 + i * 230}" y2="1080" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`;
  s += `<ellipse cx="960" cy="760" rx="520" ry="90" fill="#fff4dc" opacity=".14" filter="url(#blur30)"/>`;
  const leds = [[600, 40, 1320, 40, 1400, 130, 520, 130, 12], [700, 170, 1220, 170, 1260, 240, 660, 240, 9], [780, 290, 1140, 290, 1160, 330, 760, 330, 6], [830, 370, 1090, 370, 1100, 395, 820, 395, 4]];
  s += `<g class="led" filter="url(#glow)">` + leds.map(l => `<polygon points="${l[0]},${l[1]} ${l[2]},${l[3]} ${l[4]},${l[5]} ${l[6]},${l[7]}" fill="none" stroke="#fff4dc" stroke-width="${l[8]}"/>`).join('') + `</g>`;
  const cc = [P.orange, P.yellow, P.red, P.pink, P.purple];
  s += `<g class="chev" filter="url(#glow)">` + cc.map((c, i) => { const x = 60 + i * 72, z = 56 - i * 7, y = 560 - i * 12; return `<polyline points="${x - z * .5},${y - z} ${x + z * .5},${y} ${x - z * .5},${y + z}" fill="none" stroke="${c}" stroke-width="${11 - i}" stroke-linecap="round" stroke-linejoin="round"/>`; }).join('') + `</g>`;
  s += `<g fill="none" stroke="${P.teal}" stroke-linejoin="round"><polygon points="1890,330 1430,560 1890,800" stroke-width="26"/><polygon points="1830,410 1540,560 1830,710" stroke-width="14"/></g>`;
  s += `<rect x="30" y="560" width="100" height="330" rx="10" fill="#c8962e"/><rect x="44" y="580" width="22" height="290" fill="#7a5a18"/>
<rect x="170" y="575" width="80" height="250" rx="8" fill="#c8962e"/><rect x="290" y="585" width="60" height="180" rx="6" fill="#b9892a"/><rect x="380" y="590" width="44" height="120" rx="5" fill="#a87c26"/>
<polygon points="1920,900 1680,700 1620,700 1820,900" fill="#16181e"/><rect x="1650" y="640" width="110" height="60" rx="8" fill="${P.teal}" opacity=".9"/>
<polygon points="1600,690 1480,610 1450,610 1550,690" fill="#16181e"/><rect x="1470" y="575" width="64" height="36" rx="5" fill="${P.teal}" opacity=".85"/>
<polygon points="1440,605 1380,560 1360,560 1410,605" fill="#16181e"/>`;
  if (o.dawn) s += `<polygon points="1920,250 1920,700 900,1080 400,1080" fill="#ffcf80" opacity=".2"/><rect ${FULL} fill="#ff9a4a" opacity=".12"/>`;
  if (o.dim) s += `<rect ${FULL} fill="#06040a" opacity="${o.dim}"/>`;
  return s + vig;
}
function bgStudio(beams = true) {
  seed(31);
  let s = `<rect width="${W}" height="300" fill="#0f0d10"/><rect x="0" y="290" width="${W}" height="420" fill="#c4874a"/>`;
  for (let i = 0; i < 260; i++) s += `<rect x="${f(rnd() * W)}" y="${f(300 + rnd() * 400)}" width="${f(14 + rnd() * 30)}" height="${f(6 + rnd() * 12)}" rx="3" fill="${rnd() > .5 ? '#a86a33' : '#dba468'}" opacity=".5"/>`;
  for (let x = 200; x < W; x += 200) s += `<line x1="${x}" y1="300" x2="${x}" y2="700" stroke="#8a5a2c" stroke-opacity=".55" stroke-width="4"/>`;
  s += `<rect x="0" y="280" width="${W}" height="30" fill="#1c2430"/><rect x="260" y="360" width="1400" height="300" fill="#2a2430" opacity=".5" stroke="#1a1418" stroke-width="10"/>
<polygon points="420,360 520,360 380,660 280,660" fill="#fff" opacity=".06"/>
<g class="led" filter="url(#glow)"><polygon points="640,110 1280,110 1370,240 550,240" fill="none" stroke="#fff4dc" stroke-width="12"/></g>
<polygon points="0,700 ${W},700 ${W},${H} 0,${H}" fill="url(#gWood)"/>`;
  for (let i = -9; i <= 9; i++) s += `<line x1="${960 + i * 100}" y1="700" x2="${960 + i * 250}" y2="${H}" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`;
  s += `<g class="mood"><circle cx="160" cy="430" r="260" fill="${P.green}" opacity=".35" filter="url(#blur30)"/><circle cx="1760" cy="450" r="280" fill="${P.pink}" opacity=".32" filter="url(#blur30)"/><circle cx="960" cy="340" r="300" fill="${P.orange}" opacity=".22" filter="url(#blur30)"/></g>`;
  if (beams) s += `<g class="beams" style="mix-blend-mode:screen">` + [[300, P.green], [780, P.pink], [1140, P.yellow], [1620, P.teal]].map(([x, c], i) => `<g transform="translate(${x},290)"><g class="beam" id="bm${i}" transform="rotate(${i % 2 ? 14 : -14})"><polygon points="0,0 -150,820 150,820" fill="${c}" opacity=".16"/></g></g>`).join('') + `</g>`;
  return s + vig;
}
function bgFree() {
  let s = `<rect width="${W}" height="260" fill="#100e12"/><rect x="0" y="250" width="${W}" height="420" fill="#c4561f"/>`;
  for (let x = 0; x < W; x += 26) s += `<rect x="${x}" y="250" width="9" height="420" fill="#8f3a12" opacity=".5"/>`;
  s += `<g class="led" filter="url(#glow)"><polygon points="560,60 1360,60 1440,190 480,190" fill="none" stroke="#fff4dc" stroke-width="13"/></g>
<polygon points="0,670 ${W},670 ${W},${H} 0,${H}" fill="#2a2c31"/>`;
  for (let i = -10; i <= 10; i++) s += `<line x1="${960 + i * 80}" y1="670" x2="${960 + i * 210}" y2="${H}" stroke="#16171a" stroke-width="4"/>`;
  for (let y of [720, 790, 880, 1000]) s += `<line x1="0" y1="${y}" x2="${W}" y2="${y}" stroke="#16171a" stroke-width="4"/>`;
  s += `<g stroke="#e2203a" stroke-width="18" fill="none" stroke-linecap="round"><path d="M80,690 L170,330 L260,690 M110,560 L230,560"/><path d="M1660,690 L1750,340 L1840,690 M1690,570 L1810,570"/><path d="M430,680 L470,450 L510,680"/><path d="M1410,680 L1450,450 L1490,680"/></g>
<circle cx="110" cy="560" r="54" fill="#111"/><circle cx="110" cy="560" r="18" fill="#333"/><circle cx="1810" cy="570" r="54" fill="#111"/><circle cx="1810" cy="570" r="18" fill="#333"/>`;
  return s + vig;
}
function bgNight(o = {}) {
  seed(o.seed || 11);
  let s = `<rect ${FULL} fill="url(#${o.sky || 'gNight'})"/>`;
  if (!o.noMoon) s += `<circle cx="1640" cy="170" r="50" fill="#f6efd8" filter="url(#glow)"/>`;
  for (let i = 0; i < 90; i++) s += `<circle class="st" cx="${f(rnd() * W)}" cy="${f(Y0 + rnd() * (520 - Y0))}" r="${f(1 + rnd() * 2.4)}" fill="#fff" opacity="${f(.3 + rnd() * .6)}"/>`;
  let x = -20;
  while (x < W) { const w = 100 + rnd() * 160, h = 180 + rnd() * 260, y = 900 - h; s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h + 100)}" fill="#120f26"/>`; for (let k = 0; k < 5; k++) s += `<rect x="${f(x + 14 + rnd() * (w - 40))}" y="${f(y + 20 + rnd() * (h - 60))}" width="14" height="18" fill="#ffcf7a" opacity="${f(.3 + rnd() * .5)}"/>`; x += w + 8; }
  s += `<rect x="0" y="900" width="${W}" height="${YB - 900}" fill="#0d0b18"/><rect x="0" y="900" width="${W}" height="8" fill="#2a2440"/>
<g class="trails"><rect x="-1800" y="1000" width="1200" height="6" rx="3" fill="#ff3a3a" opacity=".7" filter="url(#glow)"/><rect x="300" y="1020" width="900" height="5" rx="3" fill="#fff6d8" opacity=".7" filter="url(#glow)"/><rect x="2100" y="985" width="1000" height="6" rx="3" fill="#ff3a3a" opacity=".6" filter="url(#glow)"/></g>`;
  return s;
}
function facade(id, x, y, w, h) {
  const gx = x + 40, gy = y + 250, gw = w - 80, gh = h - 330;
  let inner = `<g filter="url(#glow)">`;
  for (let i = 0; i < 3; i++) inner += `<line x1="${gx + 40}" y1="${gy + 26 + i * 30}" x2="${gx + gw - 40}" y2="${gy + 26 + i * 30}" stroke="#fff6e0" stroke-width="6"/>`;
  [P.orange, P.yellow, P.pink, P.purple].forEach((c, i) => { const cx = gx + 60 + i * 50, cy = gy + gh * .6; inner += `<polyline points="${cx - 15},${cy - 28} ${cx + 15},${cy} ${cx - 15},${cy + 28}" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round"/>`; });
  inner += `</g>`;
  for (let i = 0; i < 5; i++) { const px = gx + gw * .4 + i * gw * .11; inner += `<g class="ppl"><circle cx="${f(px)}" cy="${gy + gh - 120}" r="20" fill="#2a1630"/><rect x="${f(px - 24)}" y="${gy + gh - 98}" width="48" height="98" rx="20" fill="#2a1630"/></g>`; }
  let mull = '';
  for (let i = 1; i < 6; i++) mull += `<line x1="${f(gx + gw * i / 6)}" y1="${gy}" x2="${f(gx + gw * i / 6)}" y2="${gy + gh}" stroke="#0c0b12" stroke-width="6"/>`;
  return `<g id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#1d1a2b"/><rect x="${x - 10}" y="${y - 14}" width="${w + 20}" height="22" fill="#2a2640"/>
<rect x="${x + 40}" y="${y + 40}" width="${w - 80}" height="170" rx="10" fill="#0b0a10" stroke="#2b2838" stroke-width="4"/>
<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="#151a2c"/>
<g class="on"><rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="url(#gGlass)" opacity=".9"/>${inner}</g>${mull}
<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="none" stroke="#0c0b12" stroke-width="10"/>
<ellipse class="spill" cx="${x + w / 2}" cy="${y + h + 30}" rx="${w * .55}" ry="50" fill="#ffb27a" opacity=".22" filter="url(#blur30)"/></g>`;
}
// primeiro plano desfocado: haltere e anilha (academia)
const fgGym = () => `<g opacity=".95"><rect x="-60" y="900" width="420" height="70" rx="30" fill="#0c0b10"/><rect x="-40" y="820" width="90" height="230" rx="20" fill="#14121a"/><rect x="250" y="830" width="90" height="220" rx="20" fill="#14121a"/>
<circle cx="1800" cy="980" r="190" fill="#0c0b10"/><circle cx="1800" cy="980" r="60" fill="#1c1a22"/></g>`;

// ---------- logo (PNGs transparentes gerados com FFmpeg a partir das imagens enviadas) ----------
const logo = (src, w) => `<img class="logo" src="assets/${src}" style="width:${f(w)}px">`;
const nomeBranco = w => logo('nome_branco.png', w);
const simboloCor = w => logo('simbolo_cor.png', w);
const nomeSloganCor = w => logo('nome_slogan_cor.png', w);

// ---------- planos ----------
// tr = transição de entrada: wipe (cortina com as cores da marca), whip (chicote), flash, zoom, fade
const SHOTS = [
  { id: 's1', a: 0, b: 9.6, caps: ['Toda grande história começa', 'com uma pergunta simples:', 'e se uma academia fosse feita', 'para *cuidar* de *pessoas*?'], capEnd: 7.0 },
  { id: 's2a', a: 9.6, b: 14.6, tr: 'wipe', caps: ['Foi assim que a SMV nasceu.', 'Com um ideal:', '*cuidar de pessoas*.'] },
  { id: 's2b', a: 14.6, b: 21.0, tr: 'flash', caps: ['Porque a gente sempre soube', 'que academia…'], capEnd: 16.2 },
  { id: 's2c', a: 21.0, b: 25.2, tr: 'whip', caps: ['É a experiência que o cliente vive', 'desde o *primeiro dia* da jornada dele,'] },
  { id: 's2d', a: 25.2, b: 29.2, tr: 'whip', caps: ['e em cada passo do caminho', 'ao nosso lado.'] },
  { id: 's2e', a: 29.2, b: 36.2, tr: 'zoom', caps: ['Aqui, a gente quis gerar *conforto*.', 'Quis gerar uma *fuga* da rotina', 'e das circunstâncias do dia a dia.'] },
  { id: 's2f', a: 36.2, b: 43.6, tr: 'fade', caps: ['Um lugar onde a pessoa chega', 'e *respira*.', 'Esse sempre foi o projeto da SMV.'] },
  { id: 's3a', a: 43.6, b: 49.6, tr: 'wipe', caps: ['Durante esses anos, ficamos conhecidos', 'como Academia SMV360° Coroados,', 'pelo lugar onde estamos.'] },
  { id: 's3b', a: 49.6, b: 57.0, tr: 'whip', caps: ['Mas, com tudo o que construímos', 'e com tudo o que vivemos', 'na história das pessoas,', 'a gente entendeu uma coisa:'] },
  { id: 's3c', a: 57.0, b: 61.0, tr: 'fade', caps: ['a SMV precisa passar', 'para um *novo tempo*.'] },
  { id: 's3d', a: 61.0, b: 68.6, tr: 'flash', caps: ['Hoje, um *novo ciclo* começa.', 'Deixamos de ser SMV360° Coroados', 'e nos tornamos *SMV360° Experience*.'] },
  { id: 's3e', a: 68.6, b: 72.6, tr: 'whip', caps: ['Porque a *experiência* de cada cliente', 'é a nossa maior satisfação.'] },
  { id: 's3f', a: 72.6, b: 82.6, tr: 'whip', caps: ['E junto com ela vem a *Sala Experience*:', 'o espaço onde a gente convida as pessoas', 'a participar das nossas coletivas', 'e viver algo *em grupo*.'] },
  { id: 's4a', a: 82.6, b: 85.2, tr: 'wipe', caps: ['Mas essa história', 'não termina aqui.'] },
  { id: 's4b', a: 85.2, b: 94.6, tr: 'zoom', caps: ['Sem deixar de lado o que acreditamos', 'e a nossa forma de trabalhar,', 'nós entendemos que precisamos *ir além*.', 'Porque o que a gente acredita e faz', 'precisa alcançar *mais pessoas*.'] },
  { id: 's4c', a: 94.6, b: 101.6, tr: 'flash', caps: ['Por isso, hoje anunciamos', 'a nossa nova unidade:', '*SMV360° Open*.'] },
  { id: 's5', a: 101.6, b: 118.0, tr: 'wipe', caps: ['A Open nasce com um *conceito aberto*:', 'uma academia ampla, com espaços integrados,', 'onde tudo se conecta.', 'Sala de pilates, musculação e coletivas', 'no *mesmo ambiente*.', 'E a música que toca nas aulas coletivas', 'também toca na musculação,', 'para o ambiente ser *um só*.'] },
  { id: 's5d', a: 118.0, b: 127.6, tr: 'zoom', caps: ['Um lugar aberto,', 'mas sempre *conectado*.', 'Porque, independentemente de qualquer coisa,', 'nós entendemos que *conexão*', 'é o que nos torna SMV360°.'] },
  { id: 's6a', a: 127.6, b: 130.2, tr: 'wipe', caps: ['O *novo ciclo*', 'está prestes a começar.'] },
  { id: 's6b', a: 130.2, b: 140.2, tr: 'whip', caps: ['E cada pessoa que conhece a SMV', 'e faz parte da nossa história,', 'dos colaboradores aos nossos alunos,', 'merece e *pertence*', 'ao que está para acontecer.'] },
  { id: 's6c', a: 140.2, b: 147.6, tr: 'fade', caps: ['Um novo conceito de academia:', '*SMV360° Open*.', 'E a continuidade de tudo', 'em que a gente acredita:', '*SMV360° Experience*.'] },
  { id: 's6d', a: 147.6, b: 157.0, tr: 'flash', caps: [] },
];
const DUR = 157.0;
const CT = {};
for (const s of SHOTS) {
  const a = s.a + 0.2, b = (s.capEnd || s.b) - 0.15, tot = s.caps.reduce((n, c) => n + c.length + 6, 0);
  let t = a; CT[s.id] = s.caps.map(c => { const d = (b - a) * (c.length + 6) / tot; const r = [t, t + d]; t += d; return r; });
}
const ct = (id, i) => CT[id][i][0];

// ---------- cenas ----------
const SC = {};

SC.s1 = s => {
  const bg = `<rect ${FULL} fill="#050406"/>
<g><rect x="760" y="160" width="400" height="740" fill="#ffd29a"/><rect x="760" y="160" width="400" height="740" fill="url(#gWarm)"/>
<g filter="url(#glow)"><polygon points="800,220 1120,220 1140,270 780,270" fill="none" stroke="#fff6e0" stroke-width="7"/><polyline points="830,520 858,548 830,576" stroke="${P.orange}" stroke-width="9" fill="none"/><polyline points="870,520 898,548 870,576" stroke="${P.pink}" stroke-width="9" fill="none"/></g>
<polygon points="760,900 1160,900 1160,720 760,720" fill="#e0a06a" opacity=".5"/></g>`;
  const svg = `${aluno({ id: 's1-al', x: 960, y: 905, s: .66, sil: true })}
${tri({ id: 's1-tr', x: 1290, y: 905, s: .55 })}
<rect x="1160" y="0" width="760" height="${H}" fill="#050406"/><rect x="0" y="0" width="760" height="${H}" fill="#050406"/><rect x="760" y="0" width="400" height="160" fill="#050406"/>
<rect id="s1-leaf" x="760" y="160" width="400" height="740" fill="#17131a"/>
<rect x="750" y="150" width="420" height="760" fill="none" stroke="#231c27" stroke-width="20"/>
<polygon id="s1-beam" points="760,910 1160,910 1560,1080 360,1080" fill="#ffcf8a" opacity="0"/>
${rays('s1-rays', 1160, 170, 6, 900, 50, 150, .0)}
<g>${dust('s1', 46, 3, .6, 9.6, [700, 300, 520, 780])}</g>${vig}`;
  const html = `<div class="title" style="${V('left:120px;width:640px;top:380px', 'left:560px;width:800px;top:942px')}">${kt('s1-t1', 'Não de corpos.', 'fino', 'font-size:56px')}${kt('s1-t2', 'De pessoas.', 'grande', 'font-size:104px', true)}</div><div class="flash" id="s1-fl"></div>`;
  AT('#s1-leaf', 'width', '400', '50', .8, 3.2, 'power2.inOut');
  O('#s1-beam', 0, .38, 1.2, 2.6);
  O('#s1-rays .ry', 0, .25, 1.6, 2, 'power1.out');
  G('#s1-rays', { opacity: .7 }, { opacity: 1, duration: .4, ease: 'sine.inOut', repeat: 16, yoyo: true }, 2);
  G('#s1-al', { opacity: 0 }, { opacity: 1, duration: .8 }, 3.8);
  walk('s1-al', 3.8, 5.2, .36, { s: 'passo', g: .3 });
  T('#s1-al .pos', 'translate(0,-30) scale(0.92)', 'translate(0,0) scale(1)', 3.8, 1.4, 'power1.out');
  T('#s1-tr .pos', 'translate(0,0)', 'translate(-130,0)', 5.6, .7, 'back.out(1.6)');
  T('#s1-tr .tsq', 'scale(1,1)', 'scale(0.9,1.1)', 5.6, .2, 'power2.out'); T('#s1-tr .tsq', 'scale(0.9,1.1)', 'scale(1,1)', 5.8, .4, 'back.out(3)');
  T('#s1-tr .pup', 'translate(0,0)', 'translate(-9,2)', 6.9, .3);
  ktIn('s1-t1', 7.05, 'up', .03);
  ktIn('s1-t2', 8.0, 'blur', .04);
  cam(s.id, { scale: 1 }, { scale: 1.12 }, 0, 9.6);
  return { bg, svg, html, dof: false };
};

SC.s2a = s => {
  const bg = `<rect ${FULL} fill="#3a2a1e"/><rect x="0" y="${Y0}" width="${W}" height="${920 - Y0}" fill="url(#gSepia)"/><rect x="0" y="920" width="${W}" height="${YB - 920}" fill="#6e4426"/>
<g filter="url(#glow)" class="chev"><polyline points="1460,250 1500,290 1460,330" stroke="${P.orange}" stroke-width="12" fill="none" stroke-linecap="round"/><polyline points="1510,250 1550,290 1510,330" stroke="${P.yellow}" stroke-width="12" fill="none" stroke-linecap="round"/></g>
<rect x="300" y="190" width="220" height="160" rx="6" fill="#f3e6d0" stroke="#7a5a3a" stroke-width="10"/><path d="M360,330 l50,-90 l50,90 z" fill="url(#gTri)" opacity=".75"/>
<rect x="1640" y="420" width="120" height="160" rx="6" fill="#f3e6d0" stroke="#7a5a3a" stroke-width="8"/><circle cx="1700" cy="490" r="34" fill="#c49a6a"/>${vig}`;
  const svg = `${coach({ id: 's2a-co', x: 960, y: 880, s: .8, face: 'smile', face2: 'big' })}
<rect x="560" y="660" width="800" height="300" rx="22" fill="#7a4a28"/><rect x="540" y="630" width="840" height="46" rx="12" fill="#9c6438"/><line x1="560" y1="760" x2="1360" y2="760" stroke="#5a341a" stroke-width="6"/>
<g id="s2a-pl" transform="translate(0,0)"><rect x="640" y="560" width="90" height="74" rx="10" fill="#c46a3a"/><ellipse cx="660" cy="540" rx="30" ry="56" fill="#5d8a3a" transform="rotate(-25 660 540)"/><ellipse cx="710" cy="530" rx="28" ry="60" fill="#6f9e45" transform="rotate(20 710 530)"/><ellipse cx="685" cy="510" rx="24" ry="58" fill="#4e7a30"/></g>
${tri({ id: 's2a-tr', x: 1220, y: 636, s: .5, pos: V('translate(0,1800)', 'translate(0,3200)') })}
<rect ${FULL} fill="#704214" opacity=".16" style="mix-blend-mode:multiply"/>`;
  const fg = `<rect x="-80" y="700" width="380" height="460" rx="30" fill="#2a1a10"/>${bokeh(s.id, 8, 22, s.a, s.b + .6, { warm: true, op: .3 })}`;
  T('#s2a-co .arm-l', 'rotate(8)', 'rotate(35)', 9.9, .6, 'power2.out'); T('#s2a-co .fore-l', 'rotate(-10)', 'rotate(-70)', 9.9, .6, 'power2.out');
  T('#s2a-co .arm-l', 'rotate(35)', 'rotate(8)', 11.2, .6); T('#s2a-co .fore-l', 'rotate(-70)', 'rotate(-10)', 11.2, .6);
  T('#s2a-pl', 'translate(0,0)', 'translate(0,-10)', 10.2, .3, 'power2.out', ',repeat:1,yoyo:true');
  T('#s2a-tr .pos', V('translate(0,1800)', 'translate(0,3200)'), 'translate(0,0)', 11.5, .5, 'power2.out');
  tjump('s2a-tr', 12.0, 70, 1);
  mouth('s2a-tr', 12.0);
  T('#s2a-tr .tarm-r', 'rotate(-40)', 'rotate(-150)', 12.7, .25, 'power2.out', ',repeat:3,yoyo:true');
  T('#s2a-co .head', 'rotate(0)', 'rotate(9)', 12.2, .5, 'back.out(2)'); mouth('s2a-co', 12.3);
  G(`#${s.id} .cam`, { x: 40, scale: 1.04 }, { x: -40, scale: 1.08, duration: 5, ease: 'none' }, s.a);
  return { bg, svg, fg, dof: true };
};

SC.s2b = s => {
  const bg = `<rect ${FULL} fill="#0c0a10"/><g opacity=".1" stroke="#fff4dc" stroke-width="6" fill="none"><polygon points="600,40 1320,40 1400,130 520,130"/><polygon points="700,170 1220,170 1260,240 660,240"/></g>`;
  const svg = `<g id="s2b-tri" filter="url(#glow)"><path id="s2b-line" d="M960,170 L1360,840 L560,840 Z" fill="none" stroke="url(#gTri)" stroke-width="12" stroke-linejoin="round" stroke-dasharray="2500" stroke-dashoffset="2500"/>
<g id="s2b-dots"><circle cx="960" cy="170" r="22" fill="${P.green}"/><circle cx="1360" cy="840" r="22" fill="${P.red}"/><circle cx="560" cy="840" r="22" fill="${P.orange}"/></g></g>
${sparks('s2b-sp', V(1560, 960), V(700, 860), 10, 50, 120)}
${tri({ id: 's2b-tr', x: V(1560, 960), y: V(900, 1040), s: .55, pos: 'translate(0,1800)' })}${vig}`;
  const fg = bokeh(s.id, 10, 23, s.a, s.b + .6, { op: .28 });
  const html = `<div class="title" id="s2b-w1" style="top:250px">${kt('s2b-w1a', 'não é só', 'fino')}${kt('s2b-w1b', 'ESTÉTICA', 'grande')}</div>
<div class="title" id="s2b-w2" style="top:560px">${kt('s2b-w2a', 'nem só', 'fino')}${kt('s2b-w2b', 'MUSCULAÇÃO', 'grande')}</div>
<div class="title" id="s2b-w3" style="top:370px">${kt('s2b-w3a', 'é', 'fino')}${kt('s2b-w3b', 'CONEXÃO.', 'grande', 'font-size:190px', true)}</div><div class="flash" id="s2b-fl"></div>`;
  ktIn('s2b-w1a', 16.2, 'up', .03); ktIn('s2b-w1b', 16.35, 'drop', .04);
  ktIn('s2b-w2a', 17.6, 'up', .03); ktIn('s2b-w2b', 17.75, 'drop', .035);
  G('#s2b-w1', { opacity: 1, y: 0 }, { opacity: 0, y: -160, filter: 'blur(10px)', duration: .45, ease: 'power2.in' }, 19.1);
  G('#s2b-w2', { opacity: 1, y: 0 }, { opacity: 0, y: 160, filter: 'blur(10px)', duration: .45, ease: 'power2.in' }, 19.1);
  ktIn('s2b-w3a', 19.4, 'up'); ktIn('s2b-w3b', 19.45, 'blur', .05);
  flash(s.id, 19.45, .5); shake(s.id, 19.5, 14);
  AT('#s2b-line', 'stroke-dashoffset', '2500', '0', 19.3, 1.1);
  G('#s2b-dots circle', { opacity: 0, scale: 0, transformOrigin: '50% 50%' }, { opacity: 1, scale: 1, duration: .4, ease: 'back.out(3)', stagger: .15 }, 19.6);
  T('#s2b-tr .pos', 'translate(0,1800)', 'translate(0,0)', 19.6, .45, 'power2.out');
  tjump('s2b-tr', 20.0, 120, 1); mouth('s2b-tr', 20.0); burst('s2b-sp', V(1560, 960), V(700, 860), 20.25);
  cam(s.id, { scale: 1.06 }, { scale: 1 }, s.a, 6.4);
  return { bg, svg, fg, html, dof: false };
};

SC.s2c = s => {
  const bg = bgGym();
  const svg = `${coach({ id: 's2c-co', x: 760, y: 930, s: .8, face: 'big' })}
${aluno({ id: 's2c-al', x: 1160, y: 930, s: .8, face: 'shy', face2: 'smile', pos: 'translate(700,0)' })}
${tri({ id: 's2c-tr', x: 960, y: 935, s: .42 })}
${sparks('s2c-sp', 960, 650, 8, 30, 80)}`;
  const fg = fgGym() + bokeh(s.id, 8, 24, s.a, s.b + .6, { warm: true, op: .3, ymax: 600 });
  const html = `<div class="pill" id="s2c-pill" style="left:${V(1220, 1140)}px;top:300px">1º dia</div>`;
  walk('s2c-al', 21.0, 22.4, .34, { s: 'passo', g: .6 });
  T('#s2c-al .pos', 'translate(700,0)', 'translate(0,0)', 21.0, 1.4, 'power1.out');
  T('#s2c-co .arm-r', 'rotate(-8)', 'rotate(-30)', 22.45, .4, 'back.out(1.5)'); T('#s2c-co .fore-r', 'rotate(10)', 'rotate(-40)', 22.45, .4, 'back.out(1.5)');
  T('#s2c-al .arm-l', 'rotate(2)', 'rotate(30)', 22.45, .4, 'back.out(1.5)'); T('#s2c-al .fore-l', 'rotate(-6)', 'rotate(40)', 22.45, .4, 'back.out(1.5)');
  T('#s2c-co .fore-r', 'rotate(-40)', 'rotate(-30)', 22.9, .14, 'sine.inOut', ',repeat:5,yoyo:true');
  T('#s2c-al .fore-l', 'rotate(40)', 'rotate(30)', 22.9, .14, 'sine.inOut', ',repeat:5,yoyo:true');
  burst('s2c-sp', 960, 650, 22.85, 1);
  T('#s2c-co .head', 'rotate(0)', 'rotate(6)', 22.9, .3, 'sine.inOut', ',repeat:1,yoyo:true');
  mouth('s2c-al', 23.1);
  T('#s2c-tr .tarm-r', 'rotate(-40)', 'rotate(-155)', 22.6, .25, 'power2.out', ',repeat:7,yoyo:true');
  tjump('s2c-tr', 23.0, 60, 2, .9);
  G('#s2c-pill', { opacity: 0, scale: .3, rotation: -12 }, { opacity: 1, scale: 1, rotation: 0, duration: .45, ease: 'back.out(2.5)' }, ct('s2c', 1) + .4);
  cam(s.id, { scale: 1.02, x: 40 }, { scale: 1.1, x: -30 }, s.a, 4.6);
  return { bg, svg, fg, html, dof: true };
};

SC.s2d = s => {
  let belt = '';
  for (let i = 0; i < 8; i++) belt += `<line x1="520" y1="${886 + i * 18}" x2="1000" y2="${886 + i * 18}" stroke="#2c3038" stroke-width="5"/>`;
  const bg = bgGym();
  const svg = `<clipPath id="s2d-cl"><polygon points="600,880 920,880 980,960 540,960"/></clipPath>
<polygon points="600,880 920,880 980,960 540,960" fill="#1a1c22"/><g clip-path="url(#s2d-cl)"><g id="s2d-belt">${belt}</g></g>
${aluno({ id: 's2d-al', x: 760, y: 920, s: .76, face: 'smile' })}
<rect x="618" y="560" width="20" height="330" rx="8" fill="#22262e"/><rect x="882" y="560" width="20" height="330" rx="8" fill="#22262e"/>
<rect x="600" y="545" width="320" height="50" rx="16" fill="#22262e"/><rect x="690" y="490" width="140" height="66" rx="10" fill="${P.teal}" filter="url(#glow)"/>
<path id="s2d-hb" d="M706,526 l18,0 l8,-18 l10,34 l8,-16 l40,0" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="140" stroke-dashoffset="140"/>
${coach({ id: 's2d-co', x: 1260, y: 935, s: .8, face: 'big' })}
<g id="s2d-sp" opacity="0">${[0, 1, 2, 3].map(i => `<line x1="${560 - i * 10}" y1="${700 + i * 50}" x2="${470 - i * 10}" y2="${700 + i * 50}" stroke="#fff" stroke-width="5" stroke-linecap="round" opacity=".5"/>`).join('')}</g>`;
  const fg = fgGym() + bokeh(s.id, 7, 25, s.a, s.b + .6, { warm: true, op: .3, ymax: 600 });
  walk('s2d-al', s.a, s.b, .32, { s: 'passo_esteira', g: .45 });
  G('#s2d-belt', { y: 0 }, { y: 108, duration: 4, ease: 'none' }, s.a);
  A.push(`tl.fromTo("#s2d-hb",{attr:{"stroke-dashoffset":140}},{attr:{"stroke-dashoffset":-140},duration:1,ease:"none",repeat:3,immediateRender:false},${f(s.a)});`);
  G('#s2d-sp', { opacity: 0 }, { opacity: 1, duration: .2, ease: 'none', repeat: 9, yoyo: true }, s.a);
  T('#s2d-co .arm-l', 'rotate(8)', 'rotate(40)', 25.8, .35, 'back.out(1.6)'); T('#s2d-co .fore-l', 'rotate(-10)', 'rotate(110)', 25.8, .35, 'back.out(1.6)');
  T('#s2d-co .fore-l', 'rotate(110)', 'rotate(95)', 26.2, .25, 'sine.inOut', ',repeat:7,yoyo:true');
  T('#s2d-co .bob', 'translate(0,0)', 'translate(0,-12)', 26.2, .25, 'sine.inOut', ',repeat:7,yoyo:true');
  cam(s.id, { x: 60, scale: 1.06 }, { x: -60, scale: 1.06 }, s.a, 4);
  return { bg, svg, fg, dof: true };
};

function cityLayer(id, warm) {
  seed(21);
  const sky = warm ? 'url(#gDusk)' : '#6b7078';
  const bc = warm ? ['#3b2350', '#4a2c63', '#2e3a6a'] : ['#555a62', '#4b5058', '#62666e'];
  let s = `<rect ${FULL} fill="${sky}"/>`;
  let x = -10;
  while (x < 1250) { const w = 130 + rnd() * 140, h = 300 + rnd() * 380, y = 880 - h; s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" fill="${bc[Math.floor(rnd() * 3)]}"/>`; for (let k = 0; k < 8; k++) s += `<rect x="${f(x + 16 + rnd() * (w - 40))}" y="${f(y + 30 + rnd() * (h - 80))}" width="18" height="24" fill="${warm ? '#ffcf7a' : '#7d828a'}" opacity="${warm ? .8 : .6}"/>`; x += w + 10; }
  s += `<rect x="1300" y="300" width="620" height="580" fill="${warm ? '#2a1d3a' : '#3c4048'}"/><rect x="1440" y="480" width="240" height="400" rx="14" fill="#ffcf8a" filter="url(#glow2)"/>
<g filter="url(#glow)"><polyline points="1490,560 1520,590 1490,620" stroke="${P.orange}" stroke-width="9" fill="none"/><polyline points="1530,560 1560,590 1530,620" stroke="${P.pink}" stroke-width="9" fill="none"/></g>
<rect x="0" y="880" width="${W}" height="${YB - 880}" fill="${warm ? '#2a1f33' : '#45484e'}"/><rect x="0" y="880" width="${W}" height="12" fill="${warm ? '#4a3657' : '#5c6067'}"/>`;
  if (warm) s += rays(`${id}-r`, 1560, 680, 9, 1400, 360 - 40, 180, .14);
  if (!warm) {
    let rain = '', spl = '';
    for (let i = 0; i < 140; i++) { const rx = rnd() * 2000, ry = Y0 + rnd() * HH; rain += `<line x1="${f(rx)}" y1="${f(ry)}" x2="${f(rx - 18)}" y2="${f(ry + 60)}" stroke="#c8ccd2" stroke-width="2.5" opacity=".45"/>`; }
    for (let i = 0; i < 14; i++) spl += `<ellipse class="spl" cx="${f(rnd() * W)}" cy="${f(900 + rnd() * 160)}" rx="16" ry="4" fill="none" stroke="#c8ccd2" stroke-width="2" opacity="0"/>`;
    s += `<g id="${id}-rain">${rain}${rain.replace(/y1="([\d.]+)"/g, (m, v) => `y1="${f(+v - HH)}"`).replace(/y2="([\d.]+)"/g, (m, v) => `y2="${f(+v - HH)}"`)}</g><g id="${id}-spl">${spl}</g>`;
  }
  return s;
}
SC.s2e = s => {
  const greys = [0, 1, 2].map(i => person({ id: `s2e-g${i}`, x: 260 + i * 260, y: 960 + (i % 2) * 40, s: .5, skin: '#9a9ea4', hair: 'short', hairColor: '#55595f', top: 'tee', topColor: '#70747b', pants: '#4b4f56', shoes: '#5a5e65', face: 'shy' })).join('');
  const svg = `${cityLayer('s2e-c', false)}${greys}
<clipPath id="s2e-clip"><circle id="s2e-circ" cx="1560" cy="680" r="0"/></clipPath>
<g clip-path="url(#s2e-clip)">${cityLayer('s2e-w', true)}</g>
${aluno({ id: 's2e-al', x: 160, y: 1000, s: .66, face: 'shy', face2: 'big' })}${vig}`;
  G('#s2e-c-rain', { y: 0 }, { y: HH, duration: 7, ease: 'none' }, s.a);
  G('#s2e-c-spl .spl', { opacity: 0, scale: .2, transformOrigin: '50% 50%' }, { opacity: .8, scale: 1.4, duration: .35, ease: 'power1.out', stagger: { each: .12, repeat: 3 } }, s.a);
  walk('s2e-al', 29.4, 33.0, .34, { s: 'passo_molhado', g: .6 });
  T('#s2e-al .pos', 'translate(0,0)', 'translate(1220,0)', 29.4, 3.6, 'none');
  AT('#s2e-circ', 'r', '0', '2300', 33.0, 1.8, 'power2.inOut');
  G('#s2e-w-r .ry', { opacity: 0 }, { opacity: .16, duration: 1, stagger: .05 }, 33.4);
  O('#s2e-g0,#s2e-g1,#s2e-g2', 1, 0, 33.2, .8);
  T('#s2e-al .head', 'rotate(0)', 'rotate(-7)', 33.4, .8); mouth('s2e-al', 33.6);
  T('#s2e-al .arm-l', 'rotate(8)', 'rotate(60)', 33.6, .5, 'back.out(1.6)'); T('#s2e-al .arm-r', 'rotate(-8)', 'rotate(-60)', 33.6, .5, 'back.out(1.6)');
  cam(s.id, { scale: 1.04 }, { scale: 1.12 }, s.a, 7);
  return { svg, fg: bokeh(s.id, 6, 26, 33, s.b + .6, { op: .3 }), dof: false };
};

SC.s2f = s => {
  const tb = ct('s2f', 1) - .15; // a primeira inspiração começa junto com "e respira"
  [0, 1, 2, 3].forEach(k => cue(tb + k * 1.35, k % 2 ? 'expira' : 'inspira', k < 2 ? .9 : .7));
  const bg = bgGym({ dim: .25 }) + rays('s2f-rays', 960, -40, 5, 1100, 40, 90, .16);
  const svg = `<rect x="680" y="755" width="560" height="50" rx="14" fill="#23252c"/><rect x="720" y="800" width="26" height="110" fill="#16181d"/><rect x="1174" y="800" width="26" height="110" fill="#16181d"/>
${aluno({ id: 's2f-al', x: 900, y: 900, s: .8, pose: 'sit', face: 'closed' })}
${tri({ id: 's2f-tr', x: 1110, y: 770, s: .42, closed: true })}
<g>${dust('s2f', 34, 5, s.a, s.b + .6, [600, 300, 700, 600], '#fff4dc')}</g>`;
  const fg = fgGym() + bokeh(s.id, 8, 27, s.a, s.b + .6, { warm: true, op: .28, ymax: 600 });
  const html = `<div class="title" id="s2f-logo" style="top:${V(40, 130)}px">${simboloCor(170)}</div>`;
  T('#s2f-al .breath', 'translate(0,0) scale(1,1)', 'translate(0,-18) scale(1.02,1.035)', tb, 1.35, 'sine.inOut', ',repeat:3,yoyo:true');
  T('#s2f-al .arm-l', 'rotate(8)', 'rotate(15)', tb, 1.35, 'sine.inOut', ',repeat:3,yoyo:true');
  T('#s2f-al .arm-r', 'rotate(-8)', 'rotate(-15)', tb, 1.35, 'sine.inOut', ',repeat:3,yoyo:true');
  T('#s2f-tr .tsq', 'scale(1,1)', 'scale(0.95,1.07)', tb + .08, 1.35, 'sine.inOut', ',repeat:3,yoyo:true');
  G(`#${s.id} .chev`, { opacity: .55 }, { opacity: 1, duration: 1.7, ease: 'sine.inOut', repeat: 3, yoyo: true }, s.a);
  G('#s2f-rays', { opacity: .5 }, { opacity: 1, duration: 2.2, ease: 'sine.inOut', repeat: 2, yoyo: true }, s.a);
  G('#s2f-logo', { opacity: 0, scale: .6, rotation: -15 }, { opacity: 1, scale: 1, rotation: 0, duration: .8, ease: 'back.out(1.8)' }, ct('s2f', 2) + .3);
  cam(s.id, { scale: 1.14 }, { scale: 1.0 }, s.a, 7.4);
  return { bg, svg, fg, html, dof: true };
};

SC.s3a = s => {
  const bg = bgNight();
  const svg = `${facade('s3a-f', 360, 300, 1200, 620)}${vig}`;
  const html = `<div class="sign" style="top:350px">${nomeBranco(360)}<p class="signlbl" id="s3a-lbl">COROADOS</p></div>`;
  G(`#${s.id} .trails`, { x: 0 }, { x: 1700, duration: 6.6, ease: 'none' }, s.a);
  G('#s3a-f .ppl', { y: 0 }, { y: -10, duration: .45, ease: 'sine.inOut', repeat: 13, yoyo: true, stagger: .12 }, s.a);
  G(`#${s.id} .st`, { opacity: .2 }, { opacity: 1, duration: .8, ease: 'sine.inOut', repeat: 7, yoyo: true, stagger: { each: .05, from: 'random' } }, s.a);
  const t0 = ct('s3a', 1) - .4;
  G(`#${s.id} .sign`, { opacity: 0 }, { opacity: 1, duration: .1 }, t0);
  KF('#s3a-lbl', [{ opacity: 1, duration: .05 }, { opacity: .2, duration: .06 }, { opacity: 1, duration: .05 }, { opacity: .4, duration: .1 }, { opacity: 1, duration: .08 }], t0 + .05);
  G(`#${s.id} .cam`, { scale: 1, y: 0 }, { scale: 1.2, y: 80, duration: 6.6, ease: 'power1.inOut' }, s.a);
  return { bg, svg, fg: bokeh(s.id, 8, 28, s.a, s.b + .6, { op: .25, ymin: 600 }), html, dof: true };
};

SC.s3b = s => {
  const icons = [
    `<circle cx="90" cy="120" r="34" fill="#f2c9a6"/><circle cx="140" cy="110" r="34" fill="#9a6440"/><path d="M115,60 v-24 M150,70 l16,-18 M80,70 l-16,-18" stroke="#fff" stroke-width="7" stroke-linecap="round"/>`,
    `<rect x="40" y="100" width="150" height="22" rx="8" fill="#333"/><rect x="40" y="76" width="30" height="70" rx="8" fill="#111"/><rect x="160" y="76" width="30" height="70" rx="8" fill="#111"/>`,
    `<path d="M115,170 C40,120 50,60 90,60 C105,60 115,72 115,82 C115,72 125,60 140,60 C180,60 190,120 115,170 Z" fill="#ff3a5a"/>`,
    `<path d="M70,60 h90 v40 c0,40 -25,55 -45,55 c-20,0 -45,-15 -45,-55 z" fill="#f4d01e"/><rect x="100" y="150" width="30" height="24" fill="#c9a514"/><rect x="80" y="172" width="70" height="16" rx="4" fill="#8a6f0c"/>`,
    `<circle cx="70" cy="95" r="24" fill="#c99a74"/><circle cx="115" cy="85" r="26" fill="#9a6440"/><circle cx="160" cy="95" r="24" fill="#f0c9a6"/><path d="M38,170 q32,-50 64,0 M82,170 q33,-56 66,0 M128,170 q32,-50 64,0" fill="${P.green}"/>`,
    `<path d="M115,40 L185,165 L45,165 Z" fill="url(#gTri)"/><circle cx="98" cy="118" r="12" fill="#fff"/><circle cx="132" cy="118" r="12" fill="#fff"/><circle cx="100" cy="120" r="6"/><circle cx="134" cy="120" r="6"/>`,
    `<circle cx="115" cy="110" r="44" fill="#ffb347"/><path d="M95,118 q20,18 40,0" stroke="#7a3a0a" stroke-width="6" fill="none"/><circle cx="100" cy="100" r="5" fill="#7a3a0a"/><circle cx="130" cy="100" r="5" fill="#7a3a0a"/>`,
    `<path d="M90,40 l25,50 l25,-50" stroke="${P.teal}" stroke-width="14" fill="none"/><circle cx="115" cy="128" r="42" fill="#f4d01e"/><circle cx="115" cy="128" r="26" fill="#c9a514"/>`,
    `<path d="M40,150 q10,-60 60,-60 l40,20 q40,10 50,40 z" fill="#5ec8ef"/><rect x="40" y="150" width="150" height="16" rx="6" fill="#fff"/>`,
    `<rect x="92" y="60" width="46" height="110" rx="16" fill="${P.teal}"/><rect x="100" y="40" width="30" height="24" rx="6" fill="#ddd"/>`,
    `<path d="M115,40 l20,44 l48,4 l-36,31 l11,47 l-43,-25 l-43,25 l11,-47 l-36,-31 l48,-4 z" fill="#f4d01e"/>`,
    `<path d="M115,46 L180,160 L50,160 Z" fill="none" stroke="url(#gTri)" stroke-width="16" stroke-linejoin="round"/>`,
  ];
  const bgs = ['#2c5e8a', '#3b2b52', '#6a2f3a', '#2d5a3a', '#7a4a1a', '#1d2433', '#7a2f5a', '#253a5a', '#4a3a2a', '#2a4a4a', '#3a2a5a', '#2a2a2a'];
  let frames = '';
  icons.forEach((ic, i) => { const c = i % V(6, 3), r = Math.floor(i / V(6, 3)), x = V(170 + c * 270, 600 + c * 240), y = V(110 + r * 300 + (c % 2) * 30, -55 + r * 255 + (c % 2) * 14); frames += `<g transform="translate(${x},${y}) scale(.82)"><g class="fr" id="s3b-f${i}" opacity=".14" transform="rotate(${(i % 2 ? 3 : -3)} 115 130)"><rect x="-14" y="-14" width="258" height="290" rx="6" fill="#f6efe4"/><rect width="230" height="230" fill="${bgs[i]}"/>${ic}<rect x="-14" y="-14" width="258" height="290" rx="6" fill="#fff" opacity="0" class="frl"/></g></g>`; });
  const bg = `<rect ${FULL} fill="#2a1d22"/><rect ${FULL} fill="url(#gWarm)" opacity=".18"/>`;
  const svg = `${frames}${coach({ id: 's3b-co', x: 960, y: 1460, s: 1.05, back: true })}${vig}`;
  for (let i = 0; i < 12; i++) {
    const t = 50.0 + i * .42;
    O(`#s3b-f${i}`, .14, 1, t, .4);
    G(`#s3b-f${i}`, { scale: .9, transformOrigin: '50% 50%' }, { scale: 1, duration: .5, ease: 'back.out(2.5)' }, t);
    G(`#s3b-f${i} .frl`, { opacity: .7 }, { opacity: 0, duration: .5 }, t);
  }
  T('#s3b-co .head', 'rotate(0)', 'rotate(-8)', 51, 2); T('#s3b-co .head', 'rotate(-8)', 'rotate(7)', 53.2, 2.4);
  G(`#${s.id} .cam`, { scale: 1, y: 40, x: 60 }, { scale: 1.1, y: -20, x: -60, duration: 7.4, ease: 'none' }, s.a);
  return { bg, svg, fg: bokeh(s.id, 10, 29, s.a, s.b + .6, { warm: true, op: .3 }), dof: false };
};

SC.s3c = s => {
  const bg = `<rect ${FULL} fill="#120d14"/>
<clipPath id="s3c-w"><rect x="560" y="80" width="800" height="680"/></clipPath>
<g clip-path="url(#s3c-w)"><rect x="560" y="80" width="800" height="680" fill="url(#gDawn)"/><rect id="s3c-dark" x="560" y="80" width="800" height="680" fill="#14102a"/>
<circle id="s3c-sun" cx="960" cy="860" r="110" fill="#fff2b8" filter="url(#glow2)"/><rect x="560" y="640" width="800" height="120" fill="#2a1d3a" opacity=".85"/></g>
<rect x="560" y="80" width="800" height="680" fill="none" stroke="#08060a" stroke-width="26"/><line x1="960" y1="80" x2="960" y2="760" stroke="#08060a" stroke-width="14"/><line x1="560" y1="420" x2="1360" y2="420" stroke="#08060a" stroke-width="14"/>`;
  const svg = `<polygon id="s3c-ray" points="560,760 1360,760 1700,1080 220,1080" fill="#ffb870" opacity="0"/>
${rays('s3c-rays', 960, 600, 12, 1300, 360 - 30, 270, .0)}
<g>${dust('s3c', 40, 9, s.a, s.b + .6, [500, 600, 900, 480], '#ffe2b0')}</g>
${coach({ id: 's3c-co', x: 820, y: 1060, s: .85, sil: true })}${tri({ id: 's3c-tr', x: 1110, y: 1060, s: .62, sil: true })}`;
  AT('#s3c-sun', 'cy', '860', '450', s.a, 4, 'power1.out');
  O('#s3c-dark', 1, 0, s.a, 3.2, 'power1.inOut');
  O('#s3c-ray', 0, .35, s.a + .8, 2.6);
  G('#s3c-rays .ry', { opacity: 0 }, { opacity: .14, duration: 1.6, stagger: .06 }, s.a + 1);
  T('#s3c-rays', 'rotate(0 960 600)', 'rotate(10 960 600)', s.a, 4.6, 'none');
  G('#s3c-tr .tglow', { opacity: .4 }, { opacity: 1, duration: 2, ease: 'sine.inOut' }, s.a + 1.2);
  G(`#${s.id} .cam`, { y: 50, scale: 1.04 }, { y: -40, scale: 1.08, duration: 4.6, ease: 'none' }, s.a);
  return { bg, svg, dof: false };
};

SC.s3d = s => {
  seed(41);
  let rays2 = '';
  for (let i = 0; i < 18; i++) rays2 += `<polygon points="0,0 -46,-1300 46,-1300" fill="${PAL[i % PAL.length]}" opacity=".5" transform="rotate(${f(i * 20)})"/>`;
  let parts = '';
  for (let i = 0; i < 70; i++) parts += `<circle class="pt" cx="${f(620 + rnd() * 680)}" cy="${f(520 + rnd() * 140)}" r="${f(3 + rnd() * 7)}" fill="${PAL[i % PAL.length]}" opacity="0"/>`;
  const bg = `<rect ${FULL} fill="#0b0910"/><rect ${FULL} fill="url(#gWarm)" opacity=".08"/>`;
  const svg = `<g transform="translate(960,560)"><g id="s3d-rays" transform="scale(0) rotate(0)">${rays2}</g></g>
<circle id="s3d-ring" cx="960" cy="580" r="10" fill="none" stroke="#fff" stroke-width="10" opacity="0"/><g id="s3d-pts">${parts}</g>${vig}`;
  const L = (w, cls, cor) => [...w].map((c, i) => `<span class="${cls}" style="color:${cor ? gcol(i, w.length) : '#fff'}">${c}</span>`).join('');
  const html = `<div class="title" style="top:300px">${nomeBranco(520)}</div>
<div class="title" id="s3d-cor" style="top:455px"><p class="grande" style="font-size:170px">${L('COROADOS', 'lc')}</p></div>
<div class="title" id="s3d-exp" style="top:455px"><p class="grande" style="font-size:170px">${L('EXPERIENCE', 'le', true)}</p></div><div class="flash" id="s3d-fl"></div>`;
  const t1 = ct('s3d', 1) + .2, t2 = ct('s3d', 1) + 1.6, t3 = ct('s3d', 2) + .9;
  G('#s3d-cor', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .5, ease: 'power2.out' }, t1);
  seed(43);
  for (let i = 0; i < 8; i++) G(`#s3d-cor .lc:nth-child(${i + 1})`, { x: 0, y: 0, opacity: 1, rotation: 0 }, { x: f((rnd() - .5) * 1100), y: f((rnd() - .5) * 700), opacity: 0, rotation: f((rnd() - .5) * 160), filter: 'blur(10px)', duration: .9, ease: 'power2.in' }, t2 + i * .05);
  seed(44);
  for (let i = 0; i < 70; i++) G(`#s3d-pts .pt:nth-child(${i + 1})`, { opacity: 0, x: 0, y: 0 }, { opacity: 1, x: f((rnd() - .5) * 1500), y: f((rnd() - .5) * 900), duration: 1.3, ease: 'power2.out' }, t2 + .1 + (i % 10) * .02);
  O('#s3d-pts', 1, 0, t2 + 1.0, .6);
  T('#s3d-rays', 'scale(0) rotate(0)', 'scale(1) rotate(25)', t3 - .2, 1.6, 'power3.out');
  T('#s3d-rays', 'scale(1) rotate(25)', 'scale(1.05) rotate(45)', t3 + 1.4, s.b - t3, 'none');
  for (let i = 0; i < 10; i++) G(`#s3d-exp .le:nth-child(${i + 1})`, { opacity: 0, scale: 1.8, filter: 'blur(14px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: .45, ease: 'power3.out' }, t3 + i * .04);
  AT('#s3d-ring', 'r', '10', '900', t3, .9, 'power2.out'); O('#s3d-ring', 0, .8, t3, .05, 'none'); O('#s3d-ring', .8, 0, t3 + .1, .8);
  flash(s.id, t3, .6); shake(s.id, t3 + .05, 18);
  cam(s.id, { scale: 1 }, { scale: 1.08 }, s.a, 8);
  return { bg, svg, html, dof: false };
};

SC.s3e = s => {
  const bg = bgFree();
  const svg = `${coach({ id: 's3e-co', x: 800, y: 925, s: .8, face: 'smile', face2: 'big' })}${aluno({ id: 's3e-al', x: 1120, y: 925, s: .8, face: 'smile', face2: 'big' })}
${sparks('s3e-sp', 960, 431, 12, 50, 150)}<g id="s3e-sl" opacity="0">${[0, 1, 2, 3, 4, 5].map(i => `<line x1="${f(960 + Math.cos(i) * 180)}" y1="${f(431 + Math.sin(i) * 180)}" x2="${f(960 + Math.cos(i) * 320)}" y2="${f(431 + Math.sin(i) * 320)}" stroke="#fff" stroke-width="6" stroke-linecap="round"/>`).join('')}</g>
${tri({ id: 's3e-tr', x: V(1380, 960), y: V(935, 1000), s: .44 })}`;
  const fg = bokeh(s.id, 8, 30, s.a, s.b + .6, { op: .3 });
  const html = `<div class="flash" id="s3e-fl"></div>`;
  // antecipação (braço recua) e golpe
  T('#s3e-co .arm-r', 'rotate(-8)', 'rotate(-110)', 68.75, .3, 'power2.out'); T('#s3e-co .fore-r', 'rotate(10)', 'rotate(-60)', 68.75, .3, 'power2.out');
  T('#s3e-al .arm-l', 'rotate(8)', 'rotate(110)', 68.75, .3, 'power2.out'); T('#s3e-al .fore-l', 'rotate(-10)', 'rotate(60)', 68.75, .3, 'power2.out');
  T('#s3e-co .arm-r', 'rotate(-110)', 'rotate(-135)', 69.25, .2, 'power4.in'); T('#s3e-co .fore-r', 'rotate(-60)', 'rotate(-15)', 69.25, .2, 'power4.in');
  T('#s3e-al .arm-l', 'rotate(110)', 'rotate(135)', 69.25, .2, 'power4.in'); T('#s3e-al .fore-l', 'rotate(60)', 'rotate(15)', 69.25, .2, 'power4.in');
  T('#s3e-co .breath', 'translate(0,0)', 'translate(14,-6)', 69.1, .35, 'power2.out'); T('#s3e-al .breath', 'translate(0,0)', 'translate(-14,-6)', 69.1, .35, 'power2.out');
  burst('s3e-sp', 960, 431, 69.45, 1.4); flash(s.id, 69.45, .7); shake(s.id, 69.47, 22);
  G('#s3e-sl', { opacity: 0, scale: .6, transformOrigin: '960px 431px' }, { opacity: 1, scale: 1.2, duration: .25, ease: 'power2.out' }, 69.45); O('#s3e-sl', 1, 0, 69.75, .3);
  mouth('s3e-co', 69.5); mouth('s3e-al', 69.5);
  tjump('s3e-tr', 69.5, 150, 2, .85); mouth('s3e-tr', 69.5);
  T('#s3e-tr .tarm-l', 'rotate(40)', 'rotate(160)', 69.6, .3, 'power2.out'); T('#s3e-tr .tarm-r', 'rotate(-40)', 'rotate(-160)', 69.6, .3, 'power2.out');
  G(`#${s.id} .cam`, { scale: 1.12, rotation: -1.2 }, { scale: 1.0, rotation: 1, duration: 4.6, ease: 'power1.out' }, s.a);
  return { bg, svg, fg, html, dof: true };
};

SC.s3f = s => {
  const bg = bgStudio();
  const back = [0, 1, 2, 3, 4, 5, 6].map(i => extra(i, { id: `s3f-b${i}`, x: 380 + i * 195, y: 770, s: .5 })).join('');
  const front = aluno({ id: 's3f-al', x: 620, y: 935, s: .64, face: 'big' }) + extra(5, { id: 's3f-f0', x: 1300, y: 935, s: .64 });
  const svg = `${back}${front}${coach({ id: 's3f-co', x: 960, y: 985, s: .7, face: 'big' })}${tri({ id: 's3f-tr', x: V(1560, 1470), y: 975, s: .4 })}
<rect id="s3f-dark" ${FULL} fill="#030205" opacity=".9"/>`;
  const fg = bokeh(s.id, 12, 31, s.a, s.b + .6, { op: .35 });
  const html = `<div class="title" id="s3f-t" style="top:70px">${kt('s3f-t1', 'sala', 'fino', 'font-size:56px')}${kt('s3f-t2', 'EXPERIENCE', 'grande', 'font-size:120px', true)}</div>`;
  KF(`#${s.id} .led`, [{ opacity: .15, duration: .01 }, { opacity: 1, duration: .05 }, { opacity: .2, duration: .06 }, { opacity: 1, duration: .1 }], 72.85);
  O('#s3f-dark', .9, .12, 73.0, .9);
  G(`#${s.id} .mood circle`, { opacity: 0 }, { opacity: .38, duration: .4, stagger: .25 }, 73.3);
  ktIn('s3f-t1', ct('s3f', 0) + 1.1, 'up'); ktIn('s3f-t2', ct('s3f', 0) + 1.25, 'drop', .04);
  O('#s3f-dark', .12, 0, 74.2, .6);
  const who = ['s3f-b0', 's3f-b1', 's3f-b2', 's3f-b3', 's3f-b4', 's3f-b5', 's3f-b6', 's3f-f0', 's3f-al', 's3f-co'];
  const beat = .5, a = 75.6, n = Math.floor((s.b + .4 - a) / beat) - 1;
  who.forEach((w, i) => {
    const d = (i % 3) * .03;
    T(`#${w} .arm-l`, 'rotate(20)', 'rotate(150)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .arm-r`, 'rotate(-20)', 'rotate(-150)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .fore-l`, 'rotate(-40)', 'rotate(-10)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .fore-r`, 'rotate(40)', 'rotate(10)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .bob`, 'translate(0,14)', 'translate(0,-26)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .leg-l`, 'rotate(10)', 'rotate(0)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .leg-r`, 'rotate(-10)', 'rotate(0)', a + d, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
  });
  T('#s3f-tr .tarm-l', 'rotate(40)', 'rotate(160)', a + .14, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
  T('#s3f-tr .tarm-r', 'rotate(-40)', 'rotate(-160)', a + .14, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
  T('#s3f-tr .bob', 'translate(0,0)', 'translate(0,-50)', a + .14, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  T('#s3f-tr .tsq', 'scale(1.1,0.9)', 'scale(0.92,1.08)', a + .14, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  [0, 1, 2, 3].forEach(i => T(`#${s.id} #bm${i}`, `rotate(${i % 2 ? 14 : -14})`, `rotate(${i % 2 ? -18 : 18})`, 73.4, 1.4, 'sine.inOut', `,repeat:${Math.floor((s.b - 73.4) / 1.4)},yoyo:true`));
  G(`#${s.id} .mood`, { opacity: 1 }, { opacity: .55, duration: beat, ease: 'sine.inOut', repeat: n, yoyo: true }, a);
  cam(s.id, { scale: 1.08 }, { scale: 1 }, s.a, 10.4);
  return { bg, svg, fg, html, dof: true };
};

SC.s4a = s => {
  let grid = '';
  for (let i = 0; i < 11; i++) grid += `<line x1="${620 + i * 68}" y1="350" x2="${620 + i * 68}" y2="490" stroke="${P.teal}" stroke-width="2" opacity=".6"/>`;
  const bg = bgGym({ dim: .78 });
  const svg = `<polygon points="960,700 580,420 1340,420" fill="${P.teal}" opacity=".12"/>
<g id="s4a-holo" opacity="0" filter="url(#glow)"><ellipse cx="960" cy="420" rx="380" ry="100" fill="${P.teal}" fill-opacity=".12" stroke="${P.teal}" stroke-width="5"/>${grid}
<rect id="s4a-scan" x="580" y="330" width="760" height="6" fill="#bff6ff" opacity=".7"/>
<circle cx="800" cy="430" r="13" fill="${P.green}"/><circle cx="1120" cy="400" r="13" fill="${P.orange}"/></g>
${tri({ id: 's4a-tr', x: 960, y: 935, s: .72 })}`;
  T('#s4a-tr .pup', 'translate(0,0)', 'translate(0,-10)', s.a, .3);
  KF('#s4a-holo', [{ opacity: 1, duration: .1 }, { opacity: .3, duration: .06 }, { opacity: 1, duration: .1 }, { opacity: .6, duration: .05 }, { opacity: 1, duration: .1 }], 83.0);
  G('#s4a-scan', { y: 0 }, { y: 180, duration: .7, ease: 'none', repeat: 3 }, 83.1);
  T('#s4a-tr .pup', 'translate(0,-10)', 'translate(0,3)', 84.3, .3);
  T('#s4a-tr .tarm-r', 'rotate(-40)', 'rotate(-120)', 83.3, .35, 'back.out(2)');
  cam(s.id, { scale: 1 }, { scale: 1.12 }, s.a, 3);
  return { bg, svg, fg: bokeh(s.id, 6, 32, s.a, s.b + .6, { op: .25 }), dof: true };
};

SC.s4b = s => {
  seed(61);
  let blocks = '';
  for (let x = 30; x < W; x += 130) for (let y = 30 + (VERT ? -780 : 0); y < YB; y += 130) { if (rnd() < .12) continue; blocks += `<rect x="${f(x + rnd() * 10)}" y="${f(y + rnd() * 10)}" width="${f(96 + rnd() * 14)}" height="${f(96 + rnd() * 14)}" rx="10" fill="#121a33"/>`; }
  const path = 'M420,820 L420,640 L900,640 L900,420 L1380,420 L1380,300';
  let dots = '';
  for (let i = 0; i < 30; i++) { const ang = rnd() * Math.PI * 2, r = 900 + rnd() * 400; dots += `<g class="dt" transform="translate(${f(Math.cos(ang) * r)},${f(Math.sin(ang) * r)})"><circle r="10" fill="${PAL[i % PAL.length]}"/></g>`; }
  const bg = `<rect ${FULL} fill="#0a1022"/>${blocks}<path d="M-40,180 C500,260 900,40 1960,120" stroke="#0d2a44" stroke-width="70" fill="none"/>`;
  const svg = `<path id="s4b-path" d="${path}" stroke="url(#gRainU)" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" stroke-dasharray="1500" stroke-dashoffset="1500"/>
<path id="s4b-com" d="${path}" stroke="#fff" stroke-width="8" fill="none" stroke-linecap="round" stroke-dasharray="40 1500" stroke-dashoffset="40" filter="url(#glow)" opacity="0"/>
<g filter="url(#glow)"><circle cx="420" cy="820" r="26" fill="${P.green}"/></g>
<g id="s4b-ring" transform="translate(1380,300) scale(0)"><circle r="40" fill="none" stroke="${P.orange}" stroke-width="6"/><circle r="70" fill="none" stroke="${P.orange}" stroke-width="3" opacity=".6"/></g>
<g transform="translate(1380,300)"><g id="s4b-dots">${dots}</g></g>
<g transform="translate(1380,330)"><g id="s4b-bld" transform="scale(1,0)">
<polygon points="0,0 -110,-60 -110,-300 0,-240" fill="${P.teal}" opacity=".8"/><polygon points="0,0 110,-60 110,-300 0,-240" fill="${P.orange}" opacity=".75"/><polygon points="0,-240 -110,-300 0,-360 110,-300" fill="${P.lime}" opacity=".9"/>
${[0, 1, 2, 3].map(i => `<line class="wn" x1="-95" y1="${-80 - i * 50}" x2="-15" y2="${-38 - i * 50}" stroke="#fff" stroke-width="5" opacity=".7"/><line class="wn" x1="15" y1="${-38 - i * 50}" x2="95" y2="${-80 - i * 50}" stroke="#fff" stroke-width="5" opacity=".7"/>`).join('')}</g></g>`;
  const html = `<div class="tag" style="left:${V(300, 340)}px;top:860px">EXPERIENCE</div>`;
  AT('#s4b-path', 'stroke-dashoffset', '1500', '0', 85.8, 3.6, 'power1.inOut');
  O('#s4b-com', 0, 1, 85.8, .2); AT('#s4b-com', 'stroke-dashoffset', '40', '-1500', 85.8, 3.6, 'power1.inOut'); O('#s4b-com', 1, 0, 89.3, .3);
  T('#s4b-ring', 'translate(1380,300) scale(0)', 'translate(1380,300) scale(1.4)', 89.5, .6, 'power2.out', ',repeat:2');
  T('#s4b-bld', 'scale(1,0)', 'scale(1,1)', 90.4, 1.1, 'back.out(1.3)');
  G('#s4b-bld .wn', { opacity: .1 }, { opacity: .9, duration: .1, stagger: { each: .08, from: 'random' } }, 91.3);
  for (let i = 0; i < 30; i++) G(`#s4b-dots .dt:nth-child(${i + 1})`, { opacity: 0 }, { opacity: 1, duration: .3 }, 91.4 + i * .08);
  A.push(`tl.to("#s4b-dots .dt",{attr:{transform:"translate(0,0)"},duration:1.6,ease:"power2.in",stagger:.08,immediateRender:false},91.5);`);
  O('#s4b-dots', 1, 0, 94.3, .3);
  G(`#${s.id} .cam`, { scale: 1, x: 0, y: 0 }, { scale: V(1.25, 1.0), x: V(-220, 0), y: V(150, 110), duration: 9.4, ease: 'power1.inOut' }, s.a);
  return { bg, svg, html, dof: false };
};

SC.s4c = s => {
  let panes = '', lit = '';
  for (let i = 0; i < 7; i++) { const x = 260 + i * 200; panes += `<rect x="${x}" y="420" width="190" height="390" fill="#1c2238"/>`; lit += `<rect x="${x}" y="420" width="190" height="390" fill="url(#gGlass)"/>`; }
  const bg = `<rect ${FULL} fill="url(#gDusk)"/>${bokeh('s4c-bgb', 10, 33, s.a, s.b + .6, { op: .25, ymax: 400 })}
<rect x="160" y="160" width="1600" height="660" fill="#191826"/><rect x="150" y="146" width="1620" height="24" fill="#2a2640"/>
<rect x="560" y="196" width="800" height="170" rx="12" fill="#0b0a10" stroke="#2b2838" stroke-width="4"/>
${panes}<g id="s4c-lit" opacity="0">${lit}<g filter="url(#glow)" stroke="#fff6e0" stroke-width="6"><line x1="280" y1="450" x2="1640" y2="450"/><line x1="280" y1="486" x2="1640" y2="486"/></g>
<g fill="#3a1a3a"><rect x="320" y="680" width="100" height="130" rx="10"/><rect x="760" y="660" width="70" height="150" rx="8"/><rect x="1300" y="690" width="130" height="120" rx="10"/></g></g>
<rect x="0" y="820" width="${W}" height="${YB - 820}" fill="#2a1f33"/><ellipse id="s4c-spill" cx="960" cy="860" rx="900" ry="90" fill="#ffb27a" opacity="0" filter="url(#blur30)"/>`;
  const svg = `${aluno({ id: 's4c-al', x: 720, y: 945, s: .8, face: 'wow' })}${coach({ id: 's4c-co', x: 1200, y: 945, s: .8, face: 'smile', face2: 'big' })}
${tri({ id: 's4c-tr', x: 792, y: 590, s: .28 })}<rect id="s4c-warm" ${FULL} fill="#ff9a5a" opacity="0" style="mix-blend-mode:soft-light"/>`;
  const html = `<div class="sign" id="s4c-sign" style="top:206px">${nomeBranco(300)}${kt('s4c-open', 'OPEN', 'grande', 'font-size:96px;line-height:1', true)}</div><div class="flash" id="s4c-fl"></div>`;
  KF('#s4c-lit', [{ opacity: 1, duration: .08 }, { opacity: .25, duration: .06 }, { opacity: 1, duration: .08 }, { opacity: .5, duration: .05 }, { opacity: 1, duration: .2 }], 96.5);
  O('#s4c-spill', 0, .35, 96.6, .5); O('#s4c-warm', 0, .45, 96.6, .5);
  T('#s4c-al .head', 'rotate(0)', 'rotate(-6)', 96.8, .4); T('#s4c-co .head', 'rotate(0)', 'rotate(5)', 96.9, .4); mouth('s4c-co', 96.9);
  T('#s4c-al .arm-l', 'rotate(8)', 'rotate(40)', 96.9, .4, 'back.out(2)'); T('#s4c-al .fore-l', 'rotate(-10)', 'rotate(-140)', 96.9, .4, 'back.out(2)');
  tjump('s4c-tr', 97.0, 70, 2, .8); mouth('s4c-tr', 97.0);
  const to = ct('s4c', 2);
  G('#s4c-sign', { opacity: 0 }, { opacity: 1, duration: .1 }, to - .05);
  ktIn('s4c-open', to, 'drop', .06); flash(s.id, to + .2, .45); shake(s.id, to + .25, 12);
  G(`#${s.id} .cam`, { scale: 1.14, y: -50 }, { scale: 1.02, y: 0, duration: 7.4, ease: 'power1.inOut' }, s.a);
  return { bg, svg, html, fg: bokeh(s.id, 6, 34, s.a, s.b + .6, { op: .28, warm: true }), dof: true };
};

SC.s5 = s => {
  seed(71);
  const depth = y => .55 + (y - 360) / 640 * .45;
  let pil = '', mus = '', col = '';
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const y = 400 + r * 150, k = depth(y), x = 290 + c * 120 - r * 26; pil += `<g transform="translate(${f(x)},${y}) scale(${f(k * .9)})"><rect x="-40" y="-18" width="80" height="140" rx="12" fill="#efe4d2"/><rect x="-32" y="-8" width="64" height="40" rx="8" fill="#c9b79a"/></g>`; }
  for (let r = 0; r < 4; r++) for (let c = 0; c < 3; c++) { const y = 420 + r * 150, k = depth(y), x = 800 + c * 160; mus += `<g transform="translate(${f(x)},${y}) scale(${f(k * .9)})"><rect x="-36" y="-110" width="72" height="150" rx="10" fill="${(r + c) % 2 ? '#e2203a' : '#c8962e'}"/><rect x="-46" y="30" width="92" height="22" rx="8" fill="#16181d"/></g>`; }
  const ppl = [];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) { const y = 480 + r * 190, k = depth(y) * .3, x = 1390 + c * 140 + r * 30; ppl.push({ x, y, k }); col += `<rect x="${f(x - 55 * k / .3)}" y="${f(y - 6)}" width="${f(110 * k / .3)}" height="${f(26 * k / .3)}" rx="10" fill="${PAL[(r * 3 + c) % PAL.length]}" opacity=".7"/>`; }
  col += ppl.map((p, i) => extra(i + 2, { id: `s5-p${i}`, x: f(p.x), y: p.y, s: f(p.k) })).join('');
  const sp = [[560, 640, 'aluno'], [1050, 800, 'x0'], [420, 900, 'x1']].map(([x, y, w], i) => w === 'aluno' ? aluno({ id: `s5-m${i}`, x, y, s: f(depth(y) * .3) }) : extra(i, { id: `s5-m${i}`, x, y, s: f(depth(y) * .3) })).join('');
  let waves = '';
  [[560, 10, .9], [620, 6, .7], [690, 4, .55]].forEach(([y, w, o], i) => { let d = `M0,${y}`; for (let x = 0; x <= 3900; x += 60) d += ` L${x},${f(y + Math.sin(x / 140 + i) * 36)}`; waves += `<path d="${d}" stroke="url(#gRainU)" stroke-width="${w}" fill="none" opacity="${o}" filter="url(#glow)"/>`; });
  let notes = '';
  for (let i = 0; i < 10; i++) notes += `<g class="nt" transform="translate(${f(1300 + rnd() * 500)},${f(460 + rnd() * 300)})"><ellipse cx="0" cy="0" rx="14" ry="10" fill="${PAL[i % PAL.length]}"/><rect x="10" y="-52" width="5" height="52" fill="${PAL[i % PAL.length]}"/></g>`;
  const zone = (pts, id) => `<polygon id="${id}" points="${pts}" fill="none" stroke="url(#gRain)" stroke-width="8" stroke-linejoin="round" filter="url(#glow)" opacity="0"/>`;
  const bg = `<rect ${FULL} fill="#1a1420"/><rect x="0" y="100" width="${W}" height="230" fill="#241c2c"/>
<g class="led5" filter="url(#glow)">${[140, 190, 240].map((y, i) => `<line x1="140" y1="${y}" x2="1780" y2="${y}" stroke="#fff4dc" stroke-width="${8 - i * 2}" opacity=".9"/>`).join('')}</g>
<polygon points="200,330 1720,330 1900,1000 20,1000" fill="url(#gWood)"/>
${[...Array(13)].map((_, i) => `<line x1="${f(200 + i * 126.7)}" y1="330" x2="${f(20 + i * 156.7)}" y2="1000" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`).join('')}`;
  const svg = `${pil}${mus}${col}${sp}
${zone('200,330 700,330 640,1000 20,1000', 's5-z1')}${zone('710,330 1210,330 1270,1000 650,1000', 's5-z2')}${zone('1220,330 1720,330 1900,1000 1280,1000', 's5-z3')}${zone('200,330 1720,330 1900,1000 20,1000', 's5-z4')}
<g id="s5-waves" opacity="0"><g id="s5-wv">${waves}</g></g><g id="s5-notes" opacity="0">${notes}</g>
${tri({ id: 's5-tr', x: 0, y: 600, s: .34, pos: 'translate(1750,0)' })}
<rect x="0" y="1000" width="${W}" height="${YB - 1000}" fill="#120e16"/>${vig}`;
  const html = `<div class="tag" id="s5-l1" style="left:330px;top:258px">PILATES</div><div class="tag" id="s5-l2" style="left:825px;top:258px">MUSCULAÇÃO</div><div class="tag" id="s5-l3" style="left:1340px;top:258px">COLETIVAS</div>`;
  G(`#${s.id} .led5 line`, { opacity: .1 }, { opacity: .9, duration: .3, stagger: .25 }, s.a + .3);
  const ids = ppl.map((_, i) => `#s5-p${i} .bob`).join(',');
  T(ids, 'translate(0,0)', 'translate(0,-40)', s.a, .25, 'power1.out', `,repeat:${Math.floor((s.b - s.a) / .25)},yoyo:true`);
  T(ppl.map((_, i) => `#s5-p${i} .arm-l`).join(','), 'rotate(20)', 'rotate(150)', s.a, .5, 'power1.inOut', `,repeat:${Math.floor((s.b - s.a) / .5)},yoyo:true`);
  T(ppl.map((_, i) => `#s5-p${i} .arm-r`).join(','), 'rotate(-20)', 'rotate(-150)', s.a, .5, 'power1.inOut', `,repeat:${Math.floor((s.b - s.a) / .5)},yoyo:true`);
  walk('s5-m0', s.a, s.a + 6, .36, { s: 'passo', g: .15 }); T('#s5-m0 .pos', 'translate(0,0)', 'translate(260,-40)', s.a, 6, 'none');
  const tz = ct('s5', 3);
  const pop = (sel, t) => G(sel, { opacity: 0, y: 20, scale: .6 }, { opacity: 1, y: 0, scale: 1, duration: .45, ease: 'back.out(2.2)' }, t);
  pop('#s5-l1', tz + .1); O('#s5-z1', 0, 1, tz + .1, .35);
  pop('#s5-l2', tz + .9); O('#s5-z2', 0, 1, tz + .9, .35);
  pop('#s5-l3', tz + 1.8); O('#s5-z3', 0, 1, tz + 1.8, .35);
  const tm = ct('s5', 4);
  O('#s5-z1,#s5-z2,#s5-z3', 1, 0, tm, .4); O('#s5-z4', 0, 1, tm + .1, .5);
  const tw = ct('s5', 5);
  O('#s5-z4', 1, 0, tw, .4); G('#s5-l1,#s5-l2,#s5-l3', { opacity: 1 }, { opacity: 0, duration: .4 }, tw);
  O('#s5-waves', 0, 1, tw, .6); O('#s5-notes', 0, 1, tw + .3, .6);
  G('#s5-wv', { x: 0 }, { x: -1900, duration: s.b - tw, ease: 'none' }, tw);
  G('#s5-notes .nt', { y: 0, opacity: 1 }, { y: -280, opacity: 0, duration: 2.2, ease: 'none', stagger: .3, repeat: 1 }, tw + .3);
  T('#s5-tr .pos', 'translate(1750,0)', 'translate(150,0)', tw + .4, s.b - tw - .4, 'none');
  T('#s5-tr .bob', 'translate(0,0)', 'translate(0,-70)', tw + .4, .6, 'sine.inOut', `,repeat:${Math.floor((s.b - tw) / .6)},yoyo:true`);
  T('#s5-tr .tarm-l', 'rotate(40)', 'rotate(120)', tw + .4, .3, 'power2.out'); T('#s5-tr .tarm-r', 'rotate(-40)', 'rotate(-120)', tw + .4, .3, 'power2.out');
  mouth('s5-tr', tw + .4);
  G(`#${s.id} .cam`, { scale: 1.12, x: 120 }, { scale: 1.0, x: 0, duration: 6, ease: 'power2.inOut' }, s.a);
  G(`#${s.id} .cam`, { scale: 1.0, x: 0 }, { scale: 1.06, x: -40, duration: s.b - s.a - 6, ease: 'none' }, s.a + 6);
  return { bg, svg, html, fg: bokeh(s.id, 10, 35, s.a, s.b + .6, { op: .3 }), dof: false };
};

SC.s5d = s => {
  seed(81);
  const A0 = [960, 150], B0 = [1440, 880], C0 = [480, 880];
  const pts = [];
  const along = (p, q2, t) => [p[0] + (q2[0] - p[0]) * t, p[1] + (q2[1] - p[1]) * t];
  for (const [p, q2] of [[A0, B0], [B0, C0], [C0, A0]]) for (const t of [0, .33, .66]) pts.push(along(p, q2, t));
  for (let i = 0; i < 6; i++) pts.push([760 + rnd() * 400, 560 + rnd() * 240]);
  let lines = '';
  for (let i = 0; i < pts.length; i++) { const j = (i * 5 + 3) % pts.length; if (i === j) continue; const [x1, y1] = pts[i], [x2, y2] = pts[j]; const L = Math.hypot(x2 - x1, y2 - y1); lines += `<line class="ln" x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${PAL[i % PAL.length]}" stroke-width="4" opacity=".7" stroke-dasharray="${f(L)}" stroke-dashoffset="${f(L)}"/>`; }
  const dots = pts.map(([x, y], i) => `<g transform="translate(${f(x)},${f(y)})"><g class="pd" transform="scale(1)"><circle r="40" fill="${PAL[i % PAL.length]}" opacity=".9"/><circle r="24" fill="${['#c99a74', '#9a6440', '#f0c9a6', '#7a4a2c', '#e0b48f'][i % 5]}"/><circle cy="-6" r="22" fill="#24170f" opacity=".8"/></g></g>`).join('');
  const bg = `<rect ${FULL} fill="#120f18"/>${[...Array(25)].map((_, i) => `<line x1="${i * 80}" y1="0" x2="${i * 80}" y2="${H}" stroke="#fff" stroke-opacity=".03"/>`).join('')}`;
  const svg = `<g filter="url(#glow)">${lines}</g>
<path id="s5d-tri" d="M${A0} L${B0} L${C0} Z" fill="none" stroke="url(#gTri)" stroke-width="18" stroke-linejoin="round" filter="url(#glow2)" stroke-dasharray="2400" stroke-dashoffset="2400"/>
<circle id="s5d-ring" cx="960" cy="640" r="10" fill="none" stroke="#fff" stroke-width="8" opacity="0"/>${dots}${vig}`;
  const html = `<div class="title" style="${V('left:1480px;width:420px;top:420px', 'left:560px;width:800px;top:955px')}">${kt('s5d-t', 'conexão', 'grande', 'font-size:112px', true)}<div id="s5d-n" style="margin-top:14px">${nomeBranco(300)}</div></div><div class="flash" id="s5d-fl"></div>`;
  A.push(`tl.to("#s5d .ln",{attr:{"stroke-dashoffset":0},duration:.7,ease:"power1.inOut",stagger:.22,immediateRender:false},${f(s.a + .4)});`);
  T('#s5d .pd', 'scale(1)', 'scale(1.14)', s.a, .6, 'sine.inOut', `,repeat:${Math.floor((s.b - s.a) / .6)},yoyo:true`);
  const tt = ct('s5d', 3);
  AT('#s5d-tri', 'stroke-dashoffset', '2400', '0', tt - 1.6, 1.6, 'power2.inOut');
  AT('#s5d-ring', 'r', '10', '900', tt + .1, 1, 'power2.out'); O('#s5d-ring', 0, .7, tt + .1, .05, 'none'); O('#s5d-ring', .7, 0, tt + .2, .9);
  ktIn('s5d-t', tt + .5, 'blur', .05); flash(s.id, tt + .1, .35);
  G('#s5d-n', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .5 }, ct('s5d', 4) + .4);
  cam(s.id, { scale: 1.18 }, { scale: 1 }, s.a, 10, 'power1.out');
  return { bg, svg, html, fg: bokeh(s.id, 8, 36, s.a, s.b + .6, { op: .25 }), dof: false };
};

SC.s6a = s => {
  const bg = bgGym({ dawn: true }) + rays('s6a-r', 1920, 250, 6, 1700, 40, 160, .2);
  const svg = `${coach({ id: 's6a-co', x: 960, y: 980, s: .95, face: 'smile', face2: 'big' })}<g>${dust('s6a', 30, 12, s.a, s.b + .6, [200, 200, 1500, 700], '#ffe2b0')}</g>`;
  T('#s6a-co .head', 'rotate(-8)', 'rotate(0)', s.a + .2, .9, 'power2.out');
  T('#s6a-co .eyes', 'translate(-8,0)', 'translate(0,0)', s.a + .2, .9, 'power2.out');
  mouth('s6a-co', s.a + 1.2);
  T('#s6a-co .arm-r', 'rotate(-8)', 'rotate(-40)', s.a + 1.2, .4, 'back.out(2)'); T('#s6a-co .fore-r', 'rotate(10)', 'rotate(-120)', s.a + 1.2, .4, 'back.out(2)');
  G('#s6a-r', { opacity: .5 }, { opacity: 1, duration: 1.3, ease: 'sine.inOut', repeat: 1, yoyo: true }, s.a);
  cam(s.id, { scale: 1 }, { scale: 1.12 }, s.a, 3);
  return { bg, svg, fg: fgGym() + bokeh(s.id, 8, 37, s.a, s.b + .6, { warm: true, op: .3 }), dof: true };
};

SC.s6b = s => {
  seed(91);
  let crowd = '', ids = [], k = 0;
  for (const [n, y, sc, x0, span] of [[9, 750, .42, 300, 1320], [8, 835, .52, 380, 1160]]) for (let i = 0; i < n; i++) { const id = `s6b-p${k}`; ids.push(id); crowd += extra(k, { id, x: f(x0 + span * i / (n - 1)), y, s: sc }); k++; }
  const front = aluno({ id: 's6b-al', x: 690, y: 960, s: .66, face: 'big' }) + coach({ id: 's6b-co', x: 960, y: 990, s: .7, face: 'big' }) + extra(6, { id: 's6b-x', x: 1230, y: 960, s: .66 });
  ids.push('s6b-al', 's6b-co', 's6b-x');
  let conf = '';
  for (let i = 0; i < 120; i++) conf += `<rect class="cf" x="${f(rnd() * W)}" y="${f(-120 - rnd() * 700)}" width="${f(10 + rnd() * 10)}" height="${f(18 + rnd() * 14)}" rx="3" fill="${PAL[i % PAL.length]}"/>`;
  const bg = bgStudio();
  const svg = `${crowd}${front}${tri({ id: 's6b-tr', x: 1480, y: 985, s: .42 })}<g id="s6b-conf">${conf}</g>`;
  const html = `<div class="flash" id="s6b-fl"></div>`;
  const a = 130.8, beat = .55, n = Math.floor((s.b + .4 - a) / beat) - 1;
  ids.forEach((id, i) => {
    const d = (i % 4) * .06;
    T(`#${id} .arm-l`, 'rotate(8)', 'rotate(155)', a + d, .4, 'back.out(1.6)'); T(`#${id} .fore-l`, 'rotate(-10)', 'rotate(10)', a + d, .4, 'back.out(1.6)');
    T(`#${id} .arm-r`, 'rotate(-8)', 'rotate(-155)', a + d, .4, 'back.out(1.6)'); T(`#${id} .fore-r`, 'rotate(10)', 'rotate(-10)', a + d, .4, 'back.out(1.6)');
    T(`#${id} .arm-l`, 'rotate(155)', 'rotate(130)', a + .45 + d, beat, 'sine.inOut', `,repeat:${n},yoyo:true`);
    T(`#${id} .arm-r`, 'rotate(-155)', 'rotate(-130)', a + .45 + d, beat, 'sine.inOut', `,repeat:${n},yoyo:true`);
    T(`#${id} .bob`, 'translate(0,8)', 'translate(0,-30)', a + d, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  });
  T('#s6b-tr .tarm-l', 'rotate(40)', 'rotate(165)', a, .4, 'back.out(1.6)'); T('#s6b-tr .tarm-r', 'rotate(-40)', 'rotate(-165)', a, .4, 'back.out(1.6)');
  tjump('s6b-tr', a, 110, 10, .9); mouth('s6b-tr', a);
  flash(s.id, a, .35); shake(s.id, a + .05, 14);
  G('#s6b-conf .cf', { y: 0, rotation: 0 }, { y: 1500, rotation: 540, duration: 5.5, ease: 'none', stagger: .04 }, a + .1);
  [0, 1, 2, 3].forEach(i => T(`#${s.id} #bm${i}`, `rotate(${i % 2 ? 14 : -14})`, `rotate(${i % 2 ? -18 : 18})`, s.a, 1.2, 'sine.inOut', `,repeat:${Math.floor((s.b - s.a) / 1.2)},yoyo:true`));
  cam(s.id, { scale: 1 }, { scale: 1.12 }, s.a, 10.4);
  return { bg, svg, html, fg: bokeh(s.id, 12, 38, s.a, s.b + .6, { op: .32 }), dof: true };
};

SC.s6c = s => {
  seed(95);
  let fw = '';
  [[560, 200], [1360, 160], [960, 120]].forEach(([x, y], k) => { fw += `<g id="s6c-fw${k}" transform="translate(${x},${y}) scale(0)" filter="url(#glow)">`; for (let i = 0; i < 14; i++) fw += `<circle cx="0" cy="-110" r="7" fill="${PAL[(i + k) % PAL.length]}" transform="rotate(${f(i * 360 / 14)})"/>`; fw += '</g>'; });
  const bg = bgNight({ seed: 13 });
  const svg = `${fw}${facade('s6c-o', 220, 330, 640, 600)}${facade('s6c-e', 1060, 330, 640, 600)}
<path id="s6c-br" d="M860,600 Q960,400 1060,600" stroke="url(#gRain)" stroke-width="16" fill="none" stroke-linecap="round" filter="url(#glow2)" stroke-dasharray="360" stroke-dashoffset="360"/>
<circle id="s6c-pk" r="10" fill="#fff" filter="url(#glow)" opacity="0" cx="860" cy="600"/>${vig}`;
  const html = `<div class="sign2" id="s6c-so" style="left:260px;top:372px;width:560px">${nomeBranco(220)}${kt('s6c-o1', 'OPEN', 'grande', 'font-size:80px;line-height:1', true)}</div>
<div class="sign2" id="s6c-se" style="left:1100px;top:372px;width:560px">${nomeBranco(220)}${kt('s6c-e1', 'EXPERIENCE', 'grande', 'font-size:72px;line-height:1.05', true)}</div>`;
  A.push(`tl.set("#s6c-o .on,#s6c-e .on,#s6c-o .spill,#s6c-e .spill",{opacity:0},${f(s.a)});`);
  const to = ct('s6c', 1), tb = ct('s6c', 2), te = ct('s6c', 4);
  KF('#s6c-o .on', [{ opacity: 1, duration: .06 }, { opacity: .3, duration: .05 }, { opacity: 1, duration: .2 }], to); O('#s6c-o .spill', 0, .25, to, .4);
  G('#s6c-so', { opacity: 0 }, { opacity: 1, duration: .1 }, to - .05); ktIn('s6c-o1', to, 'drop', .06);
  AT('#s6c-br', 'stroke-dashoffset', '360', '0', tb, 1.4, 'power2.inOut');
  O('#s6c-pk', 0, 1, tb + .2, .1);
  A.push(`tl.fromTo("#s6c-pk",{attr:{cx:860,cy:600}},{keyframes:[{attr:{cx:910,cy:520},duration:.35},{attr:{cx:960,cy:500},duration:.3},{attr:{cx:1010,cy:520},duration:.3},{attr:{cx:1060,cy:600},duration:.35}],repeat:2,immediateRender:false},${f(tb + .2)});`);
  KF('#s6c-e .on', [{ opacity: 1, duration: .06 }, { opacity: .3, duration: .05 }, { opacity: 1, duration: .2 }], te); O('#s6c-e .spill', 0, .25, te, .4);
  G('#s6c-se', { opacity: 0 }, { opacity: 1, duration: .1 }, te - .05); ktIn('s6c-e1', te, 'drop', .04);
  [0, 1, 2].forEach(k => { const x = [560, 1360, 960][k], y = [200, 160, 120][k], t = te + .3 + k * .35; T(`#s6c-fw${k}`, `translate(${x},${y}) scale(0)`, `translate(${x},${y}) scale(1.3)`, t, .7, 'power2.out'); O(`#s6c-fw${k}`, 1, 0, t + .5, .5); });
  G(`#${s.id} .trails`, { x: 0 }, { x: 1700, duration: 7.8, ease: 'none' }, s.a);
  G(`#${s.id} .cam`, { scale: 1.12, y: -30 }, { scale: 1, y: 0, duration: 7.8, ease: 'power1.inOut' }, s.a);
  return { bg, svg, html, fg: bokeh(s.id, 8, 39, s.a, s.b + .6, { op: .25, ymin: 500 }), dof: true };
};

SC.s6d = s => {
  seed(97);
  let streaks = '';
  for (let i = 0; i < 16; i++) { const a = rnd() * Math.PI * 2; streaks += `<line class="sk" x1="${f(960 + Math.cos(a) * 1200)}" y1="${f(420 + Math.sin(a) * 1200)}" x2="${f(960 + Math.cos(a) * 1500)}" y2="${f(420 + Math.sin(a) * 1500)}" stroke="${PAL[i % PAL.length]}" stroke-width="6" stroke-linecap="round" filter="url(#glow)"/>`; }
  const svg = `<rect ${FULL} fill="#000"/><g id="s6d-sk">${streaks}</g><circle id="s6d-ring" cx="960" cy="390" r="10" fill="none" stroke="#fff" stroke-width="8" opacity="0"/>`;
  const html = `<div id="s6d-br" class="brilho"></div>
<div class="title" id="s6d-sym" style="top:190px">${simboloCor(380)}</div>
<div class="title" id="s6d-txt" style="top:560px">${nomeSloganCor(600)}</div>
<div id="s6d-ref" class="reflexo"></div><div class="flash" id="s6d-fl"></div>`;
  A.push(`tl.to("#s6d-sk .sk",{attr:{x1:960,y1:420,x2:960,y2:420},duration:.7,ease:"power3.in",stagger:.02,immediateRender:false},${f(s.a + .1)});`);
  G('#s6d-sk', { opacity: 1 }, { opacity: 0, duration: .2 }, s.a + .95);
  flash(s.id, s.a + .9, .7);
  AT('#s6d-ring', 'r', '10', '1100', s.a + .9, 1.1, 'power2.out'); O('#s6d-ring', 0, .7, s.a + .9, .05, 'none'); O('#s6d-ring', .7, 0, s.a + 1, 1);
  G('#s6d-br', { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: 1, ease: 'power2.out' }, s.a + .9);
  G('#s6d-sym', { opacity: 0, scale: .4, rotation: -20, filter: 'blur(14px)' }, { opacity: 1, scale: 1, rotation: 0, filter: 'blur(0px)', duration: .8, ease: 'back.out(1.8)' }, s.a + .9);
  G('#s6d-txt', { opacity: 0, y: 50, clipPath: 'inset(0 0 100% 0)' }, { opacity: 1, y: 0, clipPath: 'inset(0 0 0% 0)', duration: .7, ease: 'power3.out' }, s.a + 1.8);
  G('#s6d-ref', { x: -1400 }, { x: 1400, duration: 1.1, ease: 'power2.inOut' }, s.a + 2.8);
  G('#s6d-sym', { y: 0 }, { y: -10, duration: 1.8, ease: 'sine.inOut', repeat: 3, yoyo: true }, s.a + 1.8);
  G('#s6d', { opacity: 1 }, { opacity: 0, duration: .8 }, DUR - .8);
  return { svg, html, fg: bokeh(s.id, 10, 40, s.a + 1, s.b, { op: .22 }), dof: false };
};

// ---------- montagem ----------
let body = '';
const TR_OVER = { fade: .5, zoom: .45, wipe: 0, whip: 0, flash: 0 };
let wipes = '', wi = 0;
SHOTS.forEach((s, i) => {
  CUR = s.id;
  const r = SC[s.id](s);
  const nx = SHOTS[i + 1];
  const over = nx ? (TR_OVER[nx.tr] || 0) : 0;
  const dur = Math.min(DUR, s.b + over) - s.a;
  const svgL = c => `<svg viewBox="0 ${Y0} ${W} ${HH}" width="${W}" height="${HH}" style="top:${Y0}px">${c}</svg>`;
  if (r.bg) r.bg = ext(s.id) + r.bg; else r.svg = ext(s.id) + r.svg;
  const vc = VCAM[s.id], wopen = VERT ? `<div class="world" style="transform:translate(${f(540 - vc[0] * vc[2])}px,${f(740 - vc[1] * vc[2])}px) scale(${vc[2]})">` : '', wclose = VERT ? '</div>' : '';
  body += `<div id="${s.id}" class="clip scene" data-start="${f(s.a)}" data-duration="${f(dur)}">${wopen}<div class="shk"><div class="cam">`
    + (r.bg ? `<div class="L0${r.dof ? ' dof' : ''}">${svgL(r.bg)}</div>` : '')
    + `<div class="L1">${svgL(r.svg)}</div>`
    + (r.fg ? `<div class="L2">${svgL(r.fg)}</div>` : '')
    + (r.html || '') + `</div></div>${wclose}</div>\n`;
  if (r.bg) G(`#${s.id} .L0`, { x: 30, scale: 1 }, { x: -30, scale: 1.04, duration: dur, ease: 'none' }, s.a);
  if (r.fg) G(`#${s.id} .L2`, { x: -110 }, { x: 110, duration: dur, ease: 'none' }, s.a);
  // transição de entrada
  const t = s.a, p = SHOTS[i - 1];
  if (!p) return;
  if (s.tr === 'wipe') cue(t - .5, 'whoosh', .95); else if (s.tr === 'whip') cue(t - .24, 'whip', 1); else if (s.tr === 'flash') cue(t - .06, 'impact', .75); else if (s.tr === 'zoom') cue(t - .15, 'whoosh', .6);
  if (s.tr === 'fade') { A.push(`tl.set("#${s.id}",{opacity:0},0);`); G(`#${s.id}`, { opacity: 0 }, { opacity: 1, duration: .5, ease: 'none' }, t); }
  else if (s.tr === 'zoom') {
    A.push(`tl.set("#${s.id}",{opacity:0},0);`);
    G(`#${p.id}`, { scale: 1, filter: 'blur(0px)' }, { scale: 1.4, filter: 'blur(10px)', duration: .45, ease: 'power2.in' }, t - .05);
    G(`#${s.id}`, { opacity: 0, scale: .82 }, { opacity: 1, scale: 1, duration: .5, ease: 'power2.out' }, t);
  } else if (s.tr === 'whip') {
    G(`#${p.id}`, { x: 0, filter: 'blur(0px)' }, { x: -900, filter: 'blur(26px)', duration: .22, ease: 'power2.in' }, t - .22);
    G(`#${s.id}`, { x: 900, filter: 'blur(26px)' }, { x: 0, filter: 'blur(0px)', duration: .32, ease: 'power2.out' }, t);
  } else if (s.tr === 'flash') {
    wipes += `<div id="fx${wi}" class="clip flashg" data-start="${f(t - .08)}" data-duration=".6"></div>\n`;
    A.push(`tl.set("#fx${wi}",{opacity:0},0);`);
    KF(`#fx${wi}`, [{ opacity: 1, duration: .08 }, { opacity: 0, duration: .45, ease: 'power2.out' }], t - .08);
    G(`#${s.id} .cam`, { filter: 'brightness(1.8)' }, { filter: 'brightness(1)', duration: .5, ease: 'power2.out' }, t);
    wi++;
  } else if (s.tr === 'wipe') {
    wipes += `<div id="fx${wi}" class="clip wipe" data-start="${f(t - .5)}" data-duration="1.0"><i style="background:${P.green}"></i><i style="background:${P.yellow}"></i><i style="background:${P.orange}"></i><i style="background:${P.red}"></i></div>\n`;
    A.push(`tl.set("#fx${wi} i",{x:${V(2300, 1500)},skewX:-16},0);`);
    A.push(`tl.to("#fx${wi} i",{x:${V(-3300, -2600)},duration:1,ease:"power2.inOut",stagger:.05,immediateRender:false},${f(t - .5)});`);
    wi++;
  }
});
// ---------- efeitos sonoros específicos de cada cena ----------
{
  // som de sala (interiores) para nunca ficar em silêncio absoluto
  for (const [t, g] of [[0, .3], [9.6, .45], [21, .5], [25.2, .5], [36.2, .45], [49.6, .4], [57, .35], [68.6, .5], [72.6, .45], [82.6, .4], [94.6, .4], [101.6, .45], [113.6, .45], [127.6, .4], [130.2, .45]]) cue(t, 'ambiente', g);
  cue(.7, 'porta', .8); cue(1.6, 'shimmer', .35);
  cue(10.45, 'tap', .5); cue(11.25, 'tap', .35);
  cue(25.2, 'esteira', .55); for (let t = 25.35; t < 29.1; t += 1) cue(t, 'bip', .3);
  cue(33.6, 'expira', .55);
  { const t0 = ct('s3a', 1) - .4; cue(t0, 'neon', .55); }
  cue(43.6, 'noite', .55); cue(44.3, 'carro', .45); cue(47.4, 'carro', .35);
  cue(57.7, 'passaros', .4); cue(59.6, 'passaros', .3);
  for (let t = 75.6; t < 82.9; t += 1) cue(t + .25, 'clap', .3);
  cue(83.0, 'holo', .5);
  cue(103.2, 'metal', .3); cue(106.6, 'metal', .25); cue(110.4, 'metal', .2);
  cue(130.8, 'canhao', .75);
  cue(140.2, 'noite', .45); cue(141.0, 'carro', .35); cue(144.6, 'carro', .3); cue(5.6, 'pop', .35);
  cue(11.5, 'swish', .45);
  cue(22.85, 'clap', .7); cue(ct('s2c', 1) + .4, 'pop', .6);
  cue(25.8, 'pop', .45);
  cue(29.2, 'rain', .7); cue(29.6, 'carro', .3); cue(33.0, 'shimmer', .8);
  cue(ct('s2f', 2) + .3, 'ping', .55);
  { const t0 = ct('s3a', 1) - .4; cue(t0, 'click', .7); cue(t0 + .11, 'click', .45); cue(t0 + .22, 'click', .6); }
  for (let i = 0; i < 12; i++) cue(50 + i * .42, 'tick', .45);
  cue(57.3, 'shimmer', .45);
  { const t2 = ct('s3d', 1) + 1.6, t3 = ct('s3d', 2) + .9; cue(t2, 'whoosh', .8); cue(t3 - 1.6, 'riser', .8); }
  cue(68.75, 'swish', .6); cue(69.45, 'clap', .9);
  cue(72.85, 'click', .8); cue(73.3, 'shimmer', .45); for (let t = 75.6; t < 82.9; t += .5) cue(t, 'beat', .42);
  cue(83.0, 'zap', .6);
  cue(85.8, 'riser', .45); cue(89.5, 'ping', .7); cue(90.4, 'rise', .7); for (let t = 91.5; t < 94.2; t += .32) cue(t, 'tick', .22);
  cue(96.5, 'click', .8); cue(96.6, 'shimmer', .6);
  for (let i = 0; i < 3; i++) cue(101.9 + i * .25, 'click', .45);
  { const tz = ct('s5', 3); [0, .8, 1.7].forEach(d => cue(tz + .1 + d, 'pop', .55)); cue(ct('s5', 4) + .1, 'shimmer', .5); const tw = ct('s5', 5); cue(tw, 'shimmer', .6); for (let t = tw; t < 117.8; t += .5) cue(t, 'beat', .32); }
  for (let k = 0; k < 15; k++) cue(118.4 + k * .22, 'tick', .3);
  cue(ct('s5d', 3) - 1.6, 'riser', .6);
  cue(127.8, 'shimmer', .45);
  cue(130.8, 'applause', .85);
  { const to = ct('s6c', 1), tb = ct('s6c', 2), te = ct('s6c', 4); cue(to, 'click', .7); cue(tb, 'swish', .6); cue(te, 'click', .7); [0, 1, 2].forEach(k => cue(te + .3 + k * .35, 'firework', .7)); }
  cue(147.7, 'riser', .9); cue(150.4, 'shimmer', .6);
}
fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, 'sfx_deixas.json'), JSON.stringify({ duracao: DUR, deixas: CUES.sort((a, b) => a[0] - b[0]) }, null, 0));
// legendas
let caps = '', ci = 0;
for (const s of SHOTS) s.caps.forEach((c, i) => {
  const [a, b] = CT[s.id][i];
  const words = c.replace(/\*([^*]+)\*/g, (m, g) => g.split(' ').map(w => `\u0001${w}`).join(' ')).split(' ');
  const spans = words.map(w => w.startsWith('\u0001') ? `<span class="w k">${w.slice(1)}</span>` : `<span class="w">${w}</span>`).join(' ');
  caps += `<div id="cap${ci}" class="clip cap" data-start="${f(a)}" data-duration="${f(b - a)}"><p>${spans}</p></div>\n`;
  A.push(`tl.fromTo("#cap${ci} .w",{opacity:0,y:26,filter:"blur(6px)"},{opacity:1,y:0,filter:"blur(0px)",duration:.3,ease:"power2.out",stagger:${f(Math.min(.12, (b - a) * .6 / words.length))},immediateRender:false},${f(a)});`);
  ci++;
});
// vida "parada" dos personagens: respirar, balançar a cabeça, piscar, rabo de cavalo; mascote flutua, brilha e olha em volta
let idle = 0;
for (const s of SHOTS) {
  const list = CHARS[s.id] || []; seed(Math.round(s.a * 10) + 3);
  const a = s.a, b = Math.min(DUR, s.b + .6);
  for (const c of list) {
    const id = c.id;
    if (c.kind === 'p') {
      const d1 = 1.4 + rnd() * .5, d2 = 2 + rnd() * .8;
      if (!USED.has(`#${id} .breath`)) T(`#${id} .breath`, 'translate(0,0)', 'translate(0,-5)', a + rnd() * .5, d1, 'sine.inOut', `,repeat:${Math.ceil((b - a) / d1)},yoyo:true`);
      T(`#${id} .hsw`, 'rotate(-2.5)', 'rotate(2.5)', a + rnd() * .6, d2, 'sine.inOut', `,repeat:${Math.ceil((b - a) / d2)},yoyo:true`);
      if (c.pony) T(`#${id} .pony`, 'rotate(-6)', 'rotate(7)', a, .7, 'sine.inOut', `,repeat:${Math.ceil((b - a) / .7)},yoyo:true`);
      if (!c.closed) for (let t = a + .5 + rnd() * 1.5; t < b - .3; t += 2.2 + rnd() * 1.8) blink(`#${id} .blink`, t);
    } else {
      if (!c.sil) {
        T(`#${id} .thov`, 'translate(0,0)', 'translate(0,-12)', a + rnd() * .4, .9, 'sine.inOut', `,repeat:${Math.ceil((b - a) / .9)},yoyo:true`);
        G(`#${id} .aura`, { opacity: .3 }, { opacity: .6, duration: 1.1, ease: 'sine.inOut', repeat: Math.ceil((b - a) / 1.1), yoyo: true }, a);
        for (let t = a + .6 + rnd(); t < b - .4; t += 2.2 + rnd() * 1.5) { T(`#${id} .tw`, 'scale(0) rotate(0)', 'scale(1.2) rotate(45)', t, .25, 'power2.out'); T(`#${id} .tw`, 'scale(1.2) rotate(45)', 'scale(0) rotate(90)', t + .3, .3, 'power2.in'); }
        if (!USED.has(`#${id} .pup`) && !c.closed) { let t = a + .8; for (const p of ['translate(-7,0)', 'translate(7,-3)', 'translate(0,0)', 'translate(-5,3)', 'translate(0,0)']) { if (t > b - .5) break; T(`#${id} .pup`, 'translate(0,0)', p, t, .2, 'power2.out'); t += 1.3 + rnd(); T(`#${id} .pup`, p, 'translate(0,0)', t, .2, 'power2.out'); t += .4; } }
      }
      if (!c.closed) for (let t = a + .7 + rnd() * 1.4; t < b - .3; t += 2 + rnd() * 1.6) blink(`#${id} .blink`, t);
    }
    idle++;
  }
}

const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=${SW}, height=${SH}" />
<!-- Gerado por scripts/smv_institucional.js — não editar à mão -->
<script src="assets/gsap.min.js"></script>
<style>
@font-face { font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }
@font-face { font-family: "Archivo"; src: url("assets/Archivo-VF.ttf") format("truetype"); font-weight: 100 900; font-stretch: 62% 125%; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: ${SW}px; height: ${SH}px; overflow: hidden; background: #000; }
.world { position: absolute; left: 0; top: 0; width: ${W}px; height: ${H}px; transform-origin: 0 0; }
#root { position: relative; width: 100%; height: 100%; color: #fff; }
.clip { position: absolute; inset: 0; }
.scene { overflow: hidden; background: #000; }
.shk, .cam, .L0, .L1, .L2 { position: absolute; inset: 0; }
.cam { transform-origin: 50% 50%; }
.L0.dof { filter: blur(2.2px); }
.L2 { filter: blur(5px); pointer-events: none; }
.L0 > svg, .L1 > svg, .L2 > svg { position: absolute; left: 0; top: 0; }
.title { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; text-align: center; }
.fino { font-family: "Outfit"; font-weight: 300; font-size: 64px; letter-spacing: .02em; text-shadow: 0 4px 24px rgba(0,0,0,.6); }
.grande { font-family: "Archivo"; font-weight: 900; font-stretch: 72%; font-size: 150px; line-height: .95; text-shadow: 0 6px 30px rgba(0,0,0,.55); }
.kt { white-space: nowrap; }
.kt .ch, .grande span { display: inline-block; }
.logo { display: block; }
.sign { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 6px; }
.signlbl { font-family: "Archivo"; font-weight: 800; font-stretch: 100%; font-size: 48px; letter-spacing: .34em; margin-right: -.34em; color: #fff; text-shadow: 0 0 18px rgba(255,140,26,.9), 0 0 40px rgba(255,58,31,.6); }
.sign2 { position: absolute; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.pill { position: absolute; padding: 12px 30px; border-radius: 40px; background: linear-gradient(90deg,#19b84a,#ff8c1a); font-family: "Outfit"; font-weight: 800; font-size: 42px; color: #fff; box-shadow: 0 8px 30px rgba(0,0,0,.35); }
.tag { position: absolute; padding: 10px 26px; border-radius: 30px; background: rgba(10,10,16,.85); border: 3px solid #ff8c1a; font-family: "Outfit"; font-weight: 700; font-size: 30px; letter-spacing: .12em; color: #fff; }
.flash { position: absolute; inset: 0; background: #fff; opacity: 0; pointer-events: none; }
.flashg { background: #fff; }
.wipe { overflow: hidden; pointer-events: none; }
.wipe i { position: absolute; top: ${V(-200, -300)}px; left: 0; width: ${V(1200, 1000)}px; height: ${V(1500, 2600)}px; }
#veu { position: absolute; left: 0; right: 0; bottom: 0; top: auto; height: ${V(300, 820)}px; pointer-events: none; background: linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,.62)); }
#grao { background-image: url("assets/grao.png"); background-size: 400px 400px; mix-blend-mode: overlay; opacity: .09; pointer-events: none; }
.cap { display: flex; align-items: flex-start; justify-content: center; padding-top: ${V(958, 1390)}px; }
.cap p { max-width: ${V(1500, 940)}px; text-align: center; font-family: "Outfit"; font-weight: 600; font-size: ${V(46, 56)}px; line-height: 1.16; text-wrap: balance; text-shadow: 0 3px 12px rgba(0,0,0,.8); }
.cap .w { display: inline-block; }
.cap .k { background: linear-gradient(90deg,#3fe06e,#d6f03a 35%,#ffa040 70%,#ff5a3f); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; filter: drop-shadow(0 3px 8px rgba(0,0,0,.8)); font-weight: 800; }
.brilho { position: absolute; left: 50%; top: 36%; width: 1100px; height: 1100px; margin: -550px 0 0 -550px; border-radius: 50%; background: radial-gradient(circle, rgba(255,140,26,.28), rgba(25,184,74,.12) 40%, rgba(0,0,0,0) 68%); }
.reflexo { position: absolute; top: 0; bottom: 0; left: 50%; width: 260px; margin-left: -130px; transform: skewX(-18deg); background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.16), rgba(255,255,255,0)); }
</style>
</head>
<body>
${defs()}
<div id="root" data-composition-id="main" data-start="0" data-duration="${DUR}" data-width="${SW}" data-height="${SH}" data-fps="30">
${body}${wipes}<div id="veu" class="clip" data-start="0" data-duration="${f(SHOTS[SHOTS.length - 1].a)}"></div>
${caps}<div id="grao" class="clip" data-start="0" data-duration="${DUR}"></div>
</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
${[...HIDE].map(h => `tl.set(${q(h)},{opacity:0},0);`).join('\n')}
${A.join('\n')}
tl.fromTo("#grao",{backgroundPosition:"0px 0px"},{backgroundPosition:"400px 400px",duration:${DUR},ease:"steps(${Math.round(DUR * 12)})",immediateRender:false},0);
tl.set({}, {}, ${DUR});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
`;
fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, 'index.html'), html);
console.log(`ok: ${path.join(OUT, 'index.html')} | ${SW}x${SH} | ${SHOTS.length} planos | ${ci} legendas | ${idle} personagens | ${A.length} animações | ${CUES.length} deixas de som | ${(html.length / 1024).toFixed(0)} KB`);

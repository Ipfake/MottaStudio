// Gera motion/smv_institucional/index.html: vídeo institucional animado da SMV360° (versão motion 2D, 9:16).
// Personagens, mascote e cenários em SVG; animação com GSAP (HyperFrames). Roteiro: contexto geral/smv_institucional_roteiro.md.
// Uso: node scripts/smv_institucional.js   (a partir da raiz do projeto)
// Tempos: estimados a ~150 palavras/min até a narração ser gravada. Ao receber a voz, ajustar SHOTS (início/fim de cada plano).
'use strict';
const fs = require('fs'), path = require('path');
const RAIZ = path.resolve(__dirname, '..');
const OUT = path.join(RAIZ, 'motion', 'smv_institucional');

// ---------- utilidades ----------
let SEED = 7;
function seed(n) { SEED = n; }
function rnd() { SEED |= 0; SEED = SEED + 0x6D2B79F5 | 0; let t = Math.imul(SEED ^ SEED >>> 15, 1 | SEED); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }
const f = n => Math.round(n * 100) / 100;
const q = s => JSON.stringify(s);
const P = { green: '#19b84a', lime: '#b5d31a', yellow: '#f4d01e', orange: '#ff8c1a', red: '#ff3a1f', teal: '#14a6bd', pink: '#ff4fa3', purple: '#9b5cff' };
const PAL = [P.green, P.lime, P.yellow, P.orange, P.red, P.teal, P.pink];

// ---------- linha do tempo (código JS emitido) ----------
const A = [];
const HIDE = new Set();
function T(sel, from, to, at, dur, ease = 'sine.inOut', extra = '') {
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
function blink(sel, at) { T(sel, 'scale(1,1)', 'scale(1,0.08)', at, 0.07, 'none'); T(sel, 'scale(1,0.08)', 'scale(1,1)', at + 0.09, 0.08, 'none'); }
function blinks(sel, a, b, every = 2.7) { for (let t = a + 0.9; t < b - 0.4; t += every) blink(sel, t); }
function cam(id, from, to, at, dur) { G(`#${id} .cam`, from, Object.assign({ duration: dur, ease: 'none' }, to), at); }
function walk(id, a, b, step = 0.32, amp = 16) {
  const n = Math.max(1, Math.round((b - a) / step) - 1);
  T(`#${id} .leg-l`, `rotate(${-amp})`, `rotate(${amp})`, a, step, 'sine.inOut', `,repeat:${n},yoyo:true`);
  T(`#${id} .leg-r`, `rotate(${amp})`, `rotate(${-amp})`, a, step, 'sine.inOut', `,repeat:${n},yoyo:true`);
  T(`#${id} .bob`, 'translate(0,0)', 'translate(0,-9)', a, step / 2, 'sine.inOut', `,repeat:${n * 2 + 1},yoyo:true`);
}

// ---------- definições SVG compartilhadas ----------
function defs() {
  return `<svg width="0" height="0" style="position:absolute"><defs>
<linearGradient id="gTri" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#19b84a"/><stop offset=".38" stop-color="#b5d31a"/><stop offset=".68" stop-color="#ff8c1a"/><stop offset="1" stop-color="#ff3a1f"/></linearGradient>
<linearGradient id="gShade" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".45"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<linearGradient id="gBody" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity=".12"/><stop offset=".55" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="gRain" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#19b84a"/><stop offset=".25" stop-color="#b5d31a"/><stop offset=".5" stop-color="#ff8c1a"/><stop offset=".75" stop-color="#ff3a1f"/><stop offset="1" stop-color="#14a6bd"/></linearGradient>
<linearGradient id="gRainU" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1080" y2="0"><stop offset="0" stop-color="#19b84a"/><stop offset=".3" stop-color="#b5d31a"/><stop offset=".55" stop-color="#ff8c1a"/><stop offset=".8" stop-color="#ff3a1f"/><stop offset="1" stop-color="#14a6bd"/></linearGradient>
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
<radialGradient id="gVig" cx=".5" cy=".5" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".78"/></radialGradient>
<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="glow2" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="18" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="blur30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>
</defs></svg>`;
}

// ---------- personagens ----------
// Pessoa estilizada, vista de frente; origem nos pés. Partes animáveis: .pos .bob .leg-l .leg-r .arm-l .arm-r .head .eyes .blink
function person(o) {
  const sk = o.skin || '#c99a74', hc = o.hairColor || '#2a1d17', top = o.topColor || '#1b1c22', pants = o.pants || '#1a1c24', shoes = o.shoes || '#f2f2f2';
  const sil = !!o.sil, back = sil || !!o.back;
  const S = c => sil ? '#0b0910' : c;
  const sit = o.pose === 'sit', hipY = sit ? -180 : -250, legLen = sit ? 170 : 238;
  const tt = hipY - 222, sh = tt + 26, hy = tt - 30;
  const ar = o.armRot || [8, -8];
  const leg = (cls, x) => `<g transform="translate(${x},${hipY})"><g class="${cls}" transform="rotate(0)"><rect x="-24" y="-6" width="48" height="${legLen}" rx="24" fill="${S(pants)}"/><ellipse cx="0" cy="${legLen - 4}" rx="34" ry="17" fill="${S(shoes)}"/></g></g>`;
  const armIn = o.top === 'hoodie'
    ? `<rect x="-21" y="-12" width="42" height="215" rx="21" fill="${S(top)}"/>`
    : `<rect x="-21" y="-12" width="42" height="105" rx="21" fill="${S(top)}"/><rect x="-16" y="80" width="32" height="125" rx="16" fill="${S(sk)}"/>`;
  const arm = (cls, x, r) => `<g transform="translate(${x},${sh})"><g class="${cls}" transform="rotate(${r})">${armIn}<circle cx="0" cy="210" r="21" fill="${S(sk)}"/></g></g>`;
  let det = '';
  if (!sil) {
    if (o.top === 'polo') det = `<path d="M-30,${tt + 4} L0,${tt + 46} L30,${tt + 4}" fill="none" stroke="#fff" stroke-opacity=".28" stroke-width="7" stroke-linejoin="round"/><path d="M38,${tt + 74} l20,-34 l20,34 z" fill="url(#gTri)"/>`;
    else if (o.top === 'hoodie') det = `<path d="M-62,${tt + 8} Q0,${tt + 74} 62,${tt + 8}" fill="none" stroke="#000" stroke-opacity=".18" stroke-width="20" stroke-linecap="round"/><rect x="-60" y="${tt + 130}" width="120" height="62" rx="20" fill="#000" fill-opacity=".14"/><path d="M-16,${tt + 40} v52 M16,${tt + 40} v52" stroke="#eee" stroke-width="5" stroke-linecap="round"/>`;
    else det = `<path d="M-30,${tt + 2} Q0,${tt + 32} 30,${tt + 2}" stroke="#000" stroke-opacity=".22" stroke-width="7" fill="none"/>`;
    if (o.badge) det += `<path d="M-30,${tt + 6} L-4,${tt + 104} L22,${tt + 6}" fill="none" stroke="${P.teal}" stroke-width="5"/><rect x="-20" y="${tt + 100}" width="32" height="40" rx="5" fill="#f4f4f4"/>`;
  }
  // cabelo (coordenadas locais da cabeça: centro 0,-72)
  let hairB = '', hairF = '';
  const hs = o.hair || 'short';
  if (hs === 'curlyPony') {
    hairB = [[52, -150, 28], [80, -128, 26], [96, -98, 24], [100, -68, 22], [94, -42, 18]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${S(hc)}"/>`).join('');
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
  let face = '';
  if (!back) {
    const fc = o.face || 'smile';
    const eyes = fc === 'closed'
      ? `<path d="M-34,-2 Q-25,7 -16,-2 M16,-2 Q25,7 34,-2" stroke="#1d1410" stroke-width="5" fill="none" stroke-linecap="round"/>`
      : `<ellipse cx="-25" cy="0" rx="8.5" ry="11" fill="#1d1410"/><ellipse cx="25" cy="0" rx="8.5" ry="11" fill="#1d1410"/><circle cx="-22" cy="-4" r="3" fill="#fff"/><circle cx="28" cy="-4" r="3" fill="#fff"/>`;
    const browY = fc === 'shy' || fc === 'wow' ? -110 : -104;
    const mouth = {
      smile: `<path d="M-20,-38 Q0,-20 20,-38" stroke="#6b2a1c" stroke-width="5.5" fill="none" stroke-linecap="round"/>`,
      big: `<path d="M-26,-42 Q0,-6 26,-42 Z" fill="#6b2a1c"/><path d="M-20,-41 L20,-41 L17,-34 L-17,-34 Z" fill="#fff"/>`,
      wow: `<ellipse cx="0" cy="-32" rx="10" ry="13" fill="#5a2016"/>`,
      shy: `<path d="M-12,-36 Q0,-27 12,-36" stroke="#6b2a1c" stroke-width="5" fill="none" stroke-linecap="round"/>`,
      closed: `<path d="M-16,-38 Q0,-26 16,-38" stroke="#6b2a1c" stroke-width="5" fill="none" stroke-linecap="round"/>`,
    }[fc] || '';
    face = `<g transform="translate(0,-76)"><g class="eyes" transform="translate(0,0)"><g class="blink" transform="scale(1,1)">${eyes}</g></g></g>
<path d="M-38,${browY} Q-25,${browY - 8} -12,${browY + 1} M12,${browY + 1} Q25,${browY - 8} 38,${browY}" stroke="${hc}" stroke-width="6" fill="none" stroke-linecap="round"/>
<ellipse cx="-44" cy="-50" rx="13" ry="7" fill="#ff6a6a" opacity=".28"/><ellipse cx="44" cy="-50" rx="13" ry="7" fill="#ff6a6a" opacity=".28"/>${mouth}`;
  }
  const head = `<g transform="translate(0,${hy})"><g class="head" transform="rotate(0)">${hairB}
<ellipse cx="-70" cy="-66" rx="14" ry="18" fill="${S(sk)}"/><ellipse cx="70" cy="-66" rx="14" ry="18" fill="${S(sk)}"/>
<ellipse cx="0" cy="-72" rx="70" ry="76" fill="${S(sk)}"/>${sil ? '' : '<ellipse cx="20" cy="-62" rx="52" ry="64" fill="#000" fill-opacity=".06"/>'}${face}${hairF}</g></g>`;
  return `<g id="${o.id}" transform="translate(${o.x},${o.y}) scale(${o.s || 1})"><ellipse cx="0" cy="4" rx="96" ry="18" fill="#000" opacity="${sil ? 0 : .28}"/>
<g class="pos" transform="${o.pos || 'translate(0,0)'}"><g class="bob" transform="translate(0,0)">
${leg('leg-l', -30)}${leg('leg-r', 30)}
<rect x="-19" y="${tt - 40}" width="38" height="52" rx="12" fill="${S(sk)}"/>
<rect x="-88" y="${tt}" width="176" height="232" rx="58" fill="${S(top)}"/>${sil ? '' : `<rect x="-88" y="${tt}" width="176" height="232" rx="58" fill="url(#gBody)"/>`}${det}
${head}${arm('arm-l', -84, ar[0])}${arm('arm-r', 84, ar[1])}
</g></g></g>`;
}

// Mascote "Tri" (nome provisório): triângulo com as cores do símbolo. Origem nos pés. Partes: .pos .bob .tarm-l .tarm-r .blink .pup
function tri(o) {
  const sil = !!o.sil, closed = !!o.closed;
  const body = 'M-20,-238 Q0,-266 20,-238 L126,-66 Q142,-38 110,-38 L-110,-38 Q-142,-38 -126,-66 Z';
  const eyes = closed
    ? `<path d="M-50,-2 Q-32,12 -14,-2 M14,-2 Q32,12 50,-2" stroke="#14161c" stroke-width="7" fill="none" stroke-linecap="round"/>`
    : `<ellipse cx="-32" cy="0" rx="25" ry="30" fill="#fff"/><ellipse cx="32" cy="0" rx="25" ry="30" fill="#fff"/><g class="pup" transform="translate(0,0)"><circle cx="-29" cy="5" r="14" fill="#14161c"/><circle cx="35" cy="5" r="14" fill="#14161c"/><circle cx="-24" cy="-1" r="5" fill="#fff"/><circle cx="40" cy="-1" r="5" fill="#fff"/></g>`;
  const inner = sil
    ? `<path d="${body}" fill="#0b0910" stroke="url(#gTri)" stroke-width="7" filter="url(#glow)" class="tglow"/>`
    : `<path d="${body}" fill="url(#gTri)"/><path d="M0,-196 L88,-70 L-88,-70 Z" fill="none" stroke="#0b0f14" stroke-opacity=".2" stroke-width="13" stroke-linejoin="round"/>
<path d="M30,-150 L74,-80" stroke="#14a6bd" stroke-width="13" stroke-linecap="round"/><path d="${body}" fill="url(#gShade)"/>
<g transform="translate(0,-128)"><g class="eyes" transform="translate(0,0)"><g class="blink" transform="scale(1,1)">${eyes}</g></g></g>
<path d="M-14,-80 Q0,-66 14,-80" stroke="#3a1208" stroke-width="5" fill="none" stroke-linecap="round"/>
<ellipse cx="-58" cy="-86" rx="12" ry="7" fill="#ff3a6a" opacity=".35"/><ellipse cx="58" cy="-86" rx="12" ry="7" fill="#ff3a6a" opacity=".35"/>`;
  const armC = sil ? ['#0b0910', '#0b0910'] : ['#b5d31a', '#ff6a1f'];
  const ar = o.armRot || [40, -40];
  return `<g id="${o.id}" transform="translate(${o.x},${o.y}) scale(${o.s || 1})"><ellipse cx="0" cy="2" rx="110" ry="16" fill="#000" opacity="${sil ? 0 : .32}"/>
<g class="pos" transform="${o.pos || 'translate(0,0)'}"><g class="bob" transform="translate(0,0)">
<g transform="translate(-44,-44)"><g class="tleg-l" transform="rotate(0)"><rect x="-13" y="0" width="26" height="44" rx="13" fill="${sil ? '#0b0910' : '#2a3240'}"/><ellipse cx="-4" cy="42" rx="22" ry="11" fill="${sil ? '#0b0910' : '#1b212b'}"/></g></g>
<g transform="translate(44,-44)"><g class="tleg-r" transform="rotate(0)"><rect x="-13" y="0" width="26" height="44" rx="13" fill="${sil ? '#0b0910' : '#2a3240'}"/><ellipse cx="4" cy="42" rx="22" ry="11" fill="${sil ? '#0b0910' : '#1b212b'}"/></g></g>
<g transform="translate(-92,-104)"><g class="tarm-l" transform="rotate(${ar[0]})"><rect x="-10" y="-4" width="20" height="62" rx="10" fill="${armC[0]}"/><circle cx="0" cy="60" r="13" fill="${armC[0]}"/></g></g>
<g transform="translate(92,-104)"><g class="tarm-r" transform="rotate(${ar[1]})"><rect x="-10" y="-4" width="20" height="62" rx="10" fill="${armC[1]}"/><circle cx="0" cy="60" r="13" fill="${armC[1]}"/></g></g>
${inner}</g></g></g>`;
}

// Elenco fixo (fichas em smv_institucional_prompts.md)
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

// ---------- cenários ----------
const vig = `<rect width="1080" height="1920" fill="url(#gVig)"/>`;
function bgGym(o = {}) {
  let s = `<polygon points="0,0 1080,0 1080,420 700,760 380,760 0,420" fill="url(#gCeil)"/>
<polygon points="0,420 380,760 380,1000 0,1460" fill="url(#gWallL)"/><polygon points="1080,420 700,760 700,1000 1080,1460" fill="url(#gWallR)"/>
<rect x="380" y="760" width="320" height="240" fill="#e4dbe6"/><rect x="470" y="815" width="140" height="88" fill="#fff8e6" opacity=".85"/>
<polygon points="0,1460 380,1000 700,1000 1080,1460 1080,1920 0,1920" fill="url(#gWood)"/>`;
  for (let i = -7; i <= 7; i++) s += `<line x1="${540 + i * 22}" y1="1000" x2="${540 + i * 250}" y2="1920" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`;
  s += `<ellipse cx="540" cy="1250" rx="330" ry="110" fill="#fff4dc" opacity=".14" filter="url(#blur30)"/>`;
  const leds = [[260, 110, 820, 110, 880, 260, 200, 260, 14], [330, 330, 750, 330, 790, 430, 290, 430, 10], [392, 500, 688, 500, 708, 562, 372, 562, 7], [432, 618, 648, 618, 662, 656, 418, 656, 5]];
  s += `<g class="led" filter="url(#glow)">` + leds.map(l => `<polygon points="${l[0]},${l[1]} ${l[2]},${l[3]} ${l[4]},${l[5]} ${l[6]},${l[7]}" fill="none" stroke="#fff4dc" stroke-width="${l[8]}"/>`).join('') + `</g>`;
  const cc = [P.orange, P.yellow, P.red, P.pink, P.purple];
  s += `<g class="chev" filter="url(#glow)">` + cc.map((c, i) => { const x = 50 + i * 58, z = 62 - i * 7, y = 930 - i * 12; return `<polyline points="${x - z * .5},${y - z} ${x + z * .5},${y} ${x - z * .5},${y + z}" fill="none" stroke="${c}" stroke-width="${12 - i}" stroke-linecap="round" stroke-linejoin="round"/>`; }).join('') + `</g>`;
  s += `<g class="mural" fill="none" stroke="${P.teal}" stroke-linejoin="round"><polygon points="1050,560 770,900 1050,1250" stroke-width="30"/><polygon points="1000,680 845,900 1000,1120" stroke-width="16"/></g>`;
  // máquinas douradas (esquerda) e esteiras (direita)
  s += `<g><rect x="18" y="1040" width="92" height="430" rx="10" fill="#c8962e"/><rect x="30" y="1060" width="20" height="390" fill="#7a5a18"/>
<rect x="150" y="1060" width="72" height="310" rx="8" fill="#c8962e"/><rect x="252" y="1056" width="52" height="220" rx="6" fill="#b9892a"/><rect x="322" y="1030" width="36" height="150" rx="5" fill="#a87c26"/></g>
<g><polygon points="1080,1480 900,1250 860,1250 1010,1480" fill="#16181e"/><rect x="900" y="1150" width="110" height="64" rx="8" fill="${P.teal}" opacity=".9"/>
<polygon points="860,1220 770,1110 744,1110 820,1220" fill="#16181e"/><rect x="768" y="1052" width="62" height="38" rx="5" fill="${P.teal}" opacity=".85"/>
<polygon points="752,1090 708,1040 694,1040 730,1090" fill="#16181e"/></g>`;
  if (o.dawn) s += `<polygon points="1080,420 1080,900 300,1920 0,1920 0,1700" fill="#ffcf80" opacity=".18"/><rect width="1080" height="1920" fill="#ff9a4a" opacity=".12"/>`;
  if (o.dim) s += `<rect width="1080" height="1920" fill="#06040a" opacity="${o.dim}"/>`;
  return s + vig;
}
function bgStudio() {
  seed(31);
  let s = `<rect width="1080" height="540" fill="#0f0d10"/><rect x="0" y="520" width="1080" height="700" fill="#c4874a"/>`;
  for (let i = 0; i < 160; i++) s += `<rect x="${f(rnd() * 1080)}" y="${f(540 + rnd() * 660)}" width="${f(14 + rnd() * 30)}" height="${f(6 + rnd() * 12)}" rx="3" fill="${rnd() > .5 ? '#a86a33' : '#dba468'}" opacity=".5" transform="rotate(${f(rnd() * 60 - 30)})" transform-origin="center"/>`;
  for (let x = 180; x < 1080; x += 180) s += `<line x1="${x}" y1="540" x2="${x}" y2="1220" stroke="#8a5a2c" stroke-opacity=".55" stroke-width="4"/>`;
  s += `<rect x="0" y="508" width="1080" height="40" fill="#1c2430"/><rect x="150" y="650" width="780" height="420" fill="#2a2430" opacity=".5" stroke="#1a1418" stroke-width="10"/>
<polygon points="300,650 380,650 220,1070 150,1070" fill="#fff" opacity=".06"/>
<g class="led" filter="url(#glow)"><polygon points="300,230 780,230 860,400 220,400" fill="none" stroke="#fff4dc" stroke-width="12"/></g>
<polygon points="0,1220 1080,1220 1080,1920 0,1920" fill="url(#gWood)"/>`;
  for (let i = -8; i <= 8; i++) s += `<line x1="${540 + i * 70}" y1="1220" x2="${540 + i * 170}" y2="1920" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`;
  s += `<g class="mood"><circle cx="90" cy="720" r="170" fill="${P.green}" opacity=".35" filter="url(#blur30)"/><circle cx="990" cy="760" r="190" fill="${P.pink}" opacity=".32" filter="url(#blur30)"/><circle cx="540" cy="600" r="200" fill="${P.orange}" opacity=".22" filter="url(#blur30)"/></g>`;
  return s + vig;
}
function bgFree() {
  let s = `<rect width="1080" height="520" fill="#100e12"/><rect x="0" y="500" width="1080" height="640" fill="#c4561f"/>`;
  for (let x = 0; x < 1080; x += 26) s += `<rect x="${x}" y="500" width="9" height="640" fill="#8f3a12" opacity=".5"/>`;
  s += `<g class="led" filter="url(#glow)"><polygon points="200,160 880,160 940,330 140,330" fill="none" stroke="#fff4dc" stroke-width="13"/><polygon points="330,390 750,390 780,460 300,460" fill="none" stroke="#fff4dc" stroke-width="8"/></g>
<polygon points="0,1140 1080,1140 1080,1920 0,1920" fill="#2a2c31"/>`;
  for (let i = -8; i <= 8; i++) s += `<line x1="${540 + i * 75}" y1="1140" x2="${540 + i * 190}" y2="1920" stroke="#16171a" stroke-width="4"/>`;
  for (let y of [1210, 1300, 1420, 1580, 1780]) s += `<line x1="0" y1="${y}" x2="1080" y2="${y}" stroke="#16171a" stroke-width="4"/>`;
  s += `<g stroke="#e2203a" stroke-width="18" fill="none" stroke-linecap="round"><path d="M40,1160 L120,700 L200,1160 M70,980 L170,980"/><path d="M880,1160 L960,720 L1040,1160 M910,990 L1010,990"/></g>
<circle cx="70" cy="980" r="58" fill="#111"/><circle cx="70" cy="980" r="20" fill="#333"/><circle cx="1010" cy="990" r="58" fill="#111"/><circle cx="1010" cy="990" r="20" fill="#333"/>`;
  return s + vig;
}
function bgNight(o = {}) {
  seed(o.seed || 11);
  let s = `<rect width="1080" height="1920" fill="url(#${o.sky || 'gNight'})"/>`;
  if (!o.noMoon) s += `<circle cx="880" cy="250" r="58" fill="#f6efd8" filter="url(#glow)"/>`;
  for (let i = 0; i < 70; i++) s += `<circle cx="${f(rnd() * 1080)}" cy="${f(rnd() * 760)}" r="${f(1 + rnd() * 2.4)}" fill="#fff" opacity="${f(.3 + rnd() * .6)}"/>`;
  let x = -20;
  while (x < 1080) { const w = 90 + rnd() * 140, h = 260 + rnd() * 380, y = 1350 - h; s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h + 200)}" fill="#120f26"/>`; for (let k = 0; k < 6; k++) s += `<rect x="${f(x + 14 + rnd() * (w - 40))}" y="${f(y + 20 + rnd() * (h - 60))}" width="14" height="18" fill="#ffcf7a" opacity="${f(.3 + rnd() * .5)}"/>`; x += w + 8; }
  s += `<rect x="0" y="1500" width="1080" height="420" fill="#0d0b18"/><rect x="0" y="1500" width="1080" height="10" fill="#2a2440"/>
<g class="trails" transform="translate(0,0)"><rect x="-1200" y="1700" width="900" height="6" rx="3" fill="#ff3a3a" opacity=".7" filter="url(#glow)"/><rect x="200" y="1720" width="700" height="5" rx="3" fill="#fff6d8" opacity=".7" filter="url(#glow)"/><rect x="1300" y="1690" width="800" height="6" rx="3" fill="#ff3a3a" opacity=".6" filter="url(#glow)"/></g>`;
  return s;
}
// Fachada com vitrine: camadas .off (apagada) e .on (acesa)
function facade(id, x, y, w, h) {
  const gx = x + 40, gy = y + 250, gw = w - 80, gh = h - 330;
  let inner = `<g filter="url(#glow)">`;
  for (let i = 0; i < 3; i++) inner += `<line x1="${gx + 40}" y1="${gy + 30 + i * 34}" x2="${gx + gw - 40}" y2="${gy + 30 + i * 34}" stroke="#fff6e0" stroke-width="6"/>`;
  const cc = [P.orange, P.yellow, P.pink, P.purple];
  cc.forEach((c, i) => { const cx = gx + 60 + i * 50, cy = gy + gh * .55; inner += `<polyline points="${cx - 15},${cy - 30} ${cx + 15},${cy} ${cx - 15},${cy + 30}" fill="none" stroke="${c}" stroke-width="9" stroke-linecap="round"/>`; });
  inner += `</g>`;
  for (let i = 0; i < 4; i++) { const px = gx + gw * .45 + i * gw * .13; inner += `<g class="ppl"><circle cx="${px}" cy="${gy + gh - 150}" r="22" fill="#2a1630"/><rect x="${px - 26}" y="${gy + gh - 125}" width="52" height="125" rx="22" fill="#2a1630"/></g>`; }
  let mull = '';
  for (let i = 1; i < 6; i++) mull += `<line x1="${gx + gw * i / 6}" y1="${gy}" x2="${gx + gw * i / 6}" y2="${gy + gh}" stroke="#0c0b12" stroke-width="6"/>`;
  return `<g id="${id}"><rect x="${x}" y="${y}" width="${w}" height="${h}" fill="#1d1a2b"/><rect x="${x - 10}" y="${y - 14}" width="${w + 20}" height="22" fill="#2a2640"/>
<rect x="${x + 40}" y="${y + 40}" width="${w - 80}" height="170" rx="10" fill="#0b0a10" stroke="#2b2838" stroke-width="4"/>
<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="#151a2c"/>
<g class="on"><rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="url(#gGlass)" opacity=".9"/>${inner}</g>${mull}
<rect x="${gx}" y="${gy}" width="${gw}" height="${gh}" fill="none" stroke="#0c0b12" stroke-width="10"/></g>`;
}

// ---------- logo (recorte das imagens enviadas; fundo preto some com mix-blend-mode: screen) ----------
// PNGs gerados com FFmpeg a partir das imagens enviadas (preto vira transparente): ver smv_institucional_roteiro.md
const logo = (src, w) => `<img class="logo" src="assets/${src}" style="width:${f(w)}px">`;
const nomeBranco = w => logo('nome_branco.png', w);
const simboloCor = w => logo('simbolo_cor.png', w);
const nomeSloganCor = w => logo('nome_slogan_cor.png', w);

// ---------- planos ----------
// Legenda: *palavra* = destaque em degradê. Sem legenda no plano final (assinatura).
const SHOTS = [
  { id: 's1', a: 0, b: 9.6, caps: ['Toda grande história começa', 'com uma pergunta simples:', 'e se uma academia fosse feita', 'para *cuidar* de *pessoas*?'], capEnd: 7.0 },
  { id: 's2a', a: 9.6, b: 14.6, caps: ['Foi assim que a SMV nasceu.', 'Com um ideal:', '*cuidar de pessoas*.'] },
  { id: 's2b', a: 14.6, b: 21.0, caps: ['Porque a gente sempre soube', 'que academia…'], capEnd: 16.2 },
  { id: 's2c', a: 21.0, b: 25.2, caps: ['É a experiência que o cliente vive', 'desde o *primeiro dia* da jornada dele,'] },
  { id: 's2d', a: 25.2, b: 29.2, caps: ['e em cada passo do caminho', 'ao nosso lado.'] },
  { id: 's2e', a: 29.2, b: 36.2, caps: ['Aqui, a gente quis gerar *conforto*.', 'Quis gerar uma *fuga* da rotina', 'e das circunstâncias do dia a dia.'] },
  { id: 's2f', a: 36.2, b: 43.6, caps: ['Um lugar onde a pessoa chega', 'e *respira*.', 'Esse sempre foi o projeto da SMV.'] },
  { id: 's3a', a: 43.6, b: 49.6, caps: ['Durante esses anos, ficamos conhecidos', 'como Academia SMV360° Coroados,', 'pelo lugar onde estamos.'] },
  { id: 's3b', a: 49.6, b: 57.0, caps: ['Mas, com tudo o que construímos', 'e com tudo o que vivemos', 'na história das pessoas,', 'a gente entendeu uma coisa:'] },
  { id: 's3c', a: 57.0, b: 61.0, caps: ['a SMV precisa passar', 'para um *novo tempo*.'] },
  { id: 's3d', a: 61.0, b: 68.6, caps: ['Hoje, um *novo ciclo* começa.', 'Deixamos de ser SMV360° Coroados', 'e nos tornamos *SMV360° Experience*.'] },
  { id: 's3e', a: 68.6, b: 72.6, caps: ['Porque a *experiência* de cada cliente', 'é a nossa maior satisfação.'] },
  { id: 's3f', a: 72.6, b: 82.6, caps: ['E junto com ela vem a *Sala Experience*:', 'o espaço onde a gente convida as pessoas', 'a participar das nossas coletivas', 'e viver algo *em grupo*.'] },
  { id: 's4a', a: 82.6, b: 85.2, caps: ['Mas essa história', 'não termina aqui.'] },
  { id: 's4b', a: 85.2, b: 94.6, caps: ['Sem deixar de lado o que acreditamos', 'e a nossa forma de trabalhar,', 'nós entendemos que precisamos *ir além*.', 'Porque o que a gente acredita e faz', 'precisa alcançar *mais pessoas*.'] },
  { id: 's4c', a: 94.6, b: 101.6, caps: ['Por isso, hoje anunciamos', 'a nossa nova unidade:', '*SMV360° Open*.'] },
  { id: 's5', a: 101.6, b: 118.0, caps: ['A Open nasce com um *conceito aberto*:', 'uma academia ampla, com espaços integrados,', 'onde tudo se conecta.', 'Sala de pilates, musculação e coletivas', 'no *mesmo ambiente*.', 'E a música que toca nas aulas coletivas', 'também toca na musculação,', 'para o ambiente ser *um só*.'] },
  { id: 's5d', a: 118.0, b: 127.6, caps: ['Um lugar aberto,', 'mas sempre *conectado*.', 'Porque, independentemente de qualquer coisa,', 'nós entendemos que *conexão*', 'é o que nos torna SMV360°.'] },
  { id: 's6a', a: 127.6, b: 130.2, caps: ['O *novo ciclo*', 'está prestes a começar.'] },
  { id: 's6b', a: 130.2, b: 140.2, caps: ['E cada pessoa que conhece a SMV', 'e faz parte da nossa história,', 'dos colaboradores aos nossos alunos,', 'merece e *pertence*', 'ao que está para acontecer.'] },
  { id: 's6c', a: 140.2, b: 147.6, caps: ['Um novo conceito de academia:', '*SMV360° Open*.', 'E a continuidade de tudo', 'em que a gente acredita:', '*SMV360° Experience*.'] },
  { id: 's6d', a: 147.6, b: 157.0, caps: [] },
];
const DUR = 157.0;
// tempos de cada bloco de legenda (proporcionais ao número de letras)
const CT = {};
for (const s of SHOTS) {
  const a = s.a + 0.15, b = (s.capEnd || s.b) - 0.15, tot = s.caps.reduce((n, c) => n + c.length + 6, 0);
  let t = a; CT[s.id] = s.caps.map(c => { const d = (b - a) * (c.length + 6) / tot; const r = [t, t + d]; t += d; return r; });
}
const ct = (id, i) => CT[id][i][0];

// ---------- cenas ----------
const SC = {};

SC.s1 = s => {
  seed(3);
  let dust = '';
  for (let i = 0; i < 40; i++) dust += `<circle cx="${f(330 + rnd() * 420)}" cy="${f(1000 + rnd() * 880)}" r="${f(1.5 + rnd() * 3)}" fill="#ffe7c0" opacity="${f(.3 + rnd() * .6)}"/>`;
  const svg = `<rect width="1080" height="1920" fill="#050406"/>
<g id="s1-in"><rect x="340" y="520" width="400" height="860" fill="#ffd29a"/><rect x="340" y="520" width="400" height="860" fill="url(#gWarm)"/>
<g filter="url(#glow)"><polygon points="380,600 700,600 720,660 360,660" fill="none" stroke="#fff6e0" stroke-width="7"/><polyline points="420,900 450,930 420,960" stroke="${P.orange}" stroke-width="9" fill="none"/><polyline points="460,900 490,930 460,960" stroke="${P.pink}" stroke-width="9" fill="none"/></g>
<polygon points="340,1380 740,1380 740,1180 340,1180" fill="#e0a06a" opacity=".5"/></g>
${aluno({ id: 's1-al', x: 540, y: 1380, s: .9, sil: true })}
${tri({ id: 's1-tr', x: 900, y: 1380, s: .85 })}
<rect x="740" y="400" width="340" height="1520" fill="#050406"/><rect x="0" y="400" width="340" height="1520" fill="#050406"/><rect x="340" y="400" width="400" height="120" fill="#050406"/>
<rect id="s1-leaf" x="340" y="520" width="400" height="860" fill="#17131a"/>
<rect x="330" y="510" width="420" height="880" fill="none" stroke="#231c27" stroke-width="20"/>
<polygon id="s1-beam" class="h" points="340,1390 740,1390 1080,1920 0,1920" fill="#ffcf8a" opacity="0"/>
<g id="s1-dust">${dust}</g>${vig}`;
  const html = `<div class="title" id="s1-t1" style="top:250px"><p class="fino">Não de corpos.</p></div><div class="title" id="s1-t2" style="top:360px"><p class="grande grad">De pessoas.</p></div>`;
  // porta abre
  AT('#s1-leaf', 'width', '400', '60', 0.8, 3.2, 'power2.inOut');
  O('#s1-beam', 0, .35, 1.2, 2.6);
  G('#s1-dust', { y: 0, opacity: 0 }, { y: -140, opacity: 1, duration: 9, ease: 'none' }, 0.6);
  // aluno caminha até a porta (silhueta), mascote espia
  T('#s1-al .pos', 'translate(0,0)', 'translate(0,0)', 0, 0.1);
  G('#s1-al', { opacity: 0 }, { opacity: 1, duration: 0.8 }, 4.0);
  T('#s1-tr .pos', 'translate(0,0)', 'translate(-150,0)', 5.6, 0.7, 'back.out(1.6)');
  blink('#s1-tr .blink', 6.6); blink('#s1-tr .blink', 8.6);
  T('#s1-tr .pup', 'translate(0,0)', 'translate(-8,2)', 6.9, 0.3);
  G('#s1-t1', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: 0.5, ease: 'power2.out' }, 7.05);
  G('#s1-t2', { opacity: 0, scale: 1.25, filter: 'blur(14px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: 0.5, ease: 'power3.out' }, 8.0);
  cam(s.id, { scale: 1 }, { scale: 1.12 }, 0, 9.6);
  return { svg, html };
};

SC.s2a = s => {
  const svg = `<rect width="1080" height="1920" fill="#3a2a1e"/><rect width="1080" height="1250" fill="url(#gSepia)"/>
<rect x="0" y="1250" width="1080" height="670" fill="#6e4426"/>
<g filter="url(#glow)" class="chev"><polyline points="760,480 800,520 760,560" stroke="${P.orange}" stroke-width="12" fill="none" stroke-linecap="round"/><polyline points="810,480 850,520 810,560" stroke="${P.yellow}" stroke-width="12" fill="none" stroke-linecap="round"/></g>
<rect x="160" y="420" width="200" height="150" rx="6" fill="#f3e6d0" stroke="#7a5a3a" stroke-width="10"/><path d="M215,545 l45,-80 l45,80 z" fill="url(#gTri)" opacity=".75"/>
${coach({ id: 's2a-co', x: 540, y: 1440, s: 1, face: 'smile' })}
<rect x="140" y="1180" width="800" height="340" rx="22" fill="#7a4a28"/><rect x="120" y="1150" width="840" height="46" rx="12" fill="#9c6438"/>
<line x1="140" y1="1300" x2="940" y2="1300" stroke="#5a341a" stroke-width="6"/>
<g id="s2a-pl"><rect x="280" y="1080" width="90" height="74" rx="10" fill="#c46a3a"/><ellipse cx="300" cy="1060" rx="30" ry="56" fill="#5d8a3a" transform="rotate(-25 300 1060)"/><ellipse cx="350" cy="1050" rx="28" ry="60" fill="#6f9e45" transform="rotate(20 350 1050)"/><ellipse cx="325" cy="1030" rx="24" ry="58" fill="#4e7a30"/></g>
${tri({ id: 's2a-tr', x: 800, y: 1156, s: .7, pos: 'translate(0,800)' })}
<rect width="1080" height="1920" fill="#704214" opacity=".16" style="mix-blend-mode:multiply"/>${vig}`;
  T('#s2a-co .arm-r', 'rotate(-8)', 'rotate(-55)', 9.9, 0.6, 'power2.out');
  T('#s2a-co .arm-r', 'rotate(-55)', 'rotate(-8)', 11.2, 0.6);
  blinks('#s2a-co .blink', s.a, s.b);
  T('#s2a-tr .pos', 'translate(0,800)', 'translate(0,0)', 11.6, 0.55, 'back.out(1.4)');
  T('#s2a-tr .tarm-r', 'rotate(-40)', 'rotate(-150)', 12.3, 0.3, 'power2.out', ',repeat:3,yoyo:true');
  T('#s2a-co .head', 'rotate(0)', 'rotate(8)', 12.2, 0.5);
  G(`#${s.id} .cam`, { x: 30 }, { x: -30, duration: 5, ease: 'none' }, s.a);
  return { svg };
};

SC.s2b = s => {
  const svg = `<rect width="1080" height="1920" fill="#0c0a10"/>
<g opacity=".12" stroke="#fff4dc" stroke-width="6" fill="none"><polygon points="260,110 820,110 880,260 200,260"/><polygon points="330,330 750,330 790,430 290,430"/></g>
<g id="s2b-tri" filter="url(#glow)"><path id="s2b-line" d="M540,540 L880,1130 L200,1130 Z" fill="none" stroke="url(#gTri)" stroke-width="12" stroke-linejoin="round" stroke-dasharray="2100" stroke-dashoffset="2100"/>
<circle cx="540" cy="540" r="22" fill="${P.green}" class="h"/><circle cx="880" cy="1130" r="22" fill="${P.red}" class="h"/><circle cx="200" cy="1130" r="22" fill="${P.orange}" class="h"/></g>
${tri({ id: 's2b-tr', x: 540, y: 1420, s: .8, pos: 'translate(0,1000)' })}${vig}`;
  const html = `<div class="title" id="s2b-w1" style="top:560px"><p class="fino">não é só</p><p class="grande">ESTÉTICA</p></div>
<div class="title" id="s2b-w2" style="top:930px"><p class="fino">nem só</p><p class="grande" style="font-size:150px">MUSCULAÇÃO</p></div>
<div class="title" id="s2b-w3" style="top:760px"><p class="fino">é</p><p class="grande grad" style="font-size:190px">CONEXÃO.</p></div>`;
  G('#s2b-w1', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: 'power3.out' }, 16.3);
  G('#s2b-w2', { opacity: 0, y: 40 }, { opacity: 1, y: 0, duration: 0.45, ease: 'power3.out' }, 17.7);
  G('#s2b-w1', { opacity: 1 }, { opacity: 0.0, y: -120, filter: 'blur(10px)', duration: 0.5 }, 19.2);
  G('#s2b-w2', { opacity: 1 }, { opacity: 0.0, y: 120, filter: 'blur(10px)', duration: 0.5 }, 19.2);
  G('#s2b-w3', { opacity: 0, scale: 1.3, filter: 'blur(16px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: 0.5, ease: 'power3.out' }, 19.45);
  AT('#s2b-line', 'stroke-dashoffset', '2100', '0', 19.3, 1.1);
  O('#s2b-tri circle', 0, 1, 19.5, 0.3);
  T('#s2b-tr .pos', 'translate(0,1000)', 'translate(0,0)', 19.6, 0.5, 'back.out(1.5)');
  T('#s2b-tr .bob', 'translate(0,0)', 'translate(0,-60)', 20.2, 0.22, 'power2.out', ',repeat:1,yoyo:true');
  G(`#${s.id} .cam`, { scale: 1.05 }, { scale: 1, duration: 6.4, ease: 'none' }, s.a);
  return { svg, html };
};

SC.s2c = s => {
  const svg = `${bgGym()}
${coach({ id: 's2c-co', x: 360, y: 1520, s: 1, face: 'big' })}
${aluno({ id: 's2c-al', x: 740, y: 1520, s: 1, face: 'shy', pos: 'translate(520,0)' })}
${tri({ id: 's2c-tr', x: 550, y: 1545, s: .5 })}`;
  const html = `<div class="pill" id="s2c-pill" style="left:640px;top:520px">1º dia</div>`;
  walk('s2c-al', 21.0, 22.4);
  T('#s2c-al .pos', 'translate(520,0)', 'translate(0,0)', 21.0, 1.4, 'power1.out');
  T('#s2c-co .arm-r', 'rotate(-8)', 'rotate(-30)', 22.5, 0.4, 'power2.out');
  T('#s2c-al .arm-l', 'rotate(8)', 'rotate(30)', 22.5, 0.4, 'power2.out');
  T('#s2c-co .arm-r', 'rotate(-30)', 'rotate(-26)', 22.9, 0.16, 'sine.inOut', ',repeat:5,yoyo:true');
  T('#s2c-al .arm-l', 'rotate(30)', 'rotate(26)', 22.9, 0.16, 'sine.inOut', ',repeat:5,yoyo:true');
  T('#s2c-al .head', 'rotate(0)', 'rotate(-5)', 23.0, 0.5);
  T('#s2c-tr .tarm-r', 'rotate(-40)', 'rotate(-150)', 22.6, 0.28, 'power2.out', ',repeat:7,yoyo:true');
  G('#s2c-pill', { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: .35, ease: 'back.out(2)' }, ct('s2c', 1) + 0.4);
  blinks('#s2c-co .blink', s.a, s.b, 2.2); blinks('#s2c-tr .blink', s.a + 0.5, s.b);
  cam(s.id, { scale: 1, x: 0 }, { scale: 1.08, x: -20 }, s.a, 4.6);
  return { svg, html };
};

SC.s2d = s => {
  let belt = '';
  for (let i = 0; i < 8; i++) belt += `<line x1="350" y1="${1570 + i * 26}" x2="730" y2="${1570 + i * 26}" stroke="#2c3038" stroke-width="5"/>`;
  const svg = `${bgGym()}
<polygon points="380,1560 700,1560 770,1690 310,1690" fill="#1a1c22"/><g clip-path="url(#s2d-cl)"><g id="s2d-belt">${belt}</g></g>
<clipPath id="s2d-cl"><polygon points="380,1560 700,1560 770,1690 310,1690"/></clipPath>
${aluno({ id: 's2d-al', x: 540, y: 1600, s: .95, face: 'smile', armRot: [14, -14] })}
<rect x="402" y="1250" width="22" height="330" rx="8" fill="#22262e"/><rect x="656" y="1250" width="22" height="330" rx="8" fill="#22262e"/>
<rect x="380" y="1225" width="320" height="56" rx="16" fill="#22262e"/><rect x="470" y="1170" width="140" height="70" rx="10" fill="${P.teal}" filter="url(#glow)"/>
${coach({ id: 's2d-co', x: 880, y: 1640, s: .9, face: 'big' })}`;
  walk('s2d-al', s.a, s.b, 0.34, 6);
  T('#s2d-al .arm-l', 'rotate(4)', 'rotate(24)', s.a, 0.34, 'sine.inOut', ',repeat:10,yoyo:true');
  T('#s2d-al .arm-r', 'rotate(-24)', 'rotate(-4)', s.a, 0.34, 'sine.inOut', ',repeat:10,yoyo:true');
  G('#s2d-belt', { y: 0 }, { y: 104, duration: 4, ease: 'none' }, s.a);
  T('#s2d-co .arm-l', 'rotate(8)', 'rotate(150)', 25.8, 0.4, 'back.out(1.6)');
  T('#s2d-co .arm-l', 'rotate(150)', 'rotate(135)', 26.3, 0.3, 'sine.inOut', ',repeat:5,yoyo:true');
  blinks('#s2d-al .blink', s.a, s.b, 2); blinks('#s2d-co .blink', s.a + .4, s.b, 2);
  cam(s.id, { x: 40 }, { x: -40 }, s.a, 4);
  return { svg };
};

function cityLayer(id, warm) {
  seed(21);
  const sky = warm ? 'url(#gDusk)' : '#6b7078';
  const bc = warm ? ['#3b2350', '#4a2c63', '#2e3a6a'] : ['#555a62', '#4b5058', '#62666e'];
  let s = `<rect width="1080" height="1920" fill="${sky}"/>`;
  let x = -10;
  while (x < 700) { const w = 110 + rnd() * 120, h = 420 + rnd() * 520, y = 1420 - h; s += `<rect x="${f(x)}" y="${f(y)}" width="${f(w)}" height="${f(h)}" fill="${bc[Math.floor(rnd() * 3)]}"/>`; for (let k = 0; k < 8; k++) s += `<rect x="${f(x + 16 + rnd() * (w - 40))}" y="${f(y + 30 + rnd() * (h - 80))}" width="18" height="24" fill="${warm ? '#ffcf7a' : '#7d828a'}" opacity="${warm ? .8 : .6}"/>`; x += w + 10; }
  s += `<rect x="700" y="760" width="380" height="680" fill="${warm ? '#2a1d3a' : '#3c4048'}"/><rect x="760" y="1050" width="220" height="390" rx="14" fill="#ffcf8a" filter="url(#glow2)"/>
<g filter="url(#glow)"><polyline points="800,1120 830,1150 800,1180" stroke="${P.orange}" stroke-width="9" fill="none"/><polyline points="840,1120 870,1150 840,1180" stroke="${P.pink}" stroke-width="9" fill="none"/></g>
<rect x="0" y="1420" width="1080" height="500" fill="${warm ? '#2a1f33' : '#45484e'}"/><rect x="0" y="1420" width="1080" height="14" fill="${warm ? '#4a3657' : '#5c6067'}"/>`;
  if (!warm) {
    let rain = '';
    for (let i = 0; i < 90; i++) { const rx = rnd() * 1180, ry = rnd() * 1920; rain += `<line x1="${f(rx)}" y1="${f(ry)}" x2="${f(rx - 18)}" y2="${f(ry + 60)}" stroke="#c8ccd2" stroke-width="2.5" opacity=".45"/>`; }
    s += `<g id="${id}-rain">${rain}${rain.replace(/y1="([\d.]+)"/g, (m, v) => `y1="${f(+v - 1920)}"`).replace(/y2="([\d.]+)"/g, (m, v) => `y2="${f(+v - 1920)}"`)}</g>`;
  }
  return s;
}
SC.s2e = s => {
  const greys = [0, 1, 2].map(i => person({ id: `s2e-g${i}`, x: 120 + i * 210, y: 1600 + (i % 2) * 60, s: .55, skin: '#9a9ea4', hair: 'short', hairColor: '#55595f', top: 'tee', topColor: '#70747b', pants: '#4b4f56', shoes: '#5a5e65', face: 'shy' })).join('');
  const svg = `${cityLayer('s2e-c', false)}${greys}
<clipPath id="s2e-clip"><circle id="s2e-circ" cx="870" cy="1250" r="0"/></clipPath>
<g clip-path="url(#s2e-clip)">${cityLayer('s2e-w', true)}</g>
${aluno({ id: 's2e-al', x: 140, y: 1700, s: .9, face: 'shy' })}${vig}`;
  G('#s2e-c-rain', { y: 0 }, { y: 1920, duration: 7, ease: 'none' }, s.a);
  walk('s2e-al', 29.4, 33.0, 0.34, 15);
  T('#s2e-al .pos', 'translate(0,0)', 'translate(720,0)', 29.4, 3.6, 'none');
  AT('#s2e-circ', 'r', '0', '1600', 33.0, 1.8, 'power2.inOut');
  O('#s2e-g0,#s2e-g1,#s2e-g2', 1, 0, 33.2, 0.8);
  T('#s2e-al .head', 'rotate(0)', 'rotate(-6)', 33.4, 0.8);
  blinks('#s2e-al .blink', s.a, s.b, 2.4);
  cam(s.id, { scale: 1.04 }, { scale: 1.1 }, s.a, 7);
  return { svg };
};

SC.s2f = s => {
  const svg = `${bgGym({ dim: .25 })}
<rect x="270" y="1440" width="560" height="50" rx="14" fill="#23252c"/><rect x="310" y="1488" width="26" height="120" fill="#16181d"/><rect x="764" y="1488" width="26" height="120" fill="#16181d"/>
${aluno({ id: 's2f-al', x: 450, y: 1600, s: 1, pose: 'sit', face: 'closed' })}
${tri({ id: 's2f-tr', x: 700, y: 1450, s: .62, closed: true })}`;
  const html = `<div class="title" id="s2f-logo" style="top:200px">${simboloCor(230)}</div>`;
  T('#s2f-al .bob', 'translate(0,0)', 'translate(0,-12)', s.a + 0.3, 1.7, 'sine.inOut', ',repeat:3,yoyo:true');
  T('#s2f-tr .bob', 'translate(0,0)', 'translate(0,-10)', s.a + 0.45, 1.7, 'sine.inOut', ',repeat:3,yoyo:true');
  G(`#${s.id} .chev`, { opacity: .6 }, { opacity: 1, duration: 1.7, ease: 'sine.inOut', repeat: 3, yoyo: true }, s.a);
  G('#s2f-logo', { opacity: 0, scale: .85 }, { opacity: 1, scale: 1, duration: .7, ease: 'power2.out' }, ct('s2f', 2) + 0.3);
  cam(s.id, { scale: 1.12 }, { scale: 1.0 }, s.a, 7.4);
  return { svg, html };
};

SC.s3a = s => {
  const svg = `${bgNight()}${facade('s3a-f', 120, 760, 840, 760)}${vig}`;
  const html = `<div class="sign" style="top:812px">${nomeBranco(420)}<p class="signlbl">COROADOS</p></div>`;
  G(`#${s.id} .trails`, { x: 0 }, { x: 900, duration: 6, ease: 'none' }, s.a);
  G('#s3a-f .ppl', { y: 0 }, { y: -10, duration: .45, ease: 'sine.inOut', repeat: 12, yoyo: true, stagger: .15 }, s.a);
  G(`#${s.id} .sign`, { opacity: 0 }, { opacity: 1, duration: .8 }, ct('s3a', 1) - 0.3);
  G(`#${s.id} .cam`, { scale: 1, y: 0 }, { scale: 1.16, y: 120, duration: 6, ease: 'none' }, s.a);
  return { svg, html };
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
  icons.forEach((ic, i) => { const c = i % 3, r = Math.floor(i / 3), x = 110 + c * 300, y = 220 + r * 300; frames += `<g class="fr" id="s3b-f${i}" opacity=".14" transform="translate(${x},${y}) rotate(${(i % 2 ? 2 : -2)} 130 140)"><rect x="-14" y="-14" width="258" height="290" rx="6" fill="#f6efe4"/><rect width="230" height="230" fill="${bgs[i]}"/>${ic}</g>`; });
  const svg = `<rect width="1080" height="1920" fill="#2a1d22"/><rect width="1080" height="1920" fill="url(#gWarm)" opacity=".18"/>${frames}
${coach({ id: 's3b-co', x: 540, y: 2180, s: 1.3, back: true })}${vig}`;
  for (let i = 0; i < 12; i++) O(`#s3b-f${i}`, .14, 1, 50.0 + i * 0.42, 0.45);
  T('#s3b-co .head', 'rotate(0)', 'rotate(-7)', 51, 2); T('#s3b-co .head', 'rotate(-7)', 'rotate(6)', 53.2, 2.4);
  G(`#${s.id} .cam`, { scale: 1, y: 60 }, { scale: 1.08, y: -40, duration: 7.4, ease: 'none' }, s.a);
  return { svg };
};

SC.s3c = s => {
  const svg = `<rect width="1080" height="1920" fill="#120d14"/>
<clipPath id="s3c-w"><rect x="140" y="300" width="800" height="950"/></clipPath>
<g clip-path="url(#s3c-w)"><rect x="140" y="300" width="800" height="950" fill="url(#gDawn)"/><rect id="s3c-dark" x="140" y="300" width="800" height="950" fill="#14102a"/>
<circle id="s3c-sun" cx="540" cy="1320" r="120" fill="#fff2b8" filter="url(#glow2)"/>
<rect x="140" y="1080" width="800" height="170" fill="#2a1d3a" opacity=".85"/></g>
<rect x="140" y="300" width="800" height="950" fill="none" stroke="#08060a" stroke-width="26"/><line x1="540" y1="300" x2="540" y2="1250" stroke="#08060a" stroke-width="14"/><line x1="140" y1="775" x2="940" y2="775" stroke="#08060a" stroke-width="14"/>
<polygon id="s3c-ray" points="140,1250 940,1250 1080,1920 0,1920" fill="#ffb870" opacity="0"/>
${coach({ id: 's3c-co', x: 400, y: 1800, s: 1.1, sil: true })}${tri({ id: 's3c-tr', x: 700, y: 1800, s: .9, sil: true })}`;
  AT('#s3c-sun', 'cy', '1320', '900', s.a, 4, 'power1.out');
  O('#s3c-dark', 1, 0, s.a, 3.2, 'power1.inOut');
  O('#s3c-ray', 0, .35, s.a + 0.8, 2.6);
  G('#s3c-tr .tglow', { opacity: .4 }, { opacity: 1, duration: 2, ease: 'sine.inOut' }, s.a + 1.2);
  G(`#${s.id} .cam`, { y: 50 }, { y: -50, duration: 4, ease: 'none' }, s.a);
  return { svg };
};

SC.s3d = s => {
  seed(41);
  let rays = '';
  for (let i = 0; i < 16; i++) { const a = i * 22.5; rays += `<polygon points="0,0 -40,-900 40,-900" fill="${PAL[i % PAL.length]}" opacity=".5" transform="rotate(${a})"/>`; }
  let parts = '';
  for (let i = 0; i < 60; i++) parts += `<circle class="pt" cx="${f(290 + rnd() * 500)}" cy="${f(900 + rnd() * 120)}" r="${f(3 + rnd() * 6)}" fill="${PAL[i % PAL.length]}" opacity="0"/>`;
  const svg = `<rect width="1080" height="1920" fill="#0b0910"/><rect width="1080" height="1920" fill="url(#gWarm)" opacity=".08"/>
<g transform="translate(540,960)"><g id="s3d-rays" transform="scale(0) rotate(0)">${rays}</g></g><g id="s3d-pts">${parts}</g>${vig}`;
  const GRAD = ['#19b84a', '#5cc532', '#b5d31a', '#d8c41c', '#f4a81c', '#ff8c1a', '#ff6a1c', '#ff4a1e', '#ff3a1f', '#ff3a1f'];
  const L = (w, cls, cor) => [...w].map((c, i) => `<span class="${cls}" style="color:${cor ? GRAD[Math.round(i * (GRAD.length - 1) / (w.length - 1))] : '#fff'}">${c}</span>`).join('');
  const html = `<div class="title" style="top:690px">${nomeBranco(560)}</div>
<div class="title" id="s3d-cor" style="top:860px"><p class="grande" style="font-size:150px">${L('COROADOS', 'lc')}</p></div>
<div class="title" id="s3d-exp" style="top:860px"><p class="grande" style="font-size:150px">${L('EXPERIENCE', 'le', true)}</p></div>`;
  const t1 = ct('s3d', 1) + 0.2, t2 = ct('s3d', 1) + 1.6, t3 = ct('s3d', 2) + 0.9;
  G('#s3d-cor', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .5, ease: 'power2.out' }, t1);
  seed(43);
  for (let i = 0; i < 8; i++) G(`#s3d-cor .lc:nth-child(${i + 1})`, { x: 0, y: 0, opacity: 1, rotation: 0 }, { x: f((rnd() - .5) * 700), y: f((rnd() - .5) * 900), opacity: 0, rotation: f((rnd() - .5) * 120), filter: 'blur(10px)', duration: .9, ease: 'power2.in' }, t2 + i * 0.05);
  seed(44);
  for (let i = 0; i < 60; i++) G(`#s3d-pts .pt:nth-child(${i + 1})`, { opacity: 0, x: 0, y: 0 }, { opacity: 1, x: f((rnd() - .5) * 900), y: f((rnd() - .5) * 1200), duration: 1.2, ease: 'power2.out' }, t2 + 0.1 + (i % 10) * 0.02);
  O('#s3d-pts', 1, 0, t2 + 1.0, 0.6);
  T('#s3d-rays', 'scale(0) rotate(0)', 'scale(1) rotate(25)', t3 - 0.2, 1.6, 'power3.out');
  T('#s3d-rays', 'scale(1) rotate(25)', 'scale(1.05) rotate(40)', t3 + 1.4, s.b - t3, 'none');
  for (let i = 0; i < 10; i++) G(`#s3d-exp .le:nth-child(${i + 1})`, { opacity: 0, scale: 1.8, filter: 'blur(14px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: .45, ease: 'power3.out' }, t3 + i * 0.04);
  return { svg, html };
};

SC.s3e = s => {
  const svg = `${bgFree()}
${coach({ id: 's3e-co', x: 380, y: 1540, s: 1, face: 'big' })}${aluno({ id: 's3e-al', x: 700, y: 1540, s: 1, face: 'big' })}
<g id="s3e-burst" transform="translate(540,892) scale(0)" filter="url(#glow)">${[0, 45, 90, 135, 180, 225, 270, 315].map((a, i) => `<line x1="0" y1="-40" x2="0" y2="-110" stroke="${PAL[i % PAL.length]}" stroke-width="10" stroke-linecap="round" transform="rotate(${a})"/>`).join('')}</g>
${tri({ id: 's3e-tr', x: 880, y: 1560, s: .55 })}`;
  T('#s3e-co .arm-r', 'rotate(-8)', 'rotate(-159)', 69.0, 0.55, 'power3.out');
  T('#s3e-al .arm-l', 'rotate(8)', 'rotate(159)', 69.0, 0.55, 'power3.out');
  T('#s3e-burst', 'translate(540,892) scale(0)', 'translate(540,892) scale(1.3)', 69.55, 0.4, 'power3.out');
  O('#s3e-burst', 1, 0, 70.2, 0.5);
  T('#s3e-tr .bob', 'translate(0,0)', 'translate(0,-150)', 69.6, 0.32, 'power2.out', ',repeat:3,yoyo:true');
  T('#s3e-tr .tarm-l', 'rotate(40)', 'rotate(160)', 69.6, 0.3, 'power2.out');
  T('#s3e-tr .tarm-r', 'rotate(-40)', 'rotate(-160)', 69.6, 0.3, 'power2.out');
  blinks('#s3e-co .blink', s.a, s.b, 1.8); blinks('#s3e-al .blink', s.a + .3, s.b, 1.8);
  G(`#${s.id} .cam`, { scale: 1.1, rotation: -1 }, { scale: 1.0, rotation: 1, duration: 4, ease: 'none' }, s.a);
  return { svg };
};

SC.s3f = s => {
  const back = [0, 1, 2, 3, 4].map(i => extra(i, { id: `s3f-b${i}`, x: 160 + i * 190, y: 1450, s: .72 })).join('');
  const front = extra(5, { id: 's3f-f0', x: 830, y: 1660, s: .92 }) + aluno({ id: 's3f-al', x: 250, y: 1660, s: .92, face: 'big' });
  const svg = `${bgStudio()}${back}${front}${coach({ id: 's3f-co', x: 540, y: 1760, s: 1.02, face: 'big' })}${tri({ id: 's3f-tr', x: 900, y: 1820, s: .5 })}
<rect id="s3f-dark" width="1080" height="1920" fill="#030205" opacity=".88"/>`;
  const html = `<div class="title" id="s3f-t" style="top:590px"><p class="fino">sala</p><p class="grande grad" style="font-size:140px">EXPERIENCE</p></div>`;
  G(`#${s.id} .led`, { opacity: .15 }, { opacity: 1, duration: .25, ease: 'none' }, 72.9);
  O('#s3f-dark', .88, .15, 73.0, 0.9);
  G(`#${s.id} .mood circle`, { opacity: 0 }, { opacity: .38, duration: .4, stagger: .25 }, 73.3);
  G('#s3f-t', { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: .5, ease: 'power3.out' }, ct('s3f', 0) + 1.3);
  O('#s3f-dark', .15, 0, 74.2, 0.6);
  const who = ['s3f-b0', 's3f-b1', 's3f-b2', 's3f-b3', 's3f-b4', 's3f-f0', 's3f-al', 's3f-co'];
  const beat = 0.5, a = 75.6, n = Math.floor((s.b - a) / beat) - 1;
  for (const w of who) {
    T(`#${w} .arm-l`, 'rotate(8)', 'rotate(150)', a, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .arm-r`, 'rotate(-8)', 'rotate(-150)', a, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
    T(`#${w} .bob`, 'translate(0,0)', 'translate(0,-34)', a, beat / 2, 'power1.out', `,repeat:${n * 2 + 1},yoyo:true`);
  }
  T('#s3f-tr .tarm-l', 'rotate(40)', 'rotate(160)', a + .14, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
  T('#s3f-tr .tarm-r', 'rotate(-40)', 'rotate(-160)', a + .14, beat, 'power1.inOut', `,repeat:${n},yoyo:true`);
  T('#s3f-tr .bob', 'translate(0,0)', 'translate(0,-40)', a + .14, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  G(`#${s.id} .mood`, { opacity: 1 }, { opacity: .55, duration: beat, ease: 'sine.inOut', repeat: n, yoyo: true }, a);
  cam(s.id, { scale: 1.06 }, { scale: 1 }, s.a, 10);
  return { svg, html };
};

SC.s4a = s => {
  seed(51);
  let grid = '';
  for (let i = 0; i < 9; i++) grid += `<line x1="${270 + i * 67}" y1="830" x2="${270 + i * 67}" y2="980" stroke="${P.teal}" stroke-width="2" opacity=".6"/>`;
  const svg = `${bgGym({ dim: .78 })}
<polygon points="540,1240 300,900 780,900" fill="${P.teal}" opacity=".12"/>
<g id="s4a-holo" opacity="0" filter="url(#glow)"><ellipse cx="540" cy="900" rx="300" ry="90" fill="${P.teal}" fill-opacity=".12" stroke="${P.teal}" stroke-width="5"/>${grid}
<circle cx="420" cy="905" r="12" fill="${P.green}"/><circle cx="660" cy="880" r="12" fill="${P.orange}"/></g>
${tri({ id: 's4a-tr', x: 540, y: 1560, s: 1.05 })}`;
  T('#s4a-tr .pup', 'translate(0,0)', 'translate(0,-9)', s.a, 0.3);
  O('#s4a-holo', 0, 1, 83.0, 0.12, 'none'); O('#s4a-holo', 1, .4, 83.15, 0.08, 'none'); O('#s4a-holo', .4, 1, 83.3, 0.15, 'none');
  T('#s4a-tr .pup', 'translate(0,-9)', 'translate(0,3)', 84.3, 0.3);
  blink('#s4a-tr .blink', 84.0);
  cam(s.id, { scale: 1 }, { scale: 1.1 }, s.a, 2.6);
  return { svg };
};

SC.s4b = s => {
  seed(61);
  let blocks = '';
  for (let x = 40; x < 1060; x += 130) for (let y = 260; y < 1720; y += 130) { if (rnd() < .12) continue; blocks += `<rect x="${f(x + rnd() * 10)}" y="${f(y + rnd() * 10)}" width="${f(96 + rnd() * 14)}" height="${f(96 + rnd() * 14)}" rx="10" fill="#121a33"/>`; }
  const path = 'M300,1250 L300,1010 L560,1010 L560,780 L780,780 L780,620';
  let dots = '';
  for (let i = 0; i < 26; i++) { const ang = rnd() * Math.PI * 2, r = 700 + rnd() * 300; dots += `<g class="dt" transform="translate(${f(Math.cos(ang) * r)},${f(Math.sin(ang) * r)})"><circle r="9" fill="${PAL[i % PAL.length]}"/></g>`; }
  const svg = `<rect width="1080" height="1920" fill="#0a1022"/>${blocks}
<path d="M-40,560 C300,620 420,380 1120,460" stroke="#0d2a44" stroke-width="60" fill="none"/>
<path id="s4b-path" d="${path}" stroke="url(#gRainU)" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round" filter="url(#glow)" stroke-dasharray="1100" stroke-dashoffset="1100"/>
<g filter="url(#glow)"><circle cx="300" cy="1250" r="26" fill="${P.green}"/></g>
<g id="s4b-ring" transform="translate(780,620) scale(0)"><circle r="40" fill="none" stroke="${P.orange}" stroke-width="6"/><circle r="70" fill="none" stroke="${P.orange}" stroke-width="3" opacity=".6"/></g>
<g transform="translate(780,620)"><g id="s4b-dots">${dots}</g><g id="s4b-bld" transform="scale(1,0)">
<polygon points="0,0 -110,-60 -110,-380 0,-320" fill="${P.teal}" opacity=".75"/><polygon points="0,0 110,-60 110,-380 0,-320" fill="${P.orange}" opacity=".7"/><polygon points="0,-320 -110,-380 0,-440 110,-380" fill="${P.lime}" opacity=".85"/>
${[0, 1, 2, 3, 4].map(i => `<line x1="-95" y1="${-90 - i * 55}" x2="-15" y2="${-48 - i * 55}" stroke="#fff" stroke-width="5" opacity=".7"/><line x1="15" y1="${-48 - i * 55}" x2="95" y2="${-90 - i * 55}" stroke="#fff" stroke-width="5" opacity=".7"/>`).join('')}</g></g>`;
  const html = `<div class="tag" style="left:200px;top:1300px">EXPERIENCE</div>`;
  AT('#s4b-path', 'stroke-dashoffset', '1100', '0', 85.8, 3.6, 'power1.inOut');
  T('#s4b-ring', 'translate(780,620) scale(0)', 'translate(780,620) scale(1.4)', 89.5, 0.6, 'power2.out', ',repeat:2');
  T('#s4b-bld', 'scale(1,0)', 'scale(1,1)', 90.4, 1.1, 'back.out(1.3)');
  seed(62);
  for (let i = 0; i < 26; i++) G(`#s4b-dots .dt:nth-child(${i + 1})`, { x: 0, y: 0, opacity: 0 }, { opacity: 1, duration: .3 }, 91.4 + i * 0.1);
  A.push(`tl.to("#s4b-dots .dt",{attr:{transform:"translate(0,0)"},duration:1.6,ease:"power2.in",stagger:.1},91.5);`);
  O('#s4b-dots', 1, 0, 94.3, 0.3);
  G(`#${s.id} .cam`, { scale: 1, y: 0 }, { scale: 1.18, y: 180, duration: 9.4, ease: 'power1.inOut' }, s.a);
  return { svg, html };
};

SC.s4c = s => {
  let panes = '', lit = '';
  for (let i = 0; i < 6; i++) { const x = 110 + i * 145; panes += `<rect x="${x}" y="960" width="135" height="470" fill="#1c2238"/>`; lit += `<rect x="${x}" y="960" width="135" height="470" fill="url(#gGlass)"/>`; }
  const svg = `<rect width="1080" height="1920" fill="url(#gDusk)"/>
<rect x="70" y="700" width="940" height="760" fill="#191826"/><rect x="60" y="686" width="960" height="24" fill="#2a2640"/>
<rect x="120" y="740" width="840" height="170" rx="12" fill="#0b0a10" stroke="#2b2838" stroke-width="4"/>
${panes}<g id="s4c-lit" opacity="0">${lit}<g filter="url(#glow)" stroke="#fff6e0" stroke-width="6"><line x1="140" y1="1000" x2="940" y2="1000"/><line x1="140" y1="1040" x2="940" y2="1040"/></g>
<g fill="#3a1a3a"><rect x="180" y="1300" width="90" height="130" rx="10"/><rect x="420" y="1280" width="60" height="150" rx="8"/><rect x="700" y="1310" width="120" height="120" rx="10"/></g></g>
<rect x="0" y="1460" width="1080" height="460" fill="#2a1f33"/>
${aluno({ id: 's4c-al', x: 330, y: 1760, s: 1.05, face: 'wow' })}${coach({ id: 's4c-co', x: 730, y: 1760, s: 1.05, face: 'smile' })}
${tri({ id: 's4c-tr', x: 462, y: 1300, s: .36 })}${vig}`;
  const html = `<div class="sign" id="s4c-sign" style="top:752px">${nomeBranco(330)}<p class="grande grad" style="font-size:96px;line-height:1">OPEN</p></div>`;
  O('#s4c-lit', 0, 1, 96.5, 0.1, 'none'); O('#s4c-lit', 1, .3, 96.62, 0.06, 'none'); O('#s4c-lit', .3, 1, 96.72, 0.25, 'none');
  T('#s4c-al .head', 'rotate(0)', 'rotate(-6)', 96.8, 0.4); T('#s4c-co .head', 'rotate(0)', 'rotate(5)', 96.9, 0.4);
  T('#s4c-tr .bob', 'translate(0,0)', 'translate(0,-50)', 97.0, .25, 'power2.out', ',repeat:1,yoyo:true');
  G('#s4c-sign', { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, duration: .6, ease: 'back.out(1.6)' }, ct('s4c', 2));
  blinks('#s4c-co .blink', s.a, s.b, 2.3); blinks('#s4c-tr .blink', s.a + .4, s.b, 2.1);
  G(`#${s.id} .cam`, { scale: 1.12, y: -60 }, { scale: 1.02, y: 0, duration: 7, ease: 'power1.inOut' }, s.a);
  return { svg, html };
};

SC.s5 = s => {
  seed(71);
  const zone = (pts, id) => `<polygon id="${id}" points="${pts}" fill="none" stroke="url(#gRain)" stroke-width="8" stroke-linejoin="round" filter="url(#glow)" opacity="0"/>`;
  const depth = y => .55 + (y - 600) / 860 * .45; // escala por profundidade
  let pil = '', mus = '', col = '';
  for (let r = 0; r < 4; r++) for (let c = 0; c < 2; c++) { const y = 680 + r * 190, k = depth(y), x = 150 + c * 110 - r * 18; pil += `<g transform="translate(${f(x)},${y}) scale(${f(k)})"><rect x="-40" y="-18" width="80" height="140" rx="12" fill="#efe4d2"/><rect x="-32" y="-8" width="64" height="40" rx="8" fill="#c9b79a"/></g>`; }
  for (let r = 0; r < 4; r++) for (let c = 0; c < 2; c++) { const y = 690 + r * 190, k = depth(y), x = 470 + c * 130; mus += `<g transform="translate(${f(x)},${y}) scale(${f(k)})"><rect x="-36" y="-110" width="72" height="150" rx="10" fill="${r % 2 ? '#e2203a' : '#c8962e'}"/><rect x="-46" y="30" width="92" height="22" rx="8" fill="#16181d"/></g>`; }
  const ppl = [];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) { const y = 800 + r * 230, k = depth(y) * .34, x = 800 + c * 130 + r * 20; ppl.push({ x, y, k }); col += `<rect x="${f(x - 55 * k / .34)}" y="${f(y - 6)}" width="${f(110 * k / .34)}" height="${f(26 * k / .34)}" rx="10" fill="${PAL[(r * 2 + c) % PAL.length]}" opacity=".7"/>`; }
  col += ppl.map((p, i) => extra(i + 2, { id: `s5-p${i}`, x: f(p.x), y: p.y, s: f(p.k) })).join('');
  const smallP = [[300, 980, 'aluno'], [560, 1180, 'x0'], [210, 1300, 'x1']];
  const sp = smallP.map(([x, y, w], i) => w === 'aluno' ? aluno({ id: `s5-m${i}`, x, y, s: f(depth(y) * .34) }) : extra(i, { id: `s5-m${i}`, x, y, s: f(depth(y) * .34) })).join('');
  let waves = '';
  [[820, 10, .9], [900, 6, .7], [990, 4, .55]].forEach(([y, w, o], i) => { let d = `M0,${y}`; for (let x = 0; x <= 2400; x += 60) d += ` L${x},${f(y + Math.sin(x / 120 + i) * 34)}`; waves += `<path d="${d}" stroke="url(#gRainU)" stroke-width="${w}" fill="none" opacity="${o}" filter="url(#glow)"/>`; });
  let notes = '';
  for (let i = 0; i < 8; i++) notes += `<g class="nt" transform="translate(${f(700 + rnd() * 300)},${f(760 + rnd() * 300)})"><ellipse cx="0" cy="0" rx="14" ry="10" fill="${PAL[i % PAL.length]}"/><rect x="10" y="-52" width="5" height="52" fill="${PAL[i % PAL.length]}"/></g>`;
  const svg = `<rect width="1080" height="1920" fill="#1a1420"/><rect x="0" y="360" width="1080" height="200" fill="#241c2c"/>
<g class="led5" filter="url(#glow)">${[390, 440, 490].map((y, i) => `<line x1="60" y1="${y}" x2="1020" y2="${y}" stroke="#fff4dc" stroke-width="${8 - i * 2}" opacity=".9"/>`).join('')}</g>
<polygon points="90,560 990,560 1080,1480 0,1480" fill="url(#gWood)"/>
${[...Array(9)].map((_, i) => `<line x1="${90 + i * 112.5}" y1="560" x2="${i * 135}" y2="1480" stroke="#000" stroke-opacity=".12" stroke-width="3"/>`).join('')}
${pil}${mus}${col}${sp}
${zone('110,580 390,580 350,1460 20,1460', 's5-z1')}${zone('400,580 690,580 720,1460 360,1460', 's5-z2')}${zone('700,580 970,580 1060,1460 730,1460', 's5-z3')}${zone('90,560 990,560 1080,1480 0,1480', 's5-z4')}
<g id="s5-waves" opacity="0"><g id="s5-wv">${waves}</g></g><g id="s5-notes" opacity="0">${notes}</g>
${tri({ id: 's5-tr', x: 0, y: 820, s: .4, pos: 'translate(1000,0)' })}
<rect x="0" y="1480" width="1080" height="440" fill="#120e16"/>${vig}`;
  const html = `<div class="tag" id="s5-l1" style="left:120px;top:1500px">PILATES</div><div class="tag" id="s5-l2" style="left:380px;top:1500px">MUSCULAÇÃO</div><div class="tag" id="s5-l3" style="left:740px;top:1500px">COLETIVAS</div>`;
  G(`#${s.id} .led5 line`, { opacity: .1 }, { opacity: .9, duration: .3, stagger: .25 }, s.a + 0.3);
  const ids = ppl.map((_, i) => `#s5-p${i} .bob`).join(',');
  T(ids, 'translate(0,0)', 'translate(0,-40)', s.a, 0.25, 'power1.out', `,repeat:${Math.floor((s.b - s.a) / 0.25)},yoyo:true`);
  const tz = ct('s5', 3);
  G('#s5-l1', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35 }, tz + 0.1); O('#s5-z1', 0, 1, tz + 0.1, .35);
  G('#s5-l2', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35 }, tz + 0.9); O('#s5-z2', 0, 1, tz + 0.9, .35);
  G('#s5-l3', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .35 }, tz + 1.8); O('#s5-z3', 0, 1, tz + 1.8, .35);
  const tm = ct('s5', 4);
  O('#s5-z1,#s5-z2,#s5-z3', 1, 0, tm, .4); O('#s5-z4', 0, 1, tm + 0.1, .5);
  const tw = ct('s5', 5);
  O('#s5-z4', 1, 0, tw, .4); G('#s5-l1,#s5-l2,#s5-l3', { opacity: 1 }, { opacity: 0, duration: .4 }, tw);
  O('#s5-waves', 0, 1, tw, .6); O('#s5-notes', 0, 1, tw + .3, .6);
  G('#s5-wv', { x: 0 }, { x: -1200, duration: s.b - tw, ease: 'none' }, tw);
  G('#s5-notes .nt', { y: 0, opacity: 1 }, { y: -260, opacity: 0, duration: 2.2, ease: 'none', stagger: .35, repeat: 1 }, tw + 0.3);
  T('#s5-tr .pos', 'translate(1000,0)', 'translate(80,0)', tw + 0.4, s.b - tw - 0.4, 'none');
  T('#s5-tr .bob', 'translate(0,0)', 'translate(0,-70)', tw + 0.4, 0.6, 'sine.inOut', `,repeat:${Math.floor((s.b - tw) / 0.6)},yoyo:true`);
  G(`#${s.id} .cam`, { scale: 1.08, x: 50 }, { scale: 1.0, x: -20, duration: 6, ease: 'power1.inOut' }, s.a);
  return { svg, html };
};

SC.s5d = s => {
  seed(81);
  const A0 = [540, 470], B0 = [880, 1190], C0 = [200, 1190];
  const pts = [];
  const along = (p, q, t) => [p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t];
  for (const [p, q2] of [[A0, B0], [B0, C0], [C0, A0]]) for (const t of [0, .33, .66]) pts.push(along(p, q2, t));
  for (let i = 0; i < 6; i++) pts.push([300 + rnd() * 480, 800 + rnd() * 300]);
  let lines = '';
  const pairs = [];
  for (let i = 0; i < pts.length; i++) { const j = (i * 5 + 3) % pts.length; if (i !== j) pairs.push([i, j]); }
  pairs.forEach(([i, j], k) => { const [x1, y1] = pts[i], [x2, y2] = pts[j]; const L = Math.hypot(x2 - x1, y2 - y1); lines += `<line class="ln" x1="${f(x1)}" y1="${f(y1)}" x2="${f(x2)}" y2="${f(y2)}" stroke="${PAL[k % PAL.length]}" stroke-width="4" opacity=".7" stroke-dasharray="${f(L)}" stroke-dashoffset="${f(L)}"/>`; });
  const dots = pts.map(([x, y], i) => `<g transform="translate(${f(x)},${f(y)})"><g class="pd" transform="scale(1)"><circle r="40" fill="${PAL[i % PAL.length]}" opacity=".9"/><circle r="24" fill="${['#c99a74', '#9a6440', '#f0c9a6', '#7a4a2c', '#e0b48f'][i % 5]}"/><circle cy="-6" r="22" fill="#24170f" opacity=".8"/></g></g>`).join('');
  const triPath = `M${A0} L${B0} L${C0} Z`;
  const svg = `<rect width="1080" height="1920" fill="#120f18"/>
${[...Array(14)].map((_, i) => `<line x1="${i * 80}" y1="0" x2="${i * 80}" y2="1920" stroke="#fff" stroke-opacity=".03"/>`).join('')}
<g filter="url(#glow)">${lines}</g>
<path id="s5d-tri" d="${triPath}" fill="none" stroke="url(#gTri)" stroke-width="18" stroke-linejoin="round" filter="url(#glow2)" stroke-dasharray="2400" stroke-dashoffset="2400"/>
${dots}${vig}`;
  const html = `<div class="title" id="s5d-t" style="top:1235px"><p class="grande grad" style="font-size:150px">conexão</p></div>
<div class="title" id="s5d-n" style="top:1420px">${nomeBranco(360)}</div>`;
  A.push(`tl.to("#s5d .ln",{attr:{"stroke-dashoffset":0},duration:.7,ease:"power1.inOut",stagger:.22,immediateRender:false},${f(s.a + .4)});`);
  T('#s5d .pd', 'scale(1)', 'scale(1.12)', s.a, 0.6, 'sine.inOut', `,repeat:${Math.floor((s.b - s.a) / .6)},yoyo:true`);
  const tt = ct('s5d', 3);
  AT('#s5d-tri', 'stroke-dashoffset', '2400', '0', tt - 1.6, 1.6, 'power2.inOut');
  G('#s5d-t', { opacity: 0, scale: 1.3, filter: 'blur(12px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: .5, ease: 'power3.out' }, tt + 0.6);
  G('#s5d-n', { opacity: 0, y: 20 }, { opacity: 1, y: 0, duration: .5 }, ct('s5d', 4) + 0.5);
  cam(s.id, { scale: 1.15 }, { scale: 1 }, s.a, 9.6);
  return { svg, html };
};

SC.s6a = s => {
  const svg = `${bgGym({ dawn: true })}${coach({ id: 's6a-co', x: 540, y: 1640, s: 1.22, face: 'smile' })}`;
  T('#s6a-co .head', 'rotate(-8)', 'rotate(0)', s.a + .2, .9, 'power2.out');
  T('#s6a-co .eyes', 'translate(-8,0)', 'translate(0,0)', s.a + .2, .9, 'power2.out');
  blink('#s6a-co .blink', s.a + 1.5);
  cam(s.id, { scale: 1 }, { scale: 1.1 }, s.a, 2.6);
  return { svg };
};

SC.s6b = s => {
  seed(91);
  const rows = [[7, 1330, .6, 140, 800], [6, 1480, .74, 180, 720], [0, 0, 0, 0, 0]];
  let crowd = '', ids = [];
  let k = 0;
  for (const [n, y, sc, x0, span] of rows.slice(0, 2)) for (let i = 0; i < n; i++) { const id = `s6b-p${k}`; ids.push(id); crowd += extra(k, { id, x: f(x0 + span * i / (n - 1)), y, s: sc }); k++; }
  const front = aluno({ id: 's6b-al', x: 260, y: 1680, s: .95, face: 'big' }) + coach({ id: 's6b-co', x: 540, y: 1720, s: 1, face: 'big' }) + extra(6, { id: 's6b-x', x: 820, y: 1680, s: .95 });
  ids.push('s6b-al', 's6b-co', 's6b-x');
  let conf = '';
  for (let i = 0; i < 80; i++) conf += `<rect class="cf" x="${f(rnd() * 1080)}" y="${f(-200 - rnd() * 900)}" width="${f(10 + rnd() * 10)}" height="${f(18 + rnd() * 14)}" rx="3" fill="${PAL[i % PAL.length]}"/>`;
  const svg = `${bgStudio()}${crowd}${front}${tri({ id: 's6b-tr', x: 690, y: 1820, s: .55 })}<g id="s6b-conf">${conf}</g>`;
  const a = 130.8, beat = .55, n = Math.floor((s.b - a) / beat) - 1;
  ids.forEach((id, i) => {
    const d = (i % 4) * 0.06;
    T(`#${id} .arm-l`, 'rotate(8)', 'rotate(155)', a + d, .4, 'back.out(1.6)');
    T(`#${id} .arm-r`, 'rotate(-8)', 'rotate(-155)', a + d, .4, 'back.out(1.6)');
    T(`#${id} .arm-l`, 'rotate(155)', 'rotate(135)', a + .45 + d, beat, 'sine.inOut', `,repeat:${n},yoyo:true`);
    T(`#${id} .arm-r`, 'rotate(-155)', 'rotate(-135)', a + .45 + d, beat, 'sine.inOut', `,repeat:${n},yoyo:true`);
    T(`#${id} .bob`, 'translate(0,0)', 'translate(0,-26)', a + d, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  });
  T('#s6b-tr .tarm-l', 'rotate(40)', 'rotate(165)', a, .4, 'back.out(1.6)'); T('#s6b-tr .tarm-r', 'rotate(-40)', 'rotate(-165)', a, .4, 'back.out(1.6)');
  T('#s6b-tr .bob', 'translate(0,0)', 'translate(0,-80)', a, beat / 2, 'power1.out', `,repeat:${n * 2},yoyo:true`);
  G('#s6b-conf .cf', { y: 0, rotation: 0 }, { y: 2300, rotation: 540, duration: 6, ease: 'none', stagger: .05 }, a + .2);
  cam(s.id, { scale: 1 }, { scale: 1.1 }, s.a, 10);
  return { svg };
};

SC.s6c = s => {
  const svg = `${bgNight({ seed: 13 })}${facade('s6c-o', 60, 860, 420, 640)}${facade('s6c-e', 600, 860, 420, 640)}
<path id="s6c-br" d="M480,1120 Q540,880 600,1120" stroke="url(#gRain)" stroke-width="16" fill="none" stroke-linecap="round" filter="url(#glow2)" stroke-dasharray="330" stroke-dashoffset="330"/>${vig}`;
  const html = `<div class="sign2" id="s6c-so" style="left:100px;top:905px">${nomeBranco(200)}<p class="grande grad" style="font-size:78px;line-height:1">OPEN</p></div>
<div class="sign2" id="s6c-se" style="left:640px;top:905px">${nomeBranco(200)}<p class="grande grad" style="font-size:64px;line-height:1.1">EXPERIENCE</p></div>`;
  A.push(`tl.set("#s6c-o .on,#s6c-e .on",{opacity:0},${f(s.a)});`);
  const to = ct('s6c', 1), tb = ct('s6c', 2), te = ct('s6c', 4);
  O('#s6c-o .on', 0, 1, to, .4); G('#s6c-so', { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.6)' }, to);
  AT('#s6c-br', 'stroke-dashoffset', '330', '0', tb, 1.4, 'power2.inOut');
  O('#s6c-e .on', 0, 1, te, .4); G('#s6c-se', { opacity: 0, scale: .9 }, { opacity: 1, scale: 1, duration: .5, ease: 'back.out(1.6)' }, te);
  G(`#${s.id} .trails`, { x: 0 }, { x: 900, duration: 7.4, ease: 'none' }, s.a);
  G(`#${s.id} .cam`, { scale: 1.1, y: -40 }, { scale: 1, y: 0, duration: 7.4, ease: 'power1.inOut' }, s.a);
  return { svg, html };
};

SC.s6d = s => {
  const svg = `<rect width="1080" height="1920" fill="#000"/>`;
  const html = `<div id="s6d-br" class="brilho"></div>
<div class="title" id="s6d-sym" style="top:600px">${simboloCor(470)}</div>
<div class="title" id="s6d-txt" style="top:1020px">${nomeSloganCor(700)}</div>
<div id="s6d-ref" class="reflexo"></div>`;
  G('#s6d-br', { opacity: 0, scale: .6 }, { opacity: 1, scale: 1, duration: 1, ease: 'power2.out' }, s.a + .3);
  G('#s6d-sym', { opacity: 0, scale: .6, rotation: -12, filter: 'blur(14px)' }, { opacity: 1, scale: 1, rotation: 0, filter: 'blur(0px)', duration: .8, ease: 'back.out(1.6)' }, s.a + .3);
  G('#s6d-txt', { opacity: 0, y: 50, clipPath: 'inset(0 0 100% 0)' }, { opacity: 1, y: 0, clipPath: 'inset(0 0 0% 0)', duration: .7, ease: 'power3.out' }, s.a + 1.2);
  G('#s6d-ref', { x: -900 }, { x: 900, duration: 1, ease: 'power2.inOut' }, s.a + 2.4);
  G('#s6d-sym', { y: 0 }, { y: -10, duration: 1.8, ease: 'sine.inOut', repeat: 3, yoyo: true }, s.a + 1.2);
  G('#s6d', { opacity: 1 }, { opacity: 0, duration: .8 }, DUR - .8);
  return { svg, html };
};

// ---------- montagem do HTML ----------
let body = '';
const FADE = 0.4;
SHOTS.forEach((s, i) => {
  const r = SC[s.id](s);
  const dur = Math.min(DUR, s.b + (i < SHOTS.length - 1 ? FADE : 0)) - s.a;
  body += `<div id="${s.id}" class="clip scene" data-start="${f(s.a)}" data-duration="${f(dur)}"><div class="cam"><svg viewBox="0 0 1080 1920" width="1080" height="1920">${r.svg}</svg>${r.html || ''}</div></div>\n`;
  if (i > 0) A.push(`tl.set("#${s.id}",{opacity:0},0);`);
  if (i > 0) A.push(`tl.fromTo("#${s.id}",{opacity:0},{opacity:1,duration:${FADE},ease:"none",immediateRender:false},${f(s.a)});`);
});
// legendas
let caps = '', ci = 0;
for (const s of SHOTS) s.caps.forEach((c, i) => {
  const [a, b] = CT[s.id][i];
  const words = c.replace(/\*([^*]+)\*/g, (m, g) => g.split(' ').map(w => `\u0001${w}`).join(' ')).split(' ');
  const spans = words.map(w => w.startsWith('\u0001') ? `<span class="w k">${w.slice(1)}</span>` : `<span class="w">${w}</span>`).join(' ');
  caps += `<div id="cap${ci}" class="clip cap" data-start="${f(a)}" data-duration="${f(b - a)}"><p>${spans}</p></div>\n`;
  A.push(`tl.fromTo("#cap${ci} .w",{opacity:0,y:22},{opacity:1,y:0,duration:.28,ease:"power2.out",stagger:${f(Math.min(.12, (b - a) * .6 / words.length))},immediateRender:false},${f(a)});`);
  ci++;
});

const html = `<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<!-- Gerado por scripts/smv_institucional.js — não editar à mão -->
<script src="assets/gsap.min.js"></script>
<style>
@font-face { font-family: "Outfit"; src: url("assets/Outfit-VF.ttf") format("truetype"); font-weight: 100 900; }
@font-face { font-family: "Archivo"; src: url("assets/Archivo-VF.ttf") format("truetype"); font-weight: 100 900; font-stretch: 62% 125%; }
* { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 1080px; height: 1920px; overflow: hidden; background: #000; }
#root { position: relative; width: 100%; height: 100%; color: #fff; }
.clip { position: absolute; inset: 0; }
.scene { overflow: hidden; background: #000; }
.cam { position: absolute; inset: 0; transform-origin: 50% 50%; }
.cam > svg { position: absolute; left: 0; top: 0; }
.h { opacity: 0; }
.title { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; text-align: center; }
.fino { font-family: "Outfit"; font-weight: 300; font-size: 76px; letter-spacing: .02em; text-shadow: 0 4px 24px rgba(0,0,0,.6); }
.grande { font-family: "Archivo"; font-weight: 900; font-stretch: 72%; font-size: 170px; line-height: .95; text-shadow: 0 6px 30px rgba(0,0,0,.55); }
.grad { background: linear-gradient(90deg,#19b84a,#b5d31a 30%,#ff8c1a 62%,#ff3a1f); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; filter: drop-shadow(0 6px 20px rgba(0,0,0,.55)); }
.grande span { display: inline-block; }
.logo { display: block; }
.sign { position: absolute; left: 0; right: 0; display: flex; flex-direction: column; align-items: center; gap: 6px; }
.signlbl { font-family: "Archivo"; font-weight: 800; font-stretch: 100%; font-size: 52px; letter-spacing: .34em; margin-right: -.34em; color: #fff; text-shadow: 0 0 18px rgba(255,140,26,.9), 0 0 40px rgba(255,58,31,.6); }
.sign2 { position: absolute; width: 340px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
.pill { position: absolute; padding: 12px 30px; border-radius: 40px; background: linear-gradient(90deg,#19b84a,#ff8c1a); font-family: "Outfit"; font-weight: 800; font-size: 46px; color: #fff; box-shadow: 0 8px 30px rgba(0,0,0,.35); }
.tag { position: absolute; padding: 10px 26px; border-radius: 30px; background: rgba(10,10,16,.82); border: 3px solid #ff8c1a; font-family: "Outfit"; font-weight: 700; font-size: 34px; letter-spacing: .12em; color: #fff; }
#veu { position: absolute; left: 0; right: 0; bottom: 0; top: auto; height: 520px; pointer-events: none; background: linear-gradient(to bottom, rgba(0,0,0,0), rgba(0,0,0,.6)); }
.cap { display: flex; align-items: flex-start; justify-content: center; padding-top: 1600px; }
.cap p { max-width: 920px; text-align: center; font-family: "Outfit"; font-weight: 600; font-size: 56px; line-height: 1.16; text-wrap: balance; text-shadow: 0 3px 12px rgba(0,0,0,.75); }
.cap .w { display: inline-block; }
.cap .k { background: linear-gradient(90deg,#3fe06e,#d6f03a 35%,#ffa040 70%,#ff5a3f); -webkit-background-clip: text; background-clip: text; color: transparent; text-shadow: none; filter: drop-shadow(0 3px 8px rgba(0,0,0,.8)); font-weight: 800; }
.brilho { position: absolute; left: 50%; top: 40%; width: 1000px; height: 1000px; margin: -500px 0 0 -500px; border-radius: 50%; background: radial-gradient(circle, rgba(255,140,26,.28), rgba(25,184,74,.12) 40%, rgba(0,0,0,0) 68%); }
.reflexo { position: absolute; top: 0; bottom: 0; left: 50%; width: 240px; margin-left: -120px; transform: skewX(-18deg); background: linear-gradient(90deg, rgba(255,255,255,0), rgba(255,255,255,.16), rgba(255,255,255,0)); }
</style>
</head>
<body>
${defs()}
<div id="root" data-composition-id="main" data-start="0" data-duration="${DUR}" data-width="1080" data-height="1920" data-fps="30">
${body}<div id="veu" class="clip" data-start="0" data-duration="${f(SHOTS[SHOTS.length - 1].a)}"></div>
${caps}</div>
<script>
window.__timelines = window.__timelines || {};
const tl = gsap.timeline({ paused: true });
${[...HIDE].map(h => `tl.set(${q(h)},{opacity:0},0);`).join('\n')}
${A.join('\n')}
tl.set({}, {}, ${DUR});
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body>
</html>
`;
fs.mkdirSync(OUT, { recursive: true });
fs.writeFileSync(path.join(OUT, 'index.html'), html);
console.log(`ok: ${path.join(OUT, 'index.html')} | ${SHOTS.length} planos | ${ci} legendas | ${A.length} animações | ${(html.length / 1024).toFixed(0)} KB`);

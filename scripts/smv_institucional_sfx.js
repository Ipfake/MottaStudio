// Efeitos sonoros do institucional SMV360° (animação v2): sintetiza ~20 sons com FFmpeg (sem bancos de som, sem direitos autorais),
// mistura nas deixas exportadas pelo gerador (motion/smv_institucional/sfx_deixas.json) e junta a faixa ao vídeo já renderizado.
// Uso (a partir da raiz do projeto): node scripts/smv_institucional_sfx.js [video_entrada.mp4] [video_saida.mp4]
// Requer FFmpeg 9 no PATH (ou na pasta do winget, procurada abaixo).
'use strict';
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const RAIZ = path.resolve(__dirname, '..');
const PROJ = path.join(RAIZ, 'motion', 'smv_institucional');
const SFX = path.join(PROJ, 'sfx');
const ENTRADA = process.argv[2] || path.join(RAIZ, 'SMV', 'institucional', 'smv_institucional_animacao_v2_1920x1080.mp4');
const SAIDA = process.argv[3] || path.join(RAIZ, 'SMV', 'institucional', 'smv_institucional_animacao_v2_1920x1080_efeitos.mp4');

function acharFFmpeg() {
  const winget = path.join(process.env.LOCALAPPDATA || '', 'Microsoft', 'WinGet', 'Packages');
  try { execFileSync('ffmpeg', ['-version'], { stdio: 'ignore' }); return 'ffmpeg'; } catch (e) { /* procura no winget */ }
  if (fs.existsSync(winget)) for (const d of fs.readdirSync(winget)) if (d.startsWith('Gyan.FFmpeg')) {
    const base = path.join(winget, d); for (const s of fs.readdirSync(base)) { const exe = path.join(base, s, 'bin', 'ffmpeg.exe'); if (fs.existsSync(exe)) return exe; }
  }
  throw new Error('FFmpeg não encontrado');
}
const FF = acharFFmpeg();
const ff = args => execFileSync(FF, ['-v', 'error', '-y', ...args], { stdio: ['ignore', 'inherit', 'inherit'] });

// ---------- biblioteca de sons sintetizados (expressão aevalsrc, duração, filtros) ----------
const N = '(random(0)*2-1)';
const LIB = {
  whoosh: [`${N}*pow(sin(PI*t/0.75),2)`, .75, 'highpass=f=250,lowpass=f=2600,volume=1.6'],
  whip: [`${N}*pow(sin(PI*t/0.3),3)`, .3, 'highpass=f=900,lowpass=f=7000,volume=1.4'],
  swish: [`${N}*pow(sin(PI*t/0.35),2)`, .35, 'bandpass=f=3200:width_type=o:w=1.6,volume=1.6'],
  impact: [`0.9*sin(2*PI*(52*t-14*t*t))*exp(-3.2*t)+0.5*${N}*exp(-18*t)`, 1.3, 'lowpass=f=3200'],
  pop: [`sin(2*PI*(380*t+3200*t*t))*exp(-26*t)`, .16, 'volume=0.9'],
  tap: [`sin(2*PI*140*t)*exp(-35*t)+0.25*${N}*exp(-90*t)`, .14, 'lowpass=f=2500'],
  sparkle: [`0.25*(sin(2*PI*2093*t)*exp(-6*t)+gte(t,0.06)*sin(2*PI*2637*t)*exp(-6*(t-0.06))+gte(t,0.12)*sin(2*PI*3136*t)*exp(-6*(t-0.12))+gte(t,0.18)*sin(2*PI*4186*t)*exp(-6*(t-0.18)))`, 1.0, 'volume=1'],
  shimmer: [`0.14*(sin(2*PI*1760*t)+sin(2*PI*2217*t)+sin(2*PI*2637*t)+0.6*sin(2*PI*3520*t))*sin(PI*t/1.4)*(0.7+0.3*sin(2*PI*9*t))`, 1.4, 'volume=1'],
  // porta: clique da trava (2 estalos), ar entrando enquanto ela abre (ruído grave que cresce e some) e um zumbido quente baixo
  porta: [`0.7*${N}*exp(-160*t)+0.5*sin(2*PI*900*t)*exp(-120*t)+gte(t,0.09)*(0.5*${N}*exp(-160*(t-0.09))+0.3*sin(2*PI*620*(t-0.09))*exp(-110*(t-0.09)))+0.55*${N}*gte(t,0.25)*pow(sin(PI*min(1,(t-0.25)/3.0)),2)+0.12*sin(2*PI*82*t)*min(1,t/1.2)*min(1,(3.4-t)/0.8)`, 3.4, 'lowpass=f=1800,highpass=f=60,volume=1.3'],
  clap: [`${N}*exp(-28*t)`, .25, 'bandpass=f=1500:width_type=o:w=2,volume=1.6'],
  click: [`${N}*exp(-120*t)+0.5*sin(2*PI*1800*t)*exp(-90*t)`, .09, 'highpass=f=1200'],
  tick: [`0.6*sin(2*PI*2500*t)*exp(-80*t)`, .07, 'volume=1'],
  riser: [`(0.4*sin(2*PI*(150*t+260*t*t))+0.25*${N})*pow(t/1.6,2)`, 1.6, 'highpass=f=150,volume=1.2'],
  rain: [`${N}`, 5.0, 'highpass=f=500,lowpass=f=5200,volume=0.32,afade=t=in:d=0.6,afade=t=out:st=4.2:d=0.8'],
  beat: [`sin(2*PI*(110*t-150*t*t))*exp(-12*t)`, .3, 'volume=1.2'],
  ping: [`0.5*sin(2*PI*1320*t)*exp(-5*t)+0.25*sin(2*PI*1980*t)*exp(-7*t)`, .9, 'volume=1'],
  rise: [`(0.4*sin(2*PI*(200*t+320*t*t))+0.15*${N})*(t/1.1)*exp(-0.5*t)`, 1.1, 'highpass=f=150,volume=1.2'],
  applause: [`${N}*(0.35+0.65*pow(abs(sin(2*PI*t*31)*sin(2*PI*t*17.3)*sin(2*PI*t*11.1)),2))*min(1,t*3)*min(1,(5-t))`, 5.0, 'bandpass=f=2000:width_type=o:w=3,volume=1.4'],
  firework: [`sin(2*PI*(70*t-15*t*t))*exp(-4*t)*0.8+${N}*gt(random(1),0.985)*gte(t,0.35)*exp(-1.8*(t-0.35))`, 2.0, 'lowpass=f=6000'],
  // ---- foley e ambientes (26/11: "preciso de sons mais detalhados") ----
  passo: [`0.9*sin(2*PI*(95*t-60*t*t))*exp(-30*t)+0.35*${N}*exp(-45*t)+0.12*${N}*gte(t,0.04)*exp(-25*(t-0.04))`, .2, 'lowpass=f=1600,highpass=f=50,volume=1.3'],
  passo_molhado: [`0.8*sin(2*PI*(90*t-50*t*t))*exp(-28*t)+0.5*${N}*exp(-14*t)*(0.6+0.4*sin(2*PI*40*t))`, .32, 'highpass=f=60,lowpass=f=5000,volume=1.2'],
  passo_esteira: [`0.7*sin(2*PI*80*t)*exp(-25*t)+0.25*${N}*exp(-60*t)`, .16, 'lowpass=f=1200,volume=1.2'],
  inspira: [`${N}*pow(sin(PI*t/1.3),2)*(0.35+0.65*t/1.3)`, 1.3, 'bandpass=f=1500:width_type=o:w=1.4,lowpass=f=4000,volume=2.4'],
  expira: [`${N}*pow(sin(PI*min(1,t/1.5)),1.4)*(1-0.55*t/1.5)`, 1.5, 'bandpass=f=650:width_type=o:w=1.6,volume=2.8'],
  ambiente: [`0.5*${N}+0.06*sin(2*PI*60*t)+0.03*sin(2*PI*120*t)`, 12, 'lowpass=f=450,highpass=f=40,volume=0.5,afade=t=in:d=0.5,afade=t=out:st=10.5:d=1.5'],
  esteira: [`(0.25*sin(2*PI*118*t)+0.12*sin(2*PI*236*t)+0.12*${N})*(0.8+0.2*sin(2*PI*3.1*t))`, 4.3, 'lowpass=f=900,volume=1.1,afade=t=in:d=0.3,afade=t=out:st=3.8:d=0.5'],
  bip: [`0.35*sin(2*PI*1050*t)*lt(t,0.09)`, .12, 'afade=t=out:st=0.07:d=0.03'],
  neon: [`(0.3*sin(2*PI*120*t)+0.15*sin(2*PI*240*t)+0.08*${N})*(0.75+0.25*gt(sin(2*PI*7*t),0.3))`, 5.5, 'lowpass=f=2200,volume=0.8,afade=t=in:d=0.05,afade=t=out:st=4.5:d=1'],
  noite: [`0.16*sin(2*PI*4200*t)*gt(sin(2*PI*28*t),0.2)*gt(sin(2*PI*1.6*t),0.3)+0.12*sin(2*PI*3800*t)*gt(sin(2*PI*31*t+1),0.2)*gt(sin(2*PI*1.1*t+2),0.4)+0.15*${N}`, 8, 'highpass=f=120,volume=0.9,afade=t=in:d=0.8,afade=t=out:st=6.8:d=1.2'],
  carro: [`(0.6*${N}+0.4*sin(2*PI*(85-25*tanh(3*(t-1.2)))*t))*exp(-pow((t-1.2)/0.55,2))`, 2.4, 'lowpass=f=1400,volume=1.4'],
  passaros: [`0.3*sin(2*PI*(3000*t+900*sin(2*PI*16*t)/(2*PI*16)*2*PI))*gt(sin(2*PI*2.6*t),0.55)+0.22*sin(2*PI*(3700*t+600*sin(2*PI*22*t)/(2*PI*22)*2*PI))*gt(sin(2*PI*1.9*t+1.5),0.7)`, 2.2, 'highpass=f=1500,volume=0.9,afade=t=in:d=0.1,afade=t=out:st=1.8:d=0.4'],
  holo: [`(0.22*sin(2*PI*220*t)+0.1*sin(2*PI*330*t)+0.05*sin(2*PI*660*t))*(0.6+0.4*sin(2*PI*6*t))`, 2.4, 'volume=1,afade=t=in:d=0.1,afade=t=out:st=1.9:d=0.5'],
  metal: [`0.4*(sin(2*PI*520*t)+0.7*sin(2*PI*1370*t)+0.5*sin(2*PI*2210*t))*exp(-9*t)+0.3*${N}*exp(-50*t)`, .8, 'volume=0.9'],
  canhao: [`0.8*${N}*exp(-14*t)+0.6*sin(2*PI*(90*t-40*t*t))*exp(-10*t)`, .5, 'lowpass=f=4500,volume=1.1'],
  zap: [`sin(2*PI*(1200*t-900*t*t))*exp(-5*t)*0.4+0.1*${N}*exp(-8*t)`, .5, 'volume=1'],
};

fs.mkdirSync(SFX, { recursive: true });
for (const [nome, [expr, d, filt]] of Object.entries(LIB)) {
  ff(['-f', 'lavfi', '-i', `aevalsrc=exprs='${expr}':s=48000:d=${d}`, '-af', `${filt},alimiter=limit=0.95`, '-ac', '1', path.join(SFX, `${nome}.wav`)]);
}
console.log(`sons sintetizados: ${Object.keys(LIB).length} em ${SFX}`);

// ---------- mixagem nas deixas ----------
const { duracao, deixas } = JSON.parse(fs.readFileSync(path.join(PROJ, 'sfx_deixas.json'), 'utf8'));
const usados = [...new Set(deixas.map(d => d[1]))];
const idx = Object.fromEntries(usados.map((n, i) => [n, i]));
const cont = Object.fromEntries(usados.map(n => [n, 0]));
const inputs = usados.flatMap(n => ['-i', path.join(SFX, `${n}.wav`)]);
let fc = usados.map((n, i) => { const k = deixas.filter(d => d[1] === n).length; return `[${i}:a]asplit=${k}${[...Array(k)].map((_, j) => `[${n}${j}]`).join('')}`; }).join(';\n') + ';\n';
// leve panorâmica por som para dar espaço estéreo
let pan = 0;
const linhas = deixas.map(([t, n, g], k) => {
  const j = cont[n]++; const ms = Math.max(0, Math.round(t * 1000)); const p = [-.35, .2, -.1, .35, 0][pan++ % 5];
  const l = (1 - Math.max(0, p)).toFixed(2), r = (1 + Math.min(0, p)).toFixed(2);
  return `[${n}${j}]volume=${g},pan=stereo|c0=${l}*c0|c1=${r}*c0,adelay=${ms}|${ms}[d${k}]`;
});
fc += linhas.join(';\n') + ';\n';
fc += `${deixas.map((_, k) => `[d${k}]`).join('')}amix=inputs=${deixas.length}:normalize=0:duration=longest,apad=whole_dur=${duracao},atrim=0:${duracao},volume=0.7,alimiter=limit=0.79:level=disabled[mix]`;
const script = path.join(SFX, 'mix_filtro.txt');
fs.writeFileSync(script, fc);
const wav = path.join(SFX, 'efeitos_mix.wav');
ff([...inputs, '-/filter_complex', script, '-map', '[mix]', '-ar', '48000', '-ac', '2', wav]);
console.log(`mix: ${wav} (${deixas.length} deixas)`);

// ---------- junta ao vídeo (imagem copiada, sem renderizar de novo) ----------
ff(['-i', ENTRADA, '-i', wav, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', SAIDA]);
console.log(`ok: ${SAIDA}`);

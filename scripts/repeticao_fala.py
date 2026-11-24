# Uso: extrair o áudio do bruto (ffmpeg -ss 95 -t 22 -i <bruto> -vn -ac 1 -ar 16000 janela.wav) e ajustar 'off' para o início da janela;
#      py -3.12 scripts/repeticao_fala.py janela.wav 99.0:100.5 108.1:109.6  -> trechos do bruto mais parecidos com cada intervalo
# Compara o envelope espectral de um trecho do bruto com outro, para achar fala repetida (mesma frase dita 2x)
import sys, numpy as np, wave
w = wave.open(sys.argv[1]); sr = w.getframerate()
x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32)/32768
off = 95.0
hop = int(sr*0.01); win = int(sr*0.025)
fr = np.lib.stride_tricks.sliding_window_view(x, win)[::hop] * np.hanning(win)
sp = np.abs(np.fft.rfft(fr, n=512, axis=1))[:, 5:200]  # ~150-6000 Hz
# bandas log (32)
edges = np.unique(np.geomspace(1, sp.shape[1], 33).astype(int))
B = np.stack([sp[:, a:b].mean(1) for a, b in zip(edges[:-1], edges[1:])], 1)
L = np.log(B + 1e-6); L = (L - L.mean(0)) / (L.std(0) + 1e-6)
rms = 20*np.log10(np.sqrt((fr**2).mean(1)) + 1e-9)
t = off + np.arange(len(L))*0.01
# perfil de fala: segmentos acima de -38 dB
on = rms > -38
segs = []; s = None
for i, v in enumerate(on):
    if v and s is None: s = i
    if not v and s is not None:
        if i - s > 8: segs.append((t[s], t[i]))
        s = None
print("segmentos de som (bruto, s):")
for a, b in segs: print(f"  {a:6.2f}-{b:6.2f}")
def corr(a0, a1):
    i0, i1 = int((a0-off)/0.01), int((a1-off)/0.01)
    A = L[i0:i1]; n = len(A); best = []
    for j in range(0, len(L)-n):
        if abs(j-i0) < n: continue
        Bm = L[j:j+n]
        c = (A*Bm).sum()/ (np.linalg.norm(A)*np.linalg.norm(Bm)+1e-9)
        best.append((c, t[j]))
    best.sort(reverse=True)
    return best[:5]
for a0, a1 in [(float(v.split(':')[0]), float(v.split(':')[1])) for v in sys.argv[2:]]:
    print(f"trecho {a0}-{a1} parecido com:", [(round(c,3), round(tt,2)) for c, tt in corr(a0, a1)])

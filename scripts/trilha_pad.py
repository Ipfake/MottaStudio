# Propósito: criar do zero uma trilha instrumental de fundo para os Reels (sem direitos autorais de terceiros).
# Pad suave de teclado em Ré maior (Si menor – Sol – Ré – Lá, 4 s por acorde), graves discretos, notas de
# "sino" esparsas e reverberação sintética. Tudo gerado com numpy; nenhuma amostra externa.
# Uso: py -3.12 scripts/trilha_pad.py <saida.wav> <duracao_s> [semente]
import sys
import wave

import numpy as np

SAIDA, DUR = sys.argv[1], float(sys.argv[2])
SEED = int(sys.argv[3]) if len(sys.argv) > 3 else 7
SR = 48000
rng = np.random.default_rng(SEED)
N = int(DUR * SR)
t = np.arange(N) / SR


def hz(midi):
    return 440.0 * 2 ** ((midi - 69) / 12)


# acordes (MIDI): Bm, G, D, A  — vozes na região média + baixo
ACORDES = [
    {"pad": [59, 62, 66, 71], "baixo": 47},   # Si menor
    {"pad": [55, 59, 62, 67], "baixo": 43},   # Sol
    {"pad": [57, 62, 66, 69], "baixo": 50},   # Ré (2ª inversão suave)
    {"pad": [57, 61, 64, 69], "baixo": 45},   # Lá
]
PASSO = 4.0          # segundos por acorde
XF = 1.3             # transição entre acordes


def serra_suave(f, desafina_cents, fase, tt=None):
    """Serra com poucos harmônicos e queda rápida (som de pad aveludado).
    tt = trecho de tempo onde o acorde toca (19/11: calcular só ali; antes custava o vídeo inteiro por acorde)."""
    tt = t if tt is None else tt
    f = f * 2 ** (desafina_cents / 1200)
    s = np.zeros(len(tt), np.float32)
    for n in range(1, 9):
        s += (np.sin(2 * np.pi * f * n * tt + fase * n) * (1 / n) * np.exp(-n / 3.2)).astype(np.float32)
    return s


def janela(k):
    """Envelope do acorde k com transição em cosseno."""
    a, b = k * PASSO, (k + 1) * PASSO
    e = np.zeros(N, np.float32)
    sub = (t >= a - XF / 2) & (t < b + XF / 2)
    tt = t[sub]
    sobe = np.clip((tt - (a - XF / 2)) / XF, 0, 1)
    desce = np.clip(((b + XF / 2) - tt) / XF, 0, 1)
    e[sub] = (np.sin(np.pi / 2 * np.minimum(sobe, desce)) ** 2).astype(np.float32)
    return e


L = np.zeros(N, np.float32)
R = np.zeros(N, np.float32)
nac = int(np.ceil(DUR / PASSO)) + 1
for k in range(nac):
    ac = ACORDES[k % 4]
    env = janela(k)
    nz = np.flatnonzero(env)
    if not len(nz):
        continue
    i0, i1 = nz[0], nz[-1] + 1          # só o trecho onde o acorde soa (mesmo som, tempo linear)
    e, tt = env[i0:i1], t[i0:i1]
    for m in ac["pad"]:
        f = hz(m)
        L[i0:i1] += e * (serra_suave(f, -7, rng.uniform(0, 6), tt) + serra_suave(f, 4, rng.uniform(0, 6), tt)) * 0.11
        R[i0:i1] += e * (serra_suave(f, 7, rng.uniform(0, 6), tt) + serra_suave(f, -4, rng.uniform(0, 6), tt)) * 0.11
    fb = hz(ac["baixo"])
    grave = (np.sin(2 * np.pi * fb * tt) + 0.25 * np.sin(4 * np.pi * fb * tt)).astype(np.float32) * e * 0.16
    L[i0:i1] += grave; R[i0:i1] += grave

# movimento lento (o pad "respira")
resp = (0.85 + 0.15 * np.sin(2 * np.pi * t / 7.3)).astype(np.float32)
L *= resp; R *= resp

# notas de sino esparsas (tons do acorde, região aguda)
sinos_L = np.zeros(N, np.float32); sinos_R = np.zeros(N, np.float32)
batida = 1.0
for j in range(int(DUR / batida)):
    if rng.random() > 0.55:
        continue
    t0 = j * batida + rng.uniform(-0.03, 0.03)
    if t0 < 0:
        continue
    ac = ACORDES[int(t0 // PASSO) % 4]
    m = ac["pad"][rng.integers(len(ac["pad"]))] + 12
    f = hz(m)
    i0 = int(t0 * SR); n = min(N - i0, int(3.5 * SR))
    if n <= 0:
        continue
    tt = np.arange(n) / SR
    nota = (np.sin(2 * np.pi * f * tt) + 0.22 * np.sin(4 * np.pi * f * tt) + 0.06 * np.sin(6 * np.pi * f * tt))
    nota *= np.exp(-tt / 0.9) * np.minimum(1, tt / 0.006)
    pan = rng.uniform(0.3, 0.7)
    sinos_L[i0:i0 + n] += (nota * (1 - pan) * 0.10).astype(np.float32)
    sinos_R[i0:i0 + n] += (nota * pan * 0.10).astype(np.float32)


def reverb(x, seed):
    """Reverberação: convolução com resposta sintética (ruído com queda exponencial, abafado)."""
    g = np.random.default_rng(seed)
    n = int(3.2 * SR)
    tt = np.arange(n) / SR
    ir = g.normal(0, 1, n).astype(np.float32) * np.exp(-tt / 0.75).astype(np.float32)
    # abafar o agudo da cauda (média móvel)
    ir = np.convolve(ir, np.ones(12, np.float32) / 12, mode="same")
    ir[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    ir /= np.sqrt((ir ** 2).sum())
    m = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, m) * np.fft.rfft(ir, m), m)[: len(x)]
    return y.astype(np.float32)


wetL = reverb(L * 0.6 + sinos_L, 11)
wetR = reverb(R * 0.6 + sinos_R, 12)
outL = L * 0.55 + sinos_L * 0.35 + wetL * 0.9
outR = R * 0.55 + sinos_R * 0.35 + wetR * 0.9

# entrada e saída suaves
fi, fo = int(1.5 * SR), int(2.0 * SR)
rampa = np.ones(N, np.float32)
rampa[:fi] = np.linspace(0, 1, fi) ** 2
rampa[-fo:] = np.linspace(1, 0, fo) ** 2
outL *= rampa; outR *= rampa
pico = max(np.abs(outL).max(), np.abs(outR).max())
st = np.stack([outL, outR], 1) / pico * 0.7
with wave.open(SAIDA, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((st * 32767).astype(np.int16).tobytes())
print(SAIDA, f"{DUR:.1f}s")

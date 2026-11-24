# Python: separa voz (harmônica, com tom) de respiração (ruído sem tom) a cada 20 ms numa janela do vídeo.
# Para cada quadro: nível (dB) e "tonal" = pico da autocorrelação normalizada entre 80 e 400 Hz.
# Voz: tonal > 0.5 com nível alto; respiração: nível acima do silêncio mas tonal baixo.
# Uso: py -3.12 voz.py <video> ini fim [png]
import subprocess, sys
import numpy as np

v, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SR = 16000
r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(b - a), "-i", v, "-ac", "1", "-ar", str(SR),
                    "-af", "highpass=f=70", "-f", "s16le", "-"], capture_output=True)
x = np.frombuffer(r.stdout, np.int16).astype(np.float32) / 32768
n, h = 640, 320  # 40 ms janela, 20 ms passo
lo, hi = SR // 400, SR // 80
linhas = []
for i in range(0, len(x) - n, h):
    f = x[i:i + n] * np.hanning(n)
    db = 20 * np.log10(np.sqrt((f ** 2).mean()) + 1e-9)
    ac = np.correlate(f, f, "full")[n - 1:]
    ton = float(ac[lo:hi].max() / (ac[0] + 1e-12))
    # energia de ruído alto (respiração/ar) 2-6 kHz
    sp = np.abs(np.fft.rfft(f)) ** 2
    fr = np.fft.rfftfreq(n, 1 / SR)
    ar = 10 * np.log10(sp[(fr > 2000) & (fr < 6000)].sum() / (sp[(fr > 80) & (fr < 1000)].sum() + 1e-12) + 1e-12)
    t = a + (i + n / 2) / SR
    tipo = "VOZ" if (ton > 0.5 and db > -40) else ("resp" if db > -52 else ".")
    linhas.append((t, db, ton, ar, tipo))
# imprime compactado: muda de tipo
ant = None
for t, db, ton, ar, tipo in linhas:
    if tipo != ant:
        print(f"{t:8.2f} {tipo:4s} nivel {db:5.0f} dB tonal {ton:.2f} ar/grave {ar:+.0f} dB")
        ant = tipo

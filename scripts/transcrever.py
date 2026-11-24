# Propósito: transcrever um vídeo em português do Brasil com faster-whisper,
# gerando transcricao.txt (com tempos) e transcricao.srt na pasta de saída.
import sys
import time
from faster_whisper import WhisperModel

video, pasta, modelo = sys.argv[1], sys.argv[2], sys.argv[3]


def ts(seg, sep):
    ms = int(round(seg * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d}{sep}{ms:03d}"


print(f"Carregando modelo '{modelo}'...", flush=True)
model = WhisperModel(modelo, device="cpu", compute_type="int8")
segs, info = model.transcribe(
    video, language="pt", vad_filter=True, beam_size=5,
    condition_on_previous_text=False,
)
total = info.duration
print(f"Duração: {total/60:.1f} min. Transcrevendo...", flush=True)

inicio = time.time()
with open(f"{pasta}\\transcricao.txt", "w", encoding="utf-8") as ftxt, \
     open(f"{pasta}\\transcricao.srt", "w", encoding="utf-8") as fsrt:
    for i, s in enumerate(segs, 1):
        texto = s.text.strip()
        ftxt.write(f"[{ts(s.start, '.')} --> {ts(s.end, '.')}] {texto}\n")
        fsrt.write(f"{i}\n{ts(s.start, ',')} --> {ts(s.end, ',')}\n{texto}\n\n")
        ftxt.flush()
        fsrt.flush()
        if i % 20 == 0:
            pct = 100 * s.end / total
            print(f"{pct:5.1f}% ({s.end/60:.1f}/{total/60:.1f} min) "
                  f"- {(time.time()-inicio)/60:.1f} min decorridos", flush=True)
print("CONCLUIDO", flush=True)

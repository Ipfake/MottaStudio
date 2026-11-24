# Uso: py -3.12 scripts/silabas.py <video> ini fim  -> núcleos de sílaba com o tempo no bruto
# Conta núcleos de sílaba (picos do envelope de voz 300-2500 Hz) num trecho do bruto e imprime o tempo acumulado
import sys, subprocess, numpy as np
v, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
SR = 16000
r = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",v,"-ac","1","-ar",str(SR),"-af","highpass=f=300,lowpass=f=2500","-f","s16le","-"],capture_output=True)
x = np.frombuffer(r.stdout,np.int16).astype(np.float32)/32768
h = SR//100
env = np.sqrt(np.convolve(x**2, np.ones(h*3)/(h*3), "same"))[::h]
db = 20*np.log10(env+1e-9)
k = np.hanning(7); k/=k.sum(); s = np.convolve(db, k, "same")
pk = [i for i in range(2,len(s)-2) if s[i]>s[i-1] and s[i]>=s[i+1] and s[i]>-42 and s[i]-min(s[max(0,i-12):i].min(), s[i:i+12].min())>4]
ts = [round(a+i/100,2) for i in pk]
print(len(ts), "silabas")
for j in range(0,len(ts),10): print(j+1, ts[j:j+10])

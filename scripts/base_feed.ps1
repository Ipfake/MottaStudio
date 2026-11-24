# Propósito: montar a base do vídeo de feed (1080x1350, 4:5) alternando louvor e ministração.
# Cada trecho recebe a cor cinematográfica do sistema (sombras azuladas), layout com faixa de vídeo
# 16:9 em largura total sobre fundo azul profundo com o próprio vídeo desfocado, e áudio normalizado.
# Depois os trechos são unidos com transição suave (0,5 s) de imagem e som.
param([string]$Video, [string]$Saida)

$trechos = @(
  @{ n = 1; ss = 3318;  dur = 16; tipo = "louvor" },     # 0:55:18 cantora em close, mão levantada
  @{ n = 2; ss = 6191.7; dur = 22.3; tipo = "palavra" },  # 1:43:12 "o maior problema da humanidade... é espiritual"
  @{ n = 3; ss = 3184;  dur = 12; tipo = "louvor" },     # 0:53:04 irmã de braços abertos, igreja adorando
  @{ n = 4; ss = 7045.7; dur = 23.3; tipo = "palavra" },  # 1:57:26 "a cruz estava no centro do plano eterno de Deus..."
  @{ n = 5; ss = 3490;  dur = 15; tipo = "louvor" }      # 0:58:10 clímax do louvor (encerramento)
)
New-Item -ItemType Directory -Force $Saida | Out-Null
$grade = "eq=contrast=1.08:saturation=0.9:gamma=0.98,colorbalance=rs=-0.03:bs=0.06:rm=-0.01:bm=0.02"
foreach ($t in $trechos) {
  $f = "[0:v]$grade,split=2[a][b];" +
       "[a]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,gblur=sigma=45,eq=brightness=-0.18:saturation=0.45[bg0];" +
       "color=c=0x0B1F3A@0.62:s=1080x1350[az];[bg0][az]overlay=shortest=1[bg];" +
       "[b]scale=1080:608:flags=lanczos,unsharp=5:5:0.35[fg];" +
       "[bg][fg]overlay=x=0:y=371,fps=30,format=yuv420p[v]"
  $af = "highpass=f=80,acompressor=threshold=0.12:ratio=2:attack=20:release=250,loudnorm=I=-16:TP=-1.5:LRA=9,aresample=48000"
  ffmpeg -hide_banner -loglevel error -y -ss $t.ss -t $t.dur -i $Video -filter_complex $f -map "[v]" -map 0:a -af $af `
    -c:v libx264 -crf 16 -preset medium -c:a aac -b:a 192k -ar 48000 "$Saida\trecho_$($t.n).mp4"
  "trecho $($t.n) ($($t.tipo)) -> exit $LASTEXITCODE"
}
# junta com transições suaves (xfade + acrossfade de 0,5 s)
$d = $trechos | ForEach-Object { $_.dur }
$x = 0.5
$ins = @(); foreach ($t in $trechos) { $ins += "-i"; $ins += "$Saida\trecho_$($t.n).mp4" }
$off1 = $d[0] - $x
$off2 = $off1 + $d[1] - $x
$off3 = $off2 + $d[2] - $x
$off4 = $off3 + $d[3] - $x
$fc = "[0:v][1:v]xfade=transition=fade:duration=${x}:offset=${off1}[v1];" +
      "[v1][2:v]xfade=transition=fade:duration=${x}:offset=${off2}[v2];" +
      "[v2][3:v]xfade=transition=fade:duration=${x}:offset=${off3}[v3];" +
      "[v3][4:v]xfade=transition=fade:duration=${x}:offset=${off4},fade=t=out:st=$($off4 + $d[4] - 1.2):d=1.2[v];" +
      "[0:a][1:a]acrossfade=d=${x}[a1];[a1][2:a]acrossfade=d=${x}[a2];[a2][3:a]acrossfade=d=${x}[a3];" +
      "[a3][4:a]acrossfade=d=${x},afade=t=out:st=$($off4 + $d[4] - 2):d=2[a]"
ffmpeg -hide_banner -loglevel error -y @ins -filter_complex $fc -map "[v]" -map "[a]" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k "$Saida\base.mp4"
"base -> exit $LASTEXITCODE"
"inícios na base: louvor 0 | palavra $off1 | louvor $off2 | palavra $off3 | louvor $off4 | fim $($off4 + $d[4])"

# Estilo de cortes e escolha de trechos — perfil Livres

Origem: Reels de 09 a 17/11/2026, `referencias_edicao_instagram.md` e correções do Matheus. Tendência, não regra.

## Escolha do trecho (cortes de pregação)
- 60–90 s por Reels. Começar numa frase que funcione sozinha (gancho), terminar numa conclusão ("Você tá aqui para conhecer o Senhor").
- Sem sensacionalismo e sem tirar frase de contexto. Evitar recado interno ("muitos filhos foram embora") e trecho sensível (armas, polêmica).
- Mostrar a lista de trechos com o texto antes de montar; o Matheus aprova o primeiro antes de gerar o resto.

## Fala com música ao vivo por baixo
- Não dá para separar voz e banda nem achar pausa por volume. Bordas de trecho pelo **espectrograma** (fala = harmônicos curvos; música = linhas retas).
- Trecho contínuo é mais seguro (jump cut faz o teclado ao vivo pular). Quando precisar emendar: `emendar_trechos.py`, imagem em corte seco e áudio com cruzamento de 0,3 s (qsin).

## Ritmo e b-roll
- Feed/estilos rápidos: plano a cada 1,5–3 s, voz do pregador sobre cenas do louvor e da igreja.
- B-roll aprovado: **congregação adorando** (braço erguido, mão no peito, mãos levantadas, silhuetas). Reprovado ("horrível"): close de cantor com o microfone na boca, close de instrumento, plano de cabeça baixa.
- Música externa (estúdio): nenhuma boca cantando na tela. Música do próprio culto: cena da banda só do mesmo instante (boca sincronizada).
- Não repetir a mesma cena de b-roll em vídeos da mesma semana; anotar as usadas no JSON do corte (`obs_broll`).
- Documentário: plano longo no pregador, quase sem b-roll.

## Legenda
- Tempo por palavra sem Whisper: linha da transcrição do YouTube presa no início real da fala (`silencedetect` ou espectrograma) e palavras distribuídas por letras.
- Fala curta e enfática com a igreja respondendo: prender cada frase no bloco de voz do espectrograma.

# Estilo de som — perfil Livres

Origem: medições e pedidos do Matheus de 10 a 17/11/2026 (`aprendizados.md`). Níveis são regra firme; o resto é tendência.

## Níveis (firmes)
- Entrega: **-14 LUFS**, pico -1,5 dBTP (referências do Instagram, 10/11).
- Voz normalizada a -16 LUFS **antes** de misturar (o áudio do culto vem ~-24 LUFS; calibrar a trilha pela voz já normalizada, 15/11).
- Música de fundo **13 dB abaixo da voz**, medida separada com ebur128 (7 e 10 dB ficaram altos; 15 dB "quase não tem música").
- Abaixamento sob a voz leve (sidechain ratio 2,5). Cartão final: música baixa (~-21 a -22 LUFS) e fade de 1,4–2,5 s.

## De onde vem a música
| Opção | Quando | Cuidado |
|---|---|---|
| Louvor ao vivo do próprio culto | padrão para cortes de pregação (Otho 2 e 3) | sem risco de direitos; cena da banda só do mesmo instante |
| Áudio do próprio louvor (sem trilha) | cortes só de louvor/ministração | emendas com cruzamento de 0,3 s; conferir de fone pulo de acorde |
| Trilha própria `scripts/trilha_pad.py` | estilo IMG_4443 sem louvor | — |
| Faixa de estúdio enviada pelo Matheus (ex.: Fhop) | só quando ele pedir | faixa comercial: o Instagram pode silenciar; oferecer versão sem música |
- Perguntar a fonte da música antes de montar; nunca embutir faixa comercial por conta própria.

## Efeitos sonoros
- Ainda não usados nos Reels da igreja. Se um estilo pedir (ritmo rápido com flash), começar com whoosh e impacto discretos, abaixo da voz.

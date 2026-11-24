# Estilo de câmera e enquadramento — perfil Livres

Origem: vídeos aprovados de 10 a 17/11/2026 e erros registrados em `aprendizados.md`. Tendência, não regra (o estilo escolhido no cardápio manda).

## Enquadramento (material do culto: 1280x720, câmeras com troca no próprio feed)
- 9:16 tela cheia: recorte de 32% da largura, ampliado 2,7x. Bom para pregador parado no púlpito (Reforma, Otho 1).
- **Pregador que anda pelo palco:** usar janela 4:5 (45% da largura) ou pontos à mão a cada 1 s. Ponto a cada 2 s chegou atrasado (Otho 3).
- Seguir a cabeça pela cor de pele **falha** com luz azul de palco e pele escura (pegou a ministra ao lado e o guitarrista, Otho 2 e 3). Plano B confiável: `"cx_mao"` medido em quadros de 384 px com régua a cada 5%, pontos 0,3 s depois do segundo redondo.
- Plano aberto do feed ampliado vira borrão; trocar por cena da congregação ou usar o rosto em plano fechado de outro momento só se não tiver fala.
- Trecho fora de foco no feed (câmera ajustando): cobrir com cena da igreja.

## Movimento
- IMG_4443: zoom alternado 1,0 / 1,12 a cada troca de plano; punch de 7% assentando em 3% em 0,3 s na declaração final (Otho 1).
- Documentário: aproximação lenta e contínua de 1,02 a 1,09 no vídeo inteiro, sem punch (Otho 2 e 3).
- Estilo claro: seguir a cabeça suavizado (gaussiana ~0,3 s), troca de câmera detectada por diferença de quadro.

## Conferência obrigatória (antes de renderizar)
- Snapshot em 8–12 pontos, incluindo cada troca de câmera e cada b-roll. Conferir: rosto inteiro, título/legenda fora do rosto, nada fora de foco, rótulos no lugar.
- Só renderizar depois disso. Render custa ~8–10 min por minuto de vídeo; snapshot custa segundos.

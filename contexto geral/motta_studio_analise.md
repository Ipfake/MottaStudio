# Motta Studio: análise antes de construir (10/11/2026)

Comparação da especificação (`motta_studio_especificacao.md`) com o que já foi testado neste projeto e com as limitações deste computador e da rede da empresa. **Nada foi construído ainda.**

## O que já está comprovado (dá para reaproveitar)

| Parte da especificação | Já funciona aqui? | Onde |
|---|---|---|
| ffprobe, cortes, cor, loudness -16 LUFS e -1,5 dBTP, exportação H.264/AAC | ✅ Sim | Cortes dos Reels e vídeo de feed |
| Legendas ASS com destaque de palavra e animação de entrada | ✅ Sim (sincronia por bloco) | Reels |
| Layout vertical e reenquadramento fixo no pregador, com troca de câmera detectada | ✅ Sim (detecção de cena com ffmpeg) | Cortes 1 e 2 |
| Motion graphics: abertura, rótulos, legendas e tela final | ✅ Sim (HyperFrames) | Vídeo de feed |
| Capas e posts no sistema visual da igreja | ✅ Sim (Python/Pillow) | Carrosséis |
| Seleção de trechos pela transcrição, com contexto e sem tirar frase de contexto | ✅ Feita por mim, manualmente | Cortes e carrosséis |

## Bloqueios e riscos deste ambiente

1. **Transcrição local (faster-whisper):** **bloqueada hoje.** A rede da empresa barra o huggingface.co ("499 antivirus"), então o modelo não baixa. Sem isso não há sincronia por palavra. Saídas possíveis:
   - a TI libera o domínio ou entrega o arquivo do modelo;
   - rodar o estúdio em outro computador ou rede (por exemplo, um PC da própria igreja).
2. **IA de análise semântica:** precisa de um provedor, seja API paga ou modelo local.
   - Chave de API fica só no `.env`, que não entra no repositório, e **nunca é colada em chat**.
   - Modelo local pesado não roda bem aqui: a máquina tem cerca de 0,3 GB de RAM livre e 8 GB no total.
   - Quem paga, quem é o dono da conta e se o conteúdo dos cultos pode ir para um serviço externo são decisões da liderança e da TI.
3. **Hardware:** 8 GB de RAM, sem GPU NVIDIA e sem Docker. A transcrição de 2h na CPU leva bastante tempo, e o `docker-compose.yml` não roda aqui sem instalar o Docker.
4. **Rastreamento do pregador:** o OpenCV sem modelo de IA (detector de rosto clássico) é instável em palco escuro, com luz colorida e de perfil. Proposta: rastreamento simples com fallback para enquadramento central, como a própria especificação prevê.
5. **Qualidade da fonte:** o vídeo do culto que temos é 640x360. Recorte vertical de 9:16 amplia mais de 5 vezes e fica muito suave. Para Reels de qualidade, a gravação precisa vir em 1080p ou mais.
6. **Música:** a especificação já exige trilha licenciada. Atenção também às canções do louvor ao vivo, que podem ser silenciadas pelo Instagram.

## Pontos que conflitam com regras da empresa e da igreja

- **"Fluxo automático, sem etapa obrigatória de aprovação":** pela política da empresa, toda saída precisa de **revisão humana antes do uso**. Isso também vale para legendas, referências bíblicas e para a autorização de imagem das pessoas (LGPD). **Proposta:** o sistema gera tudo automaticamente, mas o status final é "PRONTO PARA REVISÃO", e alguém aprova no painel antes de publicar.
- **Dados pessoais:** rostos de membros e falas de culto são dados pessoais. É preciso definir quem acessa o painel e por quanto tempo os arquivos ficam guardados. Em caso de dúvida, consultar tecnologia@modecenter.com.br.

## Ajustes que recomendo na especificação

1. Separar "gerado automaticamente" de "aprovado para publicar", com o status `REVIEW` antes de `COMPLETED` (ou `APPROVED`).
2. Pensar na **IA de análise como sugestão**: pontuação e justificativa vão para o painel, e o texto das legendas vem sempre da transcrição.
3. Começar por um **MVP só com linha de comando**, sem FastAPI e sem React. O painel entra numa segunda fase.
4. Ter o vídeo do culto em melhor resolução como requisito de entrada, ou um aviso quando vier abaixo de 1080p.
5. **Usar o que já aprendemos** (`aprendizados.md`, `sistema_visual_livres.md`, `layouts_usados.md`) como base dos templates. Isso inclui a regra de não repetir o mesmo modelo em todas as peças.

## Fases sugeridas

| Fase | Entrega | Depende de |
|---|---|---|
| 0 | Decisões: provedor de IA, liberação do Whisper, onde roda e quem aprova | Liderança e TI |
| 1 | MVP em linha de comando: entrada, ffprobe, transcrição, seleção (sugestão), cortes 9:16, legendas, áudio, QC técnico | Whisper liberado |
| 2 | Banco SQLite, status, retomada e idempotência, capas e legendas de post | Fase 1 |
| 3 | API FastAPI e painel React "Motta Studio" com aprovação | Fase 2 |
| 4 | Rastreamento do pregador, multicâmera e motion graphics (HyperFrames) por template | Fase 3 |

## O que preciso do Matheus antes de começar
1. O **resto da especificação**: a seção 8 veio cortada.
2. **Provedor de IA** para a análise semântica, e quem é o dono da conta.
3. Se a TI libera o **huggingface.co**, ou em qual computador o estúdio vai rodar.
4. Se aceita o **status de revisão humana** antes de publicar.

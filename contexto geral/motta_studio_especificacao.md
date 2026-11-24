# Motta Studio: especificação (registrada em 10/11/2026)

Estúdio audiovisual automatizado para o Ministério Livres em Cristo. **Ainda não é para construir.** O Matheus pediu para registrar e planejar primeiro.
Resumo fiel do texto enviado pelo Matheus. A seção 8 chegou **cortada** no meio ("...as legendas ASS, os"). Falta receber o resto.

## Objetivo
Colocar a gravação de um culto numa pasta e o sistema fazer o resto:
- análise da gravação e transcrição da ministração;
- seleção dos melhores trechos e escolha automática dos cortes;
- edição profissional, legendas animadas, cor e áudio;
- capas, legendas de publicação e exportação pronta para o Instagram.

Não é "um script que recorta vídeos": precisa ser modular, escalável e com padrão de qualidade constante.

## Arquitetura
- **Python** é o orquestrador: tarefas, filas, arquivos e processos.
- **FFmpeg** é o motor de edição e renderização.
- **IA** faz a análise semântica e a seleção. É uma camada independente, com modelo configurável e trocável.
- Fluxo: entrada → orquestrador → análises (áudio, transcrição e fala, semântica, visual, legendas) → motor FFmpeg (cortes, zoom, cor, áudio, legendas, render) → controle de qualidade → conteúdo pronto (Reels, capas, legendas, Stories).
- Transcrição, vídeo, legendas e render devem rodar localmente. Não depender de API paga para tudo.

## Tecnologias
Python 3.12+, FFmpeg/FFprobe, faster-whisper, PySceneDetect, OpenCV, SQLite, FastAPI, React, Pydantic e legendas ASS.

## Estrutura do repositório (`motta-studio/`)
- **Raiz:** `CLAUDE.md`, `README.md`, `requirements.txt`, `.env.example`, `docker-compose.yml`.
- **`app/`:**
  - `main.py`, `config.py`, `database.py`;
  - `api/` (projects, videos, jobs, settings);
  - `core/` (orchestrator, pipeline, task_queue, file_manager, logger);
  - `analyzers/` (video, audio, scene_detector, speech_detector, transcript_analyzer, highlight_selector);
  - `ai/` (provider, prompts, sermon_analyzer, title_generator, social_copywriter);
  - `editing/` (editor, clip_builder, crop_engine, color_grading, audio_processor, subtitle_engine, motion_graphics, thumbnail_generator);
  - `rendering/` (ffmpeg_engine, profiles, render_queue, render_validator);
  - `quality/` (quality_control, audio, video, subtitle);
  - `models/` (project, video, clip, render).
- **`frontend/`:** React (src, components, pages, services).
- **`assets/`:** branding, fonts, overlays, transitions, backgrounds, audio.
- **`templates/`:** reels, worship, sermons, announcements, thumbnails.
- **`storage/`:** incoming, processing, projects, exports, cache, database.
- **`tests/`:** transcription, clips, render, quality. Mais a pasta `logs/`.

## Pipeline
1. **Recebimento:** vídeo em `storage/incoming`. O sistema detecta o arquivo, valida, roda o ffprobe (duração, resolução, FPS, codecs, áudio), cria o projeto no banco e inicia. O original fica intacto.
2. **Análise:**
   - transcrição com faster-whisper;
   - a IA lê a transcrição inteira, com contexto, e procura frases de impacto, ensinos bíblicos, reflexão, explicação de passagens, aplicação prática, perguntas provocativas, conclusões fortes e momentos emocionantes;
   - para cada trecho devolve tempos, tema, título sugerido, justificativa e pontuação (contexto, clareza, autonomia, relevância e qualidade técnica; não volume de voz).
3. **Seleção:** de 3 a 8 cortes (padrão 5), com duração ideal de 30 a 90 s (mínimo 20, máximo 120), vertical 9:16 em 1080x1920. Não forçar 5 se não houver momentos bons. Cada corte precisa ter começo, meio e fim, com segundos extras de contexto quando necessário.
4. **Edição visual:**
   - **Enquadramento:** horizontal para vertical seguindo o pregador, sem cortar cabeça nem rosto, e com enquadramento central quando não houver rastreamento confiável.
   - **Movimento:** zoom progressivo discreto, movimento de câmera simulado leve, cortes entre câmeras se houver e transições só quando necessárias.
   - **Cor:** exposição, balanço de branco, pele preservada e consistência entre os vídeos.
   - **Regra:** nada aleatório. Todo efeito precisa ter finalidade narrativa.
5. **Legendas:** sincronia por palavra, fonte moderna, texto branco com destaque em palavras importantes, sombra ou fundo discreto, animação de entrada, quebra inteligente e área segura. O texto vem da transcrição original: a IA sugere destaques, mas **nunca reescreve a fala**.
6. **Áudio:**
   - redução moderada de ruído, EQ vocal, compressão e limitador;
   - loudness em cerca de -16 LUFS, com true peak de -1,5 dBTP;
   - música instrumental só quando adequada e **só com licença ou autorização**.
7. **Capas e publicação (por corte):** capa, título, legenda do Instagram, referência bíblica (só quando identificada e confirmada), hashtags e chamada para ação. Seguir a identidade da IBMLC, sem criar logos nem referências fictícias.

## Banco (SQLite) e controle
- **Tabelas:** projects, videos, transcripts, scenes, highlights, clips, renders, templates, assets e jobs.
- **Status:** PENDING → ANALYZING → SELECTING → EDITING → RENDERING → QC → COMPLETED, mais FAILED com o erro registrado e possibilidade de retomada.
- **Idempotência:** se uma etapa falhar, não refazer o que já está pronto.

## Painel "Motta Studio"
- Identidade própria, com o subtítulo "MINISTÉRIO LIVRES EM CRISTO".
- Mostra contadores (projetos, Reels gerados, em processamento, concluídos) e o último processamento.
- Módulos: Projetos, Cortes, Templates e Configurações.
- Serve para acompanhar o processamento, ver os cortes, acessar os arquivos e alterar configurações.
- No texto original, o fluxo é automático e o painel é só de acompanhamento, sem aprovação obrigatória.

## Controle de qualidade (depois de cada render)
- **Verificações técnicas:** resolução 1080x1920, duração dentro dos limites, áudio presente e inteligível, legenda sincronizada e sem cortes, sem tela preta inesperada, pregador visível, MP4 válido e reprodução completa.
- **Correção:** se houver problema, corrige e renderiza de novo, com limite de tentativas. **Nada é marcado como concluído sem passar pelo controle.**
- **Controle semântico:** não publicar trecho com contexto insuficiente, referência bíblica duvidosa ou fala incompreensível.

## Perfil FFmpeg inicial (exportação)
`scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p`, libx264 preset medium com CRF 19, 30 fps, AAC 192k a 48 kHz e `+faststart`.
Os perfis de enquadramento inteligente, legendas ASS etc. continuam na parte do texto que veio cortada.

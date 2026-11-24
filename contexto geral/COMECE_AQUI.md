# COMECE AQUI: retomar o projeto Livres em outro computador

Guia para o Claude (e para o Matheus) continuar o trabalho de conteúdo da **Igreja Batista Ministério Livres em Cristo** (@igrejalivres_em_cristo, João 8.36) em qualquer computador (ou num chat novo). Atualizado em 17/11/2026.

> Primeira mensagem sugerida para o Claude no computador novo (pasta do projeto aberta):
>
> **"Leia `contexto geral/COMECE_AQUI.md` e depois `contexto geral/aprendizados.md` e `contexto geral/layouts_usados.md` antes de qualquer coisa. Siga as regras desses arquivos. Depois confira o ambiente (Python 3.12, ffmpeg, Node) e me diga o que falta instalar, sem instalar nada sem perguntar. Instale as minhas skills de edição copiando as pastas de `contexto geral/skills_claude/` para `~/.claude/skills/` (seção 5, item 7), mas me mostre antes se já existir alguma com o mesmo nome."**
>
> No **mesmo computador**, num chat novo, basta: **"Leia `contexto geral/COMECE_AQUI.md` (seção 6, o que está pendente) e `contexto geral/aprendizados.md`. Vamos continuar de onde paramos."**

---

## 1. Regras do Matheus (valem sempre)

1. **Todo arquivo .md** gerado vai para `contexto geral/`.
2. **Todo erro ou acerto** vai para `contexto geral/aprendizados.md`. Esse arquivo deve ser lido no início de qualquer tarefa.
3. **Não repetir layout.** Antes de criar uma peça, consultar e depois atualizar `contexto geral/layouts_usados.md`.
4. **Não migrar peças antigas.** O Matheus disse "é pra você aprender", não para refazer o que já existe.
5. **Fotos:**
   - Mostrar a folha de fotos escolhidas **antes** de montar a peça.
   - Escolher pelo critério fotográfico (sorriso, luz boa no rosto, nitidez, olhos abertos). Nunca rotular pessoas como bonitas ou feias.
   - Conferir a lista de **fotos vetadas** em `aprendizados.md` (pessoas que saíram da igreja).
   - Não repetir a mesma pessoa em dois slides do mesmo post.
6. **Texto:**
   - Frases de pregação sempre tiradas da transcrição.
   - **Não inventar slogan.** Usar só informação real: dia, horário, endereço.
   - Português claro, sem tradução literal de modelos em inglês ("admite uma pessoa" foi recusado).
7. **Visual:**
   - Sair do "dark": peças claras e quentes.
   - O Matheus espera **nível de agência**. Peça simples, com um elemento só, é reprovada.
8. **Não construir o Motta Studio** ainda (`motta_studio_*.md`).
9. **Harmonia entre os elementos:** bloco de texto centralizado (mesmo eixo, meio da altura), pesos equilibrados, margens iguais e nada encostando. Ver "REGRA DE HARMONIA" em `aprendizados.md`.
10. **Não repetir estilo de edição em vídeo** (legenda, ritmo, cor, transição). Consultar e atualizar `contexto geral/estilos_video_usados.md`.
11. **Post/arte: sempre buscar referência no Pinterest antes de criar** (Matheus, 19/11: "nunca mais faça post igual o primeiro"). Mostrar 2–3 direções a partir dos pins e só então montar. Nada de arte genérica "cara de IA" (fundo frio, uma fonte só, poucos elementos).

**Política da empresa (BMB Modecenter):**
- Não pedir senhas nem dados pessoais. Telefone só entra numa arte depois da confirmação de que é contato público autorizado.
- Toda entrega inclui o lembrete de revisão humana.
- Em caso de dúvida sobre LGPD, consultar tecnologia@modecenter.com.br.

## 2. Pessoas e nomes
- **Pastores:** Pr. Saulo Silva de Oliveira e Pra. Ana Paula Oliveira. Fotos em `membros da livres/pastor/` e `post inst/IMG_4449`.
- **Líderes da Rede Jovem:** Silas Roque e Laura Roque (`post inst/IMG_4450`).
- **Presbíteros:** Presb. Ronaldo (pregou "Deus tem um plano de redenção") e **Presb. Daniel Alves** (conduziu a Ceia; pregou "A urgência de uma reforma" em 12/11). Escrever sempre "Presb." com P maiúsculo e o nome completo na tag.
- **Endereço:** Rua Dr. Oswaldo Terra, nº 55, Centro, Valença.
- **Cultos:**
  - Quinta, 19h30: Culto Imersão.
  - Domingo, 18h.
  - Terça, 19h30–20h30: Sala de Oração.

## 3. Onde está cada coisa
| Pasta | Conteúdo |
|---|---|
| `contexto geral/` | Todos os .md: aprendizados, layouts, sistema visual, referências, fichas de cada peça e legendas |
| `scripts/` | **Todos os scripts Python** usados até aqui, mais as listas de fotos (.json) |
| `fontes/` | Outfit, Fraunces (itálica), Archivo (condensada) e DM Serif, todas com licença OFL |
| `base/` | Logo (IMG_9651 branca, 9652 preta, 9653 vermelha) e referências (`videos inst/`, prints) |
| `membros da livres/` | Fotos (`membro/`, `pastor/`, `presbítero/`) e o **export do Facebook** da igreja (cerca de 1.000 fotos) |
| `motion/` | Projetos HyperFrames dos vídeos (feed v2, Ceia, cortes "Deus tem um plano") |
| `post inst/` | Carrossel "É novo aqui" (`carrossel_novo_aqui_v2/` é o atual) e folhas de fotos para validar |
| `posts_agenda_semanal/versao_revista/` | Agenda semanal atual (capa de revista) |
| `Deus tem um plano/` | Ministração do Pr. Saulo: `cortes/` (5 Reels) e `arte_youtube/` (thumb v4 laranja e azul) |
| `videos_feed/` | Vídeos de feed (louvor + ministração, Ceia) |
| `presb_daniel_reforma/` | Pregação do Presb. Daniel: artes, `cortes/` (5 Reels), `cortes/estilo_novo/` e `cortes/editados/` (3 vídeos já cortados pelo Matheus, editados) |
| `convidado_otho/` | Convidado Otho Rodegheri: artes YouTube/feed, culto completo (2h23) + transcrição, `cortes/` (Reels com louvor de fundo), `_CLAUDE/` (transcrição limpa e JSON dos cortes) |
| `capa_youtube_2026/` | Capa do canal 2560x1440 (tema "O ano da glória de Deus") |
| `convocacao_assembleia/` | Convocação da Assembleia (versão 1920x1080) |
| `rede_jovem_conectados/` | Marca da Rede Jovem: versão final em `adesivo_v2/` (adesivo redondo) |
| `SMV/` | **Cliente à parte:** academia SMV360° (vídeo Novembro Azul, 4:3 e Reels) |

## 4. Peças atuais (última versão de cada)
- **Carrossel "É novo aqui na Livres?"**
  - Contínuo, 7 slides, em `post inst/carrossel_novo_aqui_v2/`.
  - Script: `scripts/posts_novo2.py`, com fotos em `scripts/fb_sel.json`.
  - Ficha em `carrossel_novo_aqui.md` e legenda em `legenda_novo_aqui.md`.
- **Agenda semanal "capa de revista"**
  - Em `posts_agenda_semanal/versao_revista/`.
  - Script: `scripts/agenda_revista.py`, com fotos em `scripts/agenda_fotos3.json`.
- **Reels "Deus tem um plano"**
  - Em `Deus tem um plano/cortes/`.
  - Scripts: `scripts/cortes_plano.py` + `scripts/comp_cortes_plano.py`, com dados em `scripts/cortes_plano.json`.
- **Thumb do YouTube**
  - v4 no modelo "Confia no Senhor", em `Deus tem um plano/arte_youtube/`.
  - Scripts: `scripts/thumb_plano4.py` e `scripts/recorte_saulo.py`.
- **Vídeos de feed**
  - Em `videos_feed/`.
  - Scripts: `scripts/edl_feed2.py` / `comp_feed2.py` / `edl_vertical.py` e `edl_ceia.py` / `comp_ceia.py` / `edl_vertical_ceia.py`.

**Como rodar:**
- Sempre a partir da raiz do projeto. Exemplo:
  ```bash
  py -3.12 scripts/posts_novo2.py . "post inst/carrossel_novo_aqui_v2" scripts/fb_sel.json
  ```
- As listas `.json` guardam caminhos **relativos à raiz do projeto**.

## 5. Preparar o computador novo
1. **Python 3.12:** usar `py -3.12`. O 3.15 não tem pacotes prontos.
   ```bash
   py -3.12 -m pip install pillow numpy opencv-contrib-python
   ```
2. **FFmpeg 9:** no PATH. Usar `-/filter_complex arquivo` (o `-filter_complex_script` foi removido).
3. **Node.js + HyperFrames:** dentro de `motion/`, rodar o comando abaixo. Ele recria o `node_modules`, que não precisa ir para o Drive. Depois, desligar a telemetria.
   ```bash
   npm install
   ```
   ```bash
   npx hyperframes telemetry disable
   ```
4. **Chrome** instalado: o HyperFrames usa o Chrome do sistema para renderizar.
5. **Rede da empresa:**
   - Bloqueia huggingface.co, então **não há Whisper**.
   - Sincronizar legenda com a transcrição do YouTube + `silencedetect`, conforme descrito em `aprendizados.md`.
   - O GitHub e o PyPI funcionam.
6. **Limitações do OpenCV instalado:** ele não traz os arquivos de detecção de rosto (haarcascade). Para seguir pessoas no vídeo, usar a **cor de pele** (ver `aprendizados.md`); com luz azul de palco ela falha, e o enquadramento vai à mão (`"cx_mao"`).
7. **Skills de edição (montadas em 17/11):** as skills ficam em `~/.claude/skills/` e **não vão junto com a pasta**. A cópia está em `contexto geral/skills_claude/` (`editar`, `edit-iniciar`, `edit-preparar`, `edit-trechos`, `edit-estilo`, `edit-montar`, `edit-entregar`, `fluxo-de-edicao`). No computador novo, copiar cada pasta para `C:\Users\<usuário>\.claude\skills\` e abrir um chat novo. Depois de mudar uma skill, copiar de volta para `skills_claude/` para manter as duas iguais.

## 4b. Peças de 12 a 17/11 (fichas em `contexto geral/`)
- **Presb. Daniel "A urgência de uma reforma":** `arte_reforma_daniel.md`, `cortes_reforma_daniel.md`, `legenda_cortes_reforma_daniel.md`.
- **Convidado Otho "Uma herança melhor":** `arte_convidado_otho.md` (cores da foto original), `legenda_convidado_otho.md`, `cortes_otho_heranca.md` (cortes com louvor de fundo).
- **Capa do YouTube 2026:** `capa_youtube_2026.md`. **Convocação da Assembleia:** `convocacao_assembleia.md`.
- **Rede Jovem "Conectados":** `rede_jovem_conectados.md` (histórico de versões; o Matheus gostou do adesivo redondo amarelo).
- **Academia SMV360° (outro cliente):** `smv_novembro_azul.md`.
- **Presb. Daniel "O amor leal de Deus" (19/11, aprovada v7):** `arte_amor_leal_daniel.md` (stories + telão, `post inst/amor_leal_daniel/`). Padrão de foto de pregador: foto inteira sem recorte, como a Reforma A.
- **Dra. Bia (cliente à parte, 19/11):** `bia_3_caracteristicas.md` (vídeo v3 entregue, aguardando aprovação).

**Estilos de vídeo aprovados (ver `aprendizados.md`):**
- Reels "estilo novo" (referência `base/videos inst/IMG_4443.MP4`): abertura com tipografia animada, flash P&B, legenda marca-texto, zoom alternado, trilha própria (`scripts/trilha_pad.py`) **13 dB abaixo da voz normalizada**.
- Scripts principais: `cortes_prontos.py` (vídeo já cortado), `corte_culto_louvor.py` (pregação + louvor de fundo + cenas da banda), `comp_cortes_4443.py` (legenda/abertura/títulos/cartão).

**Fluxo de edição (17/11, montagem concluída):** para editar vídeo, digitar **`/editar`** (skill mestra). Ela mostra a etapa e chama `edit-iniciar → edit-preparar → edit-trechos → edit-estilo → edit-montar → edit-entregar`. Perfis em `contexto geral/perfis/livres/` e `perfis/smv/`; caderno da montagem em `montagem.md`; estilos já usados em `estilos_video_usados.md` (**não repetir estilo**). `scripts/ver.py` (estado do vídeo) ainda não existe: a `edit-iniciar` escreve no primeiro vídeo novo. Para mudar o fluxo: `/fluxo-de-edicao`.

**Vídeos do Otho (17/11, aprovados):** em `convidado_otho/cortes/`: corte 1 v2 (música Fhop), louvor da ministra, cortes 2 e 3 (documentário + karaokê). Fichas em `cortes_otho_heranca.md` e `montagem.md`. Script novo `emendar_trechos.py`; `corte_culto_louvor.py` e `comp_cortes_4443.py` ganharam `musica`, `broll`, `refs`, `estilo: documentario`, `seguir`/`cx_mao`.

## 6. Pendências abertas
- ~~Cortes 2 e 3 do Otho~~ **feitos e aprovados em 17/11** (estilo documentário + karaokê; `convidado_otho/cortes/`). Corte do louvor da ministra também aprovado. Corte 1 v2 (música Fhop) entregue; sem resposta explícita sobre ele.
- **Montagem do fluxo (`/fluxo-de-edicao`):** continuar de `contexto geral/montagem.md` — juntar o perfil (Livres e SMV, com cardápio de estilos) e propor o plano de etapas das skills.
- **Arte do Otho:** dia e horário não informados (fora da arte e entre colchetes na legenda).
- **Rede Jovem:** escolher o fundo da foto de perfil (azul-marinho ou vermelho) e validar com Silas e Laura; o amarelo é cor só da Rede Jovem.
- **SMV360°:** pedir a logo em alta resolução/vetor (a atual tem 225x225).
- **Thumb do YouTube:** o Matheus ainda não escolheu entre a v4 laranja e a azul.
- **Carrossel e agenda:** a validadora ainda vai revisar as fotos (critério fotográfico).
- **Agenda:** confirmar a data da feijoada (14/11) e os horários antes de postar.
- **Motta Studio:** não construir. A seção 8 da especificação veio cortada.
- **Uso de imagem (LGPD):** sempre confirmar a autorização, principalmente de crianças.

## 7. Observação sobre o Drive (LGPD)
A pasta tem fotos de membros, crianças, o export do Facebook da igreja e telefones autorizados. Mantenha o compartilhamento do Drive **restrito**. Se a pasta for para um Drive corporativo, confirme com o Departamento de Tecnologia (tecnologia@modecenter.com.br) se é o local adequado.

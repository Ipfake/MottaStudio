# MottaStudio

Produção de conteúdo visual (posts, artes, Reels e vídeos de feed) feita com scripts Python, FFmpeg e HyperFrames. O cliente principal é a **Igreja Batista Ministério Livres em Cristo**. Os clientes à parte são a **academia SMV360°** e a **Dra. Bia**.

> **Repositório privado.** Ele tem fotos de membros e um export de rede social da igreja, que são dados pessoais protegidos pela LGPD. Não torne o repositório público e só dê acesso a quem precisa. Em caso de dúvida, fale com o Departamento de Tecnologia: tecnologia@modecenter.com.br.

## Comece por aqui

Antes de qualquer tarefa, leia nesta ordem:

1. [`contexto geral/COMECE_AQUI.md`](contexto%20geral/COMECE_AQUI.md): regras do projeto, onde está cada coisa e o que está pendente.
2. [`contexto geral/aprendizados.md`](contexto%20geral/aprendizados.md): erros e acertos registrados. Leitura obrigatória.
3. [`contexto geral/layouts_usados.md`](contexto%20geral/layouts_usados.md) e [`contexto geral/estilos_video_usados.md`](contexto%20geral/estilos_video_usados.md): o que já foi usado, para não repetir.

## Estrutura

| Pasta | Conteúdo |
|---|---|
| `contexto geral/` | Toda a documentação: regras, aprendizados, sistema visual, fichas e legendas de cada peça, perfis e skills do Claude |
| `scripts/` | Scripts Python que geram as peças e listas de fotos (`.json`) |
| `motion/` | Projetos HyperFrames (Node.js) das animações e dos vídeos |
| `fontes/` | Fontes com licença OFL (Outfit, Fraunces, Archivo, DM Serif) |
| `base/` | Logos e referências visuais |
| `membros da livres/` | Fotos de membros e o export do Facebook (dados pessoais) |
| `post inst/`, `posts_*/` | Posts e carrosséis do Instagram |
| `Deus tem um plano/`, `presb_daniel_reforma/`, `convidado_otho/`, `cortes_ministracao/` | Artes e cortes de pregações |
| `videos_feed/`, `Tabernaculos/` | Vídeos de feed e de eventos |
| `capa_youtube_2026/`, `convocacao_assembleia/`, `rede_jovem_conectados/` | Peças avulsas |
| `SMV/`, `BIA/` | Clientes à parte |

## Ambiente

1. **Python 3.12** (use `py -3.12`):
   ```powershell
   py -3.12 -m pip install pillow numpy opencv-contrib-python
   ```
2. **FFmpeg** no `PATH`.
3. **Node.js e Google Chrome** para o HyperFrames. Dentro de `motion/`:
   ```powershell
   npm install
   ```
   ```powershell
   npx hyperframes telemetry disable
   ```
4. **Skills de edição do Claude:** copie as pastas de `contexto geral/skills_claude/` para `~/.claude/skills/`. Para editar vídeo, use o comando `/editar`.

Rode os scripts **sempre a partir da raiz do repositório**, porque as listas `.json` guardam caminhos relativos a ela. Exemplo:

```powershell
py -3.12 scripts/posts_novo2.py . "post inst/carrossel_novo_aqui_v2" scripts/fb_sel.json
```

## O que não está no Git

O [`.gitignore`](.gitignore) deixa de fora os arquivos grandes, que passam do limite de 100 MB do GitHub, e o que pode ser recriado:

- vídeos e áudios (`.mp4`, `.mov`, `.mp3`, `.wav` etc.), cerca de 19 GB;
- arquivos `.zip` e `.npy`;
- `node_modules/` (recrie com `npm install`) e `__pycache__/`;
- arquivos `.env`.

Por isso, vídeos brutos, renders e cortes **não vêm junto** ao clonar o repositório. Guarde-os em um armazenamento à parte (Drive ou OneDrive corporativo) e copie-os para as mesmas pastas antes de rodar os scripts de vídeo.

## Regras principais

- Toda peça passa por **revisão humana** antes de ser publicada.
- Não invente textos: frases de pregação vêm da transcrição, e dados como dia, horário e endereço precisam ser reais.
- Confirme a autorização de uso de imagem antes de publicar fotos de pessoas, principalmente de crianças.
- Não inclua senhas, tokens nem dados pessoais (telefone, e-mail, CPF) em arquivos do repositório.

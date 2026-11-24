---
name: edit-iniciar
description: "Abre um vídeo novo para edição: confere a pasta do culto/vídeo, escolhe o perfil (Livres ou SMV360°), organiza o pedido do Matheus e cria o estado do vídeo. Use em /edit-iniciar, quando o Matheus trouxer um culto, pregação ou vídeo novo para cortar."
---

# edit-iniciar

Abre o projeto e organiza o pedido. Não analisa vídeo nem escolhe trechos.

- **Lê:** a pasta do vídeo, `contexto geral/COMECE_AQUI.md` §1 e §6 (pendências), `contexto geral/aprendizados.md`, `contexto geral/estilos_video_usados.md`.
- **Escreve:** `<pasta>/_CLAUDE/projeto.json`, `<pasta>/_CLAUDE/pedido.md`.
- **Próximo passo:** `/edit-preparar`

## Passo a passo
1. **Pasta:** o padrão do Matheus é uma pasta por culto/evento na raiz (ex.: `convidado_otho/`, `presb_daniel_reforma/`) com o vídeo, a transcrição colada do YouTube (`.txt`), `_CLAUDE/` (dados do Claude) e `cortes/` (entregas). Se faltar `_CLAUDE/` ou `cortes/`, perguntar se pode criar (vazias). Se `projeto.json` já existir: não sobrescrever; mostrar o status e perguntar se é só para atualizar o pedido.
2. **Perfil:** perguntar se é **Livres** ou **SMV360°** quando não for óbvio pela pasta. Gravar em `perfil`.
3. **Pedido:** "Me conta do jeito que vier: o que você quer desse vídeo (quantos cortes, sobre o quê, música, prazo)?" Organizar sem inventar, com as palavras dele, em `pedido.md` (sobre o vídeo · o que ele pediu · observações por etapa). Pessoas citadas: conferir grafia e cargo em `COMECE_AQUI.md` §2 (ex.: "Presb. Daniel Alves").
4. **Estado:** criar `projeto.json` com `projeto`, `perfil`, `pasta`, `video` (arquivo principal), `transcricao_youtube` (se houver), `etapas` (todas `pendente`, esta `concluido`), `cortes` (lista vazia: cada corte terá `id`, `json`, `estilo`, `entrega`, `status`) e `pendencias`.
5. **Script de estado (só na primeira vez de todas):** se `scripts/ver.py` não existir, escrever conforme a seção 2 das regras comuns (status, bloco, --set, --etapa, --pendencia, --resolver), testar neste vídeo e anotar o uso aqui.
6. **Encerrar:** dizer o que falta para a próxima etapa (vídeo na pasta, transcrição colada do YouTube) e sugerir `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Não inventar slogan, tom ou público que o Matheus não disse.

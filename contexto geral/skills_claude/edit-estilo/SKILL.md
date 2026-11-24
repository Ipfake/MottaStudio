---
name: edit-estilo
description: "Escolhe o estilo de legenda e o jeito de editar da série de cortes (sem repetir os últimos vídeos) e a música de fundo, mostrando 2–3 prévias num quadro real antes de montar. Use em /edit-estilo, após a edit-trechos, ou quando o Matheus disser que quer um estilo novo."
---

# edit-estilo

Decide **como** a série vai parecer, antes de gastar render. Não monta vídeo.

- **Lê:** `contexto geral/perfis/<perfil>/cardapio-estilos.md`, `identidade.md`, `estilo-som.md`, `contexto geral/estilos_video_usados.md`, os JSONs dos cortes.
- **Escreve:** `estilo` e `musica` no estado e em cada `_CLAUDE/<id>.json`; prévias em `motion/previas_<projeto>/`.
- **Próximo passo:** `/edit-montar`

Se a `edit-trechos` não estiver `concluido` (ou `nao_precisa`), pare e sugira terminá-la.

## Ofício
- **Regra do Matheus: não repetir estilo.** Olhar as últimas linhas de `estilos_video_usados.md` e propor só combinações que não saíram recentemente. Cortes da mesma série dividem o estilo.
- **Prévia em quadro parado, 2–3 opções lado a lado** no mesmo quadro real do corte (a frase-chave dele), com etiqueta "A · nome". Fazer como HTML no HyperFrames (`snapshot`), não por descrição. Foi assim que a escolha saiu de primeira em 17/11.
- Conferir a prévia antes de mostrar: nada encostando na borda, texto fora do rosto (regra de harmonia).
- **Música:** perguntar a fonte junto com o estilo (louvor ao vivo do culto · áudio do próprio louvor · trilha própria · faixa que ele mandar). Faixa comercial: avisar do risco no Instagram.
- Estilo que ainda não existe nos scripts: avisar que a primeira montagem leva mais tempo (programar + testar).

## Passo a passo
1. Status. Ler o registro de estilos usados.
2. Escolher 3 combinações diferentes entre si e não usadas; montar a prévia; conferir; enviar a imagem ao Matheus.
3. Perguntar estilo + música numa pergunta só (opções com 1 linha de descrição).
4. Gravar a escolha. Marcar `concluido`, sugerir `/clear` e `/editar`.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- Identidade fixa (cores, fontes, cartão final) não entra na variação.

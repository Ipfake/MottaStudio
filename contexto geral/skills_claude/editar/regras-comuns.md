# Regras comuns das skills edit-*

Lidas uma vez por sessão por todas as skills de edição do Matheus. Mudou uma regra geral? Mude aqui, não em cada skill.

- **Raiz do projeto (ferramentas):** `C:\Users\matheus.ferreira\Documents\video BMB` — rodar tudo a partir dela.
- **Scripts:** `scripts/` · **Python:** `py -3.12` (o 3.15 não tem pacotes) · **FFmpeg 9:** `-/filter_complex arquivo` (o `-filter_complex_script` saiu) · **HyperFrames:** `motion/` (`npx --prefix <motion> hyperframes …`, 2 workers: pouca RAM).
- **Perfis:** `contexto geral/perfis/livres/` e `contexto geral/perfis/smv/`. O perfil vem do estado do vídeo.
- **Contexto:** antes de qualquer etapa, ler `contexto geral/aprendizados.md` (é o caderno geral) e respeitar `contexto geral/COMECE_AQUI.md` §1.

## 1. Conversa e segurança
- Português, curto. O Matheus edita vídeos da Igreja Livres em Cristo e da academia SMV360° (cliente à parte: nunca misturar identidades).
- Nunca mover, renomear ou apagar arquivos do projeto. Tudo o que o Claude gera fica em `<pasta do vídeo>/_CLAUDE/` (dados) e `motion/<projeto>/` (composição). Entregas em `<pasta do vídeo>/cortes/`.
- Nunca sobrescrever um vídeo entregue: versão nova (`_v2`, `_v3`).
- Todo arquivo `.md` (fichas, legendas) vai para `contexto geral/`.
- Toda entrega lembra: **revisão humana antes de postar** e **autorização de uso de imagem (LGPD)**, principalmente de crianças. Nunca colocar telefone ou dado pessoal sem confirmação.
- Rede da empresa: huggingface bloqueado (sem Whisper). GitHub e PyPI funcionam.

## 2. Estado do vídeo sem ler inteiro
Cada vídeo tem `_CLAUDE/projeto.json`. Ler e mudar sempre por `py -3.12 scripts/ver.py <pasta>`:
- `status` (etapas, pendências, alertas) · `<bloco>` (resumo de um bloco) · `--set <caminho> <valor>` · `--etapa <etapa>=<status>` · `--pendencia <etapa> "<texto>"` · `--resolver <id>`.
- Se `scripts/ver.py` ainda não existir, a `edit-iniciar` escreve na primeira vez (modelo: `~/.claude/skills/fluxo-de-edicao/modelos/estado-do-video.md`).
- Status: `pendente`, `em_andamento`, `aguardando_aprovacao`, `concluido`, `nao_precisa`.
- Os JSONs de corte (`_CLAUDE/<id>.json`) são a fonte da verdade de cada corte; mudar sempre por Python e imprimir o valor depois (sed em JSON já falhou).

## 3. Conferir antes de confiar (o que mais custou tempo na fase de teste)
- **Prévia barata antes de trabalho caro:** quadro parado (snapshot) antes de base; base conferida antes de render. Nunca encadear render sem olhar os snapshots.
- Snapshots em 8–12 pontos: cada troca de câmera, cada b-roll, abertura e final. Conferir rosto inteiro, texto fora do rosto e das bordas, foco, rótulos no lugar.
- Medir posições em quadros de 384 px com régua a cada 5% (miniatura pequena errou 15%).
- Prazos: dizer o tempo realista **incluindo conferência e uma correção**; avisar na hora quando esticar. Render ≈ 8–10 min por minuto de vídeo; base ≈ 6–9 min.
- Render e tarefas longas em segundo plano; não rodar duas bases pesadas ao mesmo tempo.

## 4. Caderno de aprendizados
- O caderno é `contexto geral/aprendizados.md` (único para todos os vídeos, por decisão do Matheus: "todo erro ou acerto vai para lá").
- Anotar na hora, na seção do tema, toda correção, elogio ou preferência que vale para outros vídeos. Ajuste só daquele vídeo ("tira essa frase") não entra. Na dúvida: "(talvez só deste vídeo)".
- Anotar não é mudar as skills: elas só mudam quando o Matheus pedir (`/editar aprendizados`).

## 5. Não repetir estilo
- Cada vídeo novo troca legenda e jeito de editar: `contexto geral/perfis/<perfil>/cardapio-estilos.md` + registro em `contexto geral/estilos_video_usados.md`. Cortes da mesma série podem dividir o estilo.

## 6. Ponto salvo e fechar uma etapa
- **Ponto salvo:** etapa terminada, revisões aplicadas, arquivo gerado. Só aí sugerir `/clear` e `/editar`.
- **Pendência:** pedido não aplicado vai para o estado na hora (`--pendencia`).
- **Fechar:** marcar `concluido`, dizer quantos aprendizados foram anotados, sugerir `/clear` e `/editar`.

## 7. Aplicar os aprendizados (quando o Matheus pedir)
1. Ler as entradas novas do `aprendizados.md` desde a última aplicação (marcador `<!-- aplicado até dd/mm -->` no fim do arquivo).
2. Propor onde cada uma entra: gosto → perfil (`identidade.md`, `estilo-*.md`, `cardapio-estilos.md`); ofício → skill da etapa; geral → este arquivo.
3. O Matheus filtra. Gravar só o aprovado (mostrar antes as mudanças maiores) e atualizar o marcador.

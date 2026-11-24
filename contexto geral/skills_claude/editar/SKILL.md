---
name: editar
description: "Ponto de entrada das skills de edição de vídeo do Matheus (Reels, cortes de pregação, louvor e vídeos de feed da Igreja Livres em Cristo; vídeos da academia SMV360°): mostra onde o vídeo está (etapas, pendências, alertas) e abre a skill da etapa certa. Também aplica os aprendizados (/editar aprendizados). Use em /editar, ao começar ou retomar um vídeo, depois de um /clear, ou quando o Matheus perguntar em que pé está um vídeo."
---

# editar

Fluxo: edit-iniciar → edit-preparar → edit-trechos → edit-estilo → edit-montar → edit-entregar

Antes de tudo, leia `regras-comuns.md` (nesta pasta), uma vez por sessão.

## /editar
1. **Qual vídeo:** pergunte a pasta do vídeo se não estiver clara (ex.: `convidado_otho/`). Sem `_CLAUDE/projeto.json` nela, diga que o vídeo ainda não foi iniciado e ofereça a `edit-iniciar`.
2. **Status:** `py -3.12 scripts/ver.py <pasta> status`. Mostre curto: etapas, cortes já entregues, pendências, alertas.
3. **Próximo passo:** diga qual é e pergunte se segue. Com o "sim", abra a skill da etapa e siga as instruções dela.
   - Etapa aguardando revisão: continuar nela, nunca pular.
   - Alerta de algo desatualizado (ex.: trecho mudou depois da montagem): mostrar primeiro e esperar a decisão.
   - Vários cortes no mesmo vídeo: as etapas trechos/estilo valem para a série; montar e entregar vão corte a corte (o 1º primeiro, para o Matheus aprovar o estilo antes dos outros).
   - **SMV com vídeo já cortado:** `edit-trechos` = `nao_precisa`.
4. **Uma etapa por vez.** Não encadear etapas sozinho e não dar `/clear` (isso é sempre do Matheus).
5. **Modelo:** lembrar numa linha o modelo sugerido (iniciar/preparar: leve; trechos, estilo e montar: o mais capaz; entregar: intermediário).

## /editar aprendizados
Siga a seção 7 das regras comuns.

## Regras
- Não editar vídeo nem rodar scripts de etapa: isso é das skills de cada etapa.
- Nunca mover, renomear ou apagar arquivos do projeto.

---
name: edit-trechos
description: "Escolhe os trechos dos cortes (pregação, ministração no louvor, Ceia) pelo texto da transcrição, mede as bordas reais da fala no espectrograma e monta a lista para o Matheus aprovar. Use em /edit-trechos, após a edit-preparar, ou quando ele pedir 'faz uns cortes' de um culto."
---

# edit-trechos

Decide **o que** vai em cada corte. Não escolhe estilo, não monta vídeo.

- **Lê:** `_CLAUDE/transcricao_limpa.txt`, `_CLAUDE/mapa.md`, `_CLAUDE/pedido.md`, `contexto geral/perfis/<perfil>/estilo-cortes.md`.
- **Escreve:** `_CLAUDE/<id>.json` por corte (`id`, `titulo`, `video`, `ini`, `fim`, `extra`, `linhas`, `destaque`; ou `trechos` quando emendar), lista no estado (`cortes`).
- **Próximo passo:** `/edit-estilo`

Se a `edit-preparar` não estiver `concluido`, pare e sugira terminá-la.

## Ofício
- **Ler por frase, decidir por frase.** Cada corte: 60–90 s, começa numa frase que funciona sozinha (gancho) e termina numa conclusão. Nunca cortar no meio da frase.
- **Fidelidade:** frase sempre da transcrição; sem sensacionalismo, sem tirar de contexto. Evitar recado interno e assunto sensível. Corrigir na `linha` só erro óbvio da transcrição, e listar para conferência.
- **Fala com banda por baixo:** silencedetect não acha pausa. Bordas pelo **espectrograma numpy** do canal central (fala = harmônicos curvos; música = linhas retas): começar e terminar numa pausa real. Janela de 4–5 s, régua a cada 0,5 s.
- **Um trecho contínuo** é o mais seguro. Emendar (ex.: ministração com pausas cantadas): `scripts/emendar_trechos.py` — imagem em corte seco, áudio com cruzamento de 0,3 s; os tempos de `linhas`, `planos` e `broll` passam a ser da linha emendada (o script imprime onde começa cada trecho).
- **Tempos das linhas:** usar o tempo do YouTube; a primeira linha de cada trecho emendado ~0,4 s antes do início medido (o script soma +0,5 s quando não acha pausa).
- **Música do culto (se o estilo usar):** anotar já o tempo do louvor candidato (ex.: "De que vale ter tudo", 53:09) e se tem trecho suave.

## Passo a passo
1. Status.
2. Propor a lista: para cada corte, tempo, a frase de abertura e a de fechamento (texto real), duração, e o que foi evitado de propósito. **Mostrar e esperar aprovação** antes de medir bordas.
3. Medir bordas no espectrograma; gravar os JSONs.
4. Resumo curto (tabela de cortes, termos a conferir). Marcar `aguardando_aprovacao`.

## Revisão e aprovação
Ajustar só o que ele citar. Aprovado: `concluido`, anotar aprendizados no `aprendizados.md`, sugerir `/clear` e `/editar`. Se um trecho mudar depois da montagem, avisar que aquele corte precisa ser remontado.

## Regras comuns
Antes de começar, leia `~/.claude/skills/editar/regras-comuns.md` (uma vez por sessão).

## Regras
- Nunca mover, renomear ou apagar arquivos do projeto.
- JSON só por Python.

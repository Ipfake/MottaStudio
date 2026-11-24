# Cardápio de estilos — perfil Livres

**Regra do Matheus (17/11/2026): cada vídeo novo troca a legenda e o jeito de editar.** Este cardápio é o repertório; o registro do que já saiu está em `contexto geral/estilos_video_usados.md`. Antes de editar: escolher uma combinação não usada recentemente, mostrar a **prévia em quadro parado** com 2–3 opções e só montar depois da escolha. Cortes da mesma série podem dividir o estilo.

## Estilos já prontos nos scripts (testados e aprovados)
| Nome | Legenda | Jeito da edição | Como ligar | Aprovado em |
|---|---|---|---|---|
| **IMG_4443** | marca-texto (caixa azul, chave em caixa vermelha); abertura que surge do desfoque com itálica vermelha | zoom alternado 1,0/1,12, punch na declaração, trilha ou música por baixo, b-roll da congregação | `comp_cortes_4443.py` (padrão) | Reforma v2, Otho 1 v2, louvor da ministra |
| **Documentário** | karaokê (frase em branco 42%, palavra falada acende, chave com sublinhado vermelho) | janela 4:5 entre faixas pretas, linha "SÉRIE · PREGADOR" no alto, cor quente dessaturada, aproximação lenta contínua, plano longo | `"estilo": "documentario"` no JSON | Otho 2 e 3 (17/11) |
| **Estilo claro** | 1–3 palavras no meio, chave grande em Fraunces itálica | 9:16 seguindo a cabeça, cor clara com grão, gancho nos 3 s | `cortes_plano.py` + `comp_cortes_plano.py` | Deus tem um plano, Reforma v1 |
| **Feed cinético** | frase gigante Archivo (branco/vermelho) + legenda pequena | 16:9, cortes 1,5–3 s, flashes P&B, voz sobre b-roll | `edl_feed2.py` + `comp_feed2.py` | feed v2, Ceia |

## Ainda não feitos (a programar na primeira vez que forem escolhidos)
- **Palavra gigante + ritmo rápido** (prévia B de 17/11): uma palavra por vez em Outfit 900 ~150 px com a sílaba final vermelha, cor viva, flash branco e zoom-blur nas trocas.
- **P&B cinema** (prévia C de 17/11): preto e branco, legenda Fraunces itálica pequena tipo filme, cor volta só na frase principal.
- Vazado + cheio; nota de papel; empilhada lateral; tela dividida (pregador + igreja); vídeo em moldura sobre fundo azul; abertura e fechamento só com tipografia. Detalhes em `estilos_video_usados.md`.

## O que nunca muda
Identidade (`identidade.md`), cartão final, nível de áudio (`estilo-som.md`) e as regras de conferência (`estilo-camera.md`).

# Perfil SMV360° (academia, cliente à parte da igreja)

Origem: um vídeo só (Novembro Azul, 16/11/2026, `smv_novembro_azul.md`). Perfil inicial: cresce a cada vídeo novo. **Nunca misturar com a identidade da Livres** (sem logo, cartão ou @ da igreja).

## Identidade
| Item | Valor | Origem |
|---|---|---|
| Fundo da marca | azul-marinho `#0B1C3A` | logo enviada |
| Destaque | azul claro `#5DB7FF` (palavra-chave) | vídeo Novembro Azul |
| Fontes | Archivo 900 (palavras-batida gigantes), Outfit 800 (frases), Outfit fina espaçada (slogan) | idem |
| Assinatura | logo SMV360° animada (símbolo gira com brilho, nome e "SUA MELHOR VERSÃO" sobem, reflexo de luz) | idem |
| Pendente | **logo em alta resolução ou vetor** (a atual tem 225x225) | — |

## Formato e edição
- O material costuma chegar **já cortado e com música**: o trabalho é texto, ritmo e assinatura, não cortes.
- Formato: perguntar, oferecendo "manter o original" (ele preferiu 4:3 ao 9:16 recortado em 16/11).
- Cor: não mexer na cor original do vídeo.
- Texto: exatamente o roteiro enviado; palavras-batida no ritmo da música; uma frase por corte de cena; `text-wrap: balance`.
- Scripts: `smv_comp.py` (composição, `FORMATO=43` para 4:3) e `smv_base_vertical.py` (recorte 9:16 por saliência + correção à mão).

## Variação
A regra de não repetir estilo também vale aqui. Registrar cada vídeo da SMV em `estilos_video_usados.md` com "(SMV)" no nome.

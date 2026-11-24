# Marca / foto de perfil — Rede Jovem "Conectados" (14/11/2026)

O Matheus pediu para refazer a arte antiga (selo preto e laranja com fonte pincel, montanhas, nome completo da igreja e "Ano da Glória de Deus 2026"): achou "horrível".

> **Revisão humana obrigatória antes de usar.** Validar com os líderes da Rede Jovem (Silas e Laura Roque).

## Problemas da arte antiga (não repetir)
- Cinco blocos de texto: some tudo no tamanho de foto de perfil (~110 px).
- Fonte pincel genérica e montanhas sem relação com o tema; laranja/preto fora da identidade da Livres.
- Tema do ano dentro do logo: vence em 2027.

## Opções criadas (pasta `rede_jovem_conectados/`, 1080x1080)
- **A — Símbolo:** anel "C" aberto off-white com cruz vermelha dentro e um ponto vermelho na abertura ("conexão"); "CONECTADOS" em Archivo condensada 900; "REDE JOVEM · LIVRES" azul-claro. Fundo azul-marinho.
- **B — Palavra:** "CONEC / TADOS" empilhado gigante, o T vira cruz azul-marinho (mesma espessura da haste das letras); "REDE JOVEM" no alto. Fundo vermelho.
- **C — Selo:** círculo azul-marinho com texto circular "REDE JOVEM • IGREJA LIVRES EM CRISTO", cruz vermelha, "CONECTADOS" e "JOÃO 8.36". Moldura off-white.
- Comparação no tamanho real de perfil: `comparacao_opcoes.png`.
- Script: `scripts/rede_jovem_conectados.py`.

**Resultado da v1: reprovada ("tá horrível").** Vetor chapado com cara de logo corporativo não serve. O Matheus pediu para seguir a Abba Pai e pesquisar no Pinterest.

## v2 — modelo Abba Pai (14/11)
- Pesquisa no Pinterest (logado pelo Matheus no navegador do app): logo da Abba Pai = "AB / BA" empilhado em serifada de alto contraste creme, "PAI" pequeno espaçado (ou itálico entre as linhas, na versão com leão), sobre foto quente e escura com granulação. Outras referências: Elevate Youth, IDENTIDADE (Daniel 1.8), MARANATA/MRNT.
- **A (escuro):** "CONEC / TADOS" em Bodoni MT Bold creme, "REDE JOVEM" espaçado, "IGREJA LIVRES EM CRISTO" miúdo no rodapé; fundo = foto das mãos levantadas (`Fotos_495368702741223/1421939020084182.jpg`, sem rostos, já aprovada na arte da oferta) em tom âmbar escuro com vinheta e grão.
- **B (dourado):** igual, com "rede jovem" em Fraunces itálica branca sobreposto entre as linhas (como o "pai" da Abba com leão); fundo mais dourado.
- Arquivos: `rede_jovem_conectados/conectados_v2_A_escuro.jpg`, `conectados_v2_B_dourado.jpg`, `comparacao_v2.png`. Script: `scripts/rede_jovem_conectados_v2.py`.

**Resultado da v2: "não sei, vc tem capacidade de coisa melhor"** — correta, mas com cara de modelo pronto (fonte de sistema, palavra partida, foto + texto) e sem conceito próprio.

## v3 — sistema de marca (14/11)
- **Conceito:** "Conectados" em Fraunces itálica Black macia (SOFT 100, WONK 1); o "t" é uma cruz vermelha inclinada no ângulo da itálica (Cristo no centro da conexão); uma linha vermelha contínua, afinando nas pontas, liga a primeira à última letra por baixo. Apoio "REDE JOVEM" e "IGREJA LIVRES EM CRISTO" em Archivo extra-larga (largura 125) bem espaçada.
- **Peças** (`rede_jovem_conectados/v3/`): `marca_principal_clara.png`, `marca_principal_negativa.png`, `foto_perfil_instagram.png` (selo azul-marinho com texto circular "REDE JOVEM ✦ CONECTADOS" e monograma "C" + cruz), `aplicacao_foto_1080x1350.jpg` (marca creme sobre a foto quente das mãos, modelo Abba Pai), `painel_marca_conectados.png` (tudo + paleta), `conferencia_perfil.png`.
- **Paleta:** azul-marinho #0E2142, azul #1E4D8C, vermelho #E22B2A, creme #F6EEDE.
- Script: `scripts/rede_jovem_marca_v3.py`.

**Resultado da v3: "as que vc ta fazendo ta ficando feia".** Pediu referência na logo da igreja, mas logo depois disse "não precisa ser igual, quero algo legal". A tentativa com os cravos da logo cruzados ficou ruim (cruz torta, texto vazando o anel) e foi descartada (`logo_familia_livres/`, não usar).

## v4 — ADESIVO / STREETWEAR (escolhido pelo Matheus entre 4 estilos do Pinterest, 14/11)
- Refs: "YOUTH" no oval amarelo, "Revive Youth", "Fuego Youth".
- **Adesivo oval:** "CONECTADOS" em Archivo 900 condensada deformada para preencher o oval (envelope), contorno de carimbo, cruz que rompe o contorno no alto, etiqueta "rede jovem" em Fraunces itálica Black com contorno branco atravessada embaixo, brilhos de 4 pontas, borda branca de adesivo recortado com sombra.
- **Adesivo redondo / foto de perfil:** "CONEC / TADOS" deformado dentro do círculo, mesma cruz e etiqueta; perfil = círculo azul-marinho sobre fundo vermelho (`foto_perfil_adesivo.png`), legível a 110 px.
- **Cores:** A creme/azul-marinho/vermelho; B azul-marinho/amarelo; C vermelho/creme. O **amarelo #FFCD3C é cor nova** (energia jovem), fora da paleta da igreja: confirmar com a liderança.
- Arquivos: `rede_jovem_conectados/adesivo/` (`adesivo_oval_A/B/C.png` transparentes, `foto_perfil_adesivo.png`, `cartela_adesivos_conectados.png`, `conferencia_perfil.png`). Script: `scripts/rede_jovem_adesivo.py` (funções `texto_em_forma` e `texto_em_circulo` reaproveitáveis).

**Resultado da v4 (15/11): o Matheus gostou do adesivo REDONDO amarelo** e pediu 3 mudanças.

## v5 — adesivo redondo nas cores da igreja (15/11)
- **Cores da igreja** (sai o amarelo): A off-white + azul-marinho; B azul-marinho + branco; C azul + branco. Vermelho #DB0000 da logo na cruz, no "ONE" (A e B) e no "REDE JOVEM".
- **"ONE" em cor diferente** do resto de CONECTADOS (C**ONE**CTADOS): camada separada, letra a letra, com a mesma deformação.
- **"REDE JOVEM" na mesma letra de CONECTADOS** (Archivo 900 condensada, caixa alta), curvada acompanhando a base do círculo, com contorno branco fechado (sem vão entre as palavras).
- Foto de perfil: B sobre fundo azul (`foto_perfil_conectados.png`) e A sobre azul-marinho (`foto_perfil_conectados_branco.png`), legíveis a 110 px.
- Arquivos: `rede_jovem_conectados/adesivo_v2/` (adesivos A/B/C em PNG transparente, perfis, `cartela_conectados_cores_igreja.png`, `conferencia_perfil.png`). Script: `scripts/rede_jovem_adesivo_v2.py`.
- **15/11: o Matheus pediu de volta o amarelo** ("faz com a cor amarelo"): versão **D_amarelo** = fundo amarelo #FFCD3C, letras e contorno azul-marinho, "ONE" vermelho, cruz e "REDE JOVEM" vermelhos com contorno branco. Perfis: amarelo sobre azul-marinho (`foto_perfil_conectados_amarelo.png`) e sobre vermelho (`..._amarelo_fundo_vermelho.png`). Apresentação: `adesivo_amarelo_apresentacao.png`. O amarelo fica como cor da Rede Jovem (não da igreja).

Aguardando avaliação do Matheus.

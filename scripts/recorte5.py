# Propósito: recorte de pessoas com borda refinada (sem IA): GrabCut guiado por regiões marcadas,
# recuperação do cabelo escuro sobre fundo preto (limiar de brilho na caixa da cabeça), contorno
# convexo da cabeça (evita "mordidas" no topo/glasses) e refinamento de borda por guided filter,
# sem deixar furos dentro da pessoa. Uso: python recorte5.py <pasta_membros> <pasta_saida>
import os
import sys

import cv2
import numpy as np

BASE, SAIDA = sys.argv[1], sys.argv[2]
ESPEC = {
    # Presb. Ronaldo com microfone (2048x1365)
    "m_ronaldo_mic": ("Prebistero/FB_IMG_1794266059796.jpg.jpeg", {
        "ret": (0.36, 0.10, 0.80, 1.0),
        "fundo": [(0.0, 0.0, 1.0, 0.12), (0.0, 0.0, 0.37, 1.0), (0.80, 0.0, 1.0, 1.0),
                  (0.37, 0.12, 0.405, 0.44), (0.64, 0.12, 0.80, 0.46)],
        "pessoa": [(0.47, 0.22, 0.56, 0.42), (0.52, 0.56, 0.72, 0.95), (0.415, 0.62, 0.455, 0.72)],
        "cabeca": (0.40, 0.13, 0.635, 0.40), "cabelo_limiar": 22,   # cabelo escuro sobre fundo preto
        # cabelo preto some no fundo preto: o topo do crânio é desenhado à mão como elipse, medida
        # sobre a foto clareada (cx, cy, semi-eixo x, semi-eixo y, ângulo, só acima da linha y) em px
        "elipse_manual": (1072, 388, 157, 173, -12, 330),
    }),
    # Presb. Ronaldo orando, mãos juntas (1365x2048)
    "m_orando2": ("Prebistero/FB_IMG_1794265970206.jpg.jpeg", {
        "ret": (0.24, 0.13, 1.0, 1.0),
        "fundo": [(0.0, 0.0, 1.0, 0.16), (0.0, 0.0, 0.24, 1.0), (0.24, 0.16, 0.38, 0.47),
                  (0.74, 0.16, 1.0, 0.31), (0.36, 0.70, 0.50, 1.0)],
        "pessoa": [(0.46, 0.22, 0.62, 0.38), (0.30, 0.52, 0.44, 0.61), (0.66, 0.45, 0.95, 0.95)],
    }),
    # Presb. Daniel (1365x909)
    "m_daniel": ("Prebistero/FB_IMG_1794253862052.jpg.jpeg", {
        "ret": (0.08, 0.0, 1.0, 1.0),
        "fundo": [(0.0, 0.0, 0.38, 0.50), (0.0, 0.0, 0.08, 1.0), (0.87, 0.0, 1.0, 0.42),
                  (0.0, 0.50, 0.10, 1.0), (0.90, 0.42, 1.0, 0.66), (0.10, 0.70, 0.16, 0.92)],
        "pessoa": [(0.50, 0.22, 0.72, 0.60), (0.58, 0.68, 0.95, 1.0), (0.17, 0.78, 0.30, 0.95)],
    }),
    # membro de mão levantada, boné (1023x1364)
    "m_membro5": ("membro/FB_IMG_1794253775396.jpg.jpeg", {
        "ret": (0.08, 0.0, 0.82, 1.0),
        "fundo": [(0.0, 0.0, 0.25, 0.40), (0.25, 0.0, 0.62, 0.26), (0.55, 0.0, 0.62, 0.38),
                  (0.80, 0.0, 1.0, 1.0), (0.0, 0.40, 0.10, 1.0)],
        "pessoa": [(0.33, 0.36, 0.48, 0.48), (0.66, 0.03, 0.76, 0.15), (0.66, 0.20, 0.74, 0.45),
                   (0.25, 0.60, 0.65, 0.95)],
        "cabeca": (0.25, 0.25, 0.56, 0.40),                          # boné
    }),
}

for nome, (arq, e) in ESPEC.items():
    img = cv2.imdecode(np.fromfile(os.path.join(BASE, arq), dtype=np.uint8), cv2.IMREAD_COLOR)
    h, w = img.shape[:2]
    esc = min(1.0, 1400 / max(h, w))                # resolução de trabalho maior que antes (1000)
    peq = cv2.resize(img, None, fx=esc, fy=esc, interpolation=cv2.INTER_AREA)
    ph, pw = peq.shape[:2]

    def px(r):
        return int(r[0] * pw), int(r[1] * ph), int(r[2] * pw), int(r[3] * ph)

    mask = np.full((ph, pw), cv2.GC_BGD, np.uint8)
    a0, b0, c0, d0 = px(e["ret"])
    mask[b0:d0, a0:c0] = cv2.GC_PR_FGD
    for r in e["fundo"]:
        a, b, c, d = px(r)
        mask[b:d, a:c] = cv2.GC_BGD
    for r in e["pessoa"]:
        a, b, c, d = px(r)
        mask[b:d, a:c] = cv2.GC_FGD
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(peq, mask, None, bgd, fgd, 12, cv2.GC_INIT_WITH_MASK)
    m = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    # só limpeza leve (fechamento grande deixava a cabeça "quadrada")
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m)
    if n > 1:
        maior = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        m = np.where(lab == maior, 255, 0).astype(np.uint8)
    # preenche buracos internos
    cont, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    m = cv2.drawContours(np.zeros_like(m), cont, -1, 255, cv2.FILLED)
    # volta para a resolução original
    m = (cv2.resize(m, (w, h), interpolation=cv2.INTER_LINEAR) > 127).astype(np.uint8) * 255
    cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    if "cabeca" in e:
        x0, y0, x1, y1 = (int(e["cabeca"][0] * w), int(e["cabeca"][1] * h),
                          int(e["cabeca"][2] * w), int(e["cabeca"][3] * h))
        caixa = m[y0:y1, x0:x1].copy()
        if "cabelo_limiar" in e:
            # cabelo escuro: pixels um pouco acima do preto do fundo, ligados à cabeça já recortada
            cand = (cv2.GaussianBlur(cinza[y0:y1, x0:x1], (0, 0), 2) > e["cabelo_limiar"]).astype(np.uint8)
            uniao = np.maximum(caixa // 255, cand)
            n, lab = cv2.connectedComponents(uniao)
            ligados = set(np.unique(lab[caixa > 0])) - {0}
            caixa = np.isin(lab, list(ligados)).astype(np.uint8) * 255
        # contorno convexo da cabeça: tapa "mordidas" no topo, na nuca e na armação dos óculos
        pts = cv2.findNonZero(caixa)
        if pts is not None:
            casco = cv2.fillConvexPoly(np.zeros_like(caixa), cv2.convexHull(pts), 255)
            if "elipse" in e:
                # o crânio é praticamente uma elipse: ajusta uma elipse ao contorno da cabeça e usa
                # a parte de cima dela (acima da linha "elipse" da caixa) para completar o cabelo
                cont, _ = cv2.findContours(casco, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
                c = max(cont, key=cv2.contourArea)
                lim = int(e["elipse"] * casco.shape[0])
                sup = c[c[:, 0, 1] < lim]
                if len(sup) >= 5:
                    el = cv2.fitEllipse(sup)
                    oval = cv2.ellipse(np.zeros_like(casco), el, 255, -1)
                    oval[lim:] = 0
                    casco = np.maximum(casco, oval)
            m[y0:y1, x0:x1] = np.maximum(m[y0:y1, x0:x1], casco)
    if "elipse_manual" in e:
        cx, cy, ax, ay, ang, ylim = e["elipse_manual"]
        oval = cv2.ellipse(np.zeros_like(m), ((cx, cy), (2 * ax, 2 * ay), ang), 255, -1)
        oval[ylim:] = 0
        m = np.maximum(m, oval)
    # refina a borda guiada pela foto
    mf = m.astype(np.float32) / 255
    guia = cinza.astype(np.float32) / 255
    raio = max(4, int(max(h, w) / 300))
    alfa = cv2.ximgproc.guidedFilter(guia, mf, raio, 1e-3)
    alfa = np.clip((alfa - 0.15) / 0.7, 0, 1)        # aperta a transição (menos halo)
    # o refinamento só pode mexer na borda: o miolo da pessoa fica 100% opaco (sem furos/linhas)
    miolo = cv2.erode(m, np.ones((9, 9), np.uint8)).astype(np.float32) / 255
    alfa = np.maximum(alfa, miolo)
    cv2.imencode(".png", (alfa * 255).astype(np.uint8))[1].tofile(os.path.join(SAIDA, nome + ".png"))
    print(nome, w, "x", h, f"{(alfa > 0.5).mean():.0%}")

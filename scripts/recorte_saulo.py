# Propósito: recortar o Pr. Saulo da foto FB_IMG_1794266069341 (camiseta branca sobre fundo preto) para a
# thumbnail v3. GrabCut iniciado com marcas (miolo da pessoa = frente; músicos e cantos = fundo),
# refinamento da borda com filtro guiado e miolo sempre opaco. Gera PNG com transparência + prévia.
# Uso: python recorte_saulo.py <foto> <saida.png> <previa.png>
import sys

import cv2
import numpy as np

FOTO, SAIDA, PREV = sys.argv[1], sys.argv[2], sys.argv[3]
im = cv2.imread(FOTO)
H, W = im.shape[:2]                      # 1365 x 2048
X0, Y0, X1, Y1 = 690, 40, 1720, H        # região do pastor (cabeça até o corte de baixo)
reg = im[Y0:Y1, X0:X1].copy()
h, w = reg.shape[:2]

esc = 0.5
peq = cv2.resize(reg, (int(w * esc), int(h * esc)), interpolation=cv2.INTER_AREA)
ph, pw = peq.shape[:2]
hsv = cv2.cvtColor(peq, cv2.COLOR_BGR2HSV)
m = np.full((ph, pw), cv2.GC_PR_BGD, np.uint8)
claro = hsv[..., 2] > 70
m[claro] = cv2.GC_PR_FGD


def caixa(x0, y0, x1, y1, v):
    m[int((y0 - Y0) * esc):int((y1 - Y0) * esc), int((x0 - X0) * esc):int((x1 - X0) * esc)] = v


caixa(1100, 170, 1330, 420, cv2.GC_FGD)      # rosto (por dentro do perfil)
caixa(1180, 120, 1360, 220, cv2.GC_FGD)      # topo da cabeça
caixa(1110, 340, 1240, 500, cv2.GC_FGD)      # barba
caixa(1110, 660, 1600, H, cv2.GC_FGD)        # camiseta
caixa(790, 700, 900, 870, cv2.GC_FGD)        # mão com o microfone
# microfone (escuro como o fundo): desenhado à mão como frente certa
def P(x, y):
    return (int((x - X0) * esc), int((y - Y0) * esc))


cv2.circle(m, P(952, 522), int(46 * esc), int(cv2.GC_FGD), -1)
cv2.line(m, P(935, 560), P(872, 700), int(cv2.GC_FGD), int(40 * esc))
caixa(X0, 960, 805, 1290, cv2.GC_BGD)        # guitarrista atrás, à esquerda (sem pegar o antebraço)
caixa(805, 1160, 875, 1265, cv2.GC_BGD)      # mão e violão do guitarrista entre os dois braços
caixa(X0, Y0, 1000, 470, cv2.GC_BGD)         # canto de cima à esquerda (preto)
caixa(1460, Y0, X1, 480, cv2.GC_BGD)         # canto de cima à direita (luzes)
caixa(1680, 480, X1, H, cv2.GC_BGD)          # borda direita
# contornos desenhados à mão (pontos na foto original, um pouco por dentro da borda):
# nuca e parte de trás da cabeça ficam na sombra, quase da cor do fundo preto
def poli(pts, v):
    cv2.fillPoly(m, [np.array([P(x, y) for x, y in pts], np.int32)], int(v))


poli([(1080, 175), (1110, 130), (1160, 97), (1210, 88), (1270, 93), (1330, 111), (1372, 140), (1394, 172),
      (1404, 230), (1402, 300), (1398, 370), (1402, 440), (1412, 505), (1250, 505), (1150, 420), (1100, 300),
      (1070, 215)], cv2.GC_FGD)
# barba: escura como o fundo; contorno medido na foto clareada (queixo e parte de baixo)
poli([(1068, 448), (1045, 458), (1033, 485), (1034, 515), (1046, 538), (1080, 548), (1120, 546), (1158, 536),
      (1165, 520), (1140, 500), (1100, 470)], cv2.GC_FGD)
poli([(825, 900), (925, 900), (940, 1150), (890, 1150), (840, 1050), (822, 950)], cv2.GC_FGD)       # antebraço do microfone
poli([(700, 1365), (705, 1345), (800, 1318), (900, 1285), (1000, 1250), (1080, 1205), (1080, 1365)], cv2.GC_FGD)  # braço de baixo
bg, fg = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
cv2.grabCut(peq, m, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
alfa = np.where((m == cv2.GC_FGD) | (m == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
escuro = ((hsv[..., 2] < 32) & (m != cv2.GC_FGD)).astype(np.uint8)
n2, lab2 = cv2.connectedComponents(escuro)
borda = set(np.unique(np.concatenate([lab2[0], lab2[:, 0], lab2[:, -1], lab2[-1]]))) - {0}
fora = np.isin(lab2, list(borda)) | (alfa == 0)
alfa[fora & (escuro > 0)] = 0
# só o maior pedaço (a pessoa) e sem buracos
n, lab, st, _ = cv2.connectedComponentsWithStats(alfa)
k = 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])
alfa = np.where(lab == k, 255, 0).astype(np.uint8)
alfa = cv2.morphologyEx(alfa, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
cont, _ = cv2.findContours(alfa, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
cheio = np.zeros_like(alfa)
cv2.drawContours(cheio, cont, -1, 255, -1)
alfa = cv2.resize(cheio, (w, h), interpolation=cv2.INTER_LINEAR)
# borda: filtro guiado pela foto, miolo opaco
guia = cv2.cvtColor(reg, cv2.COLOR_BGR2GRAY)
fino = cv2.ximgproc.guidedFilter(guia, alfa, 6, 1e-3)
miolo = cv2.erode(alfa, np.ones((15, 15), np.uint8))
fino = np.maximum(fino, miolo)
fino = cv2.GaussianBlur(fino, (3, 3), 0)
fino[-2:, :] = np.maximum(fino[-2:, :], alfa[-2:, :])      # base reta (corte da foto)
rgba = cv2.cvtColor(reg, cv2.COLOR_BGR2BGRA)
rgba[..., 3] = fino
cv2.imwrite(SAIDA, rgba)
# prévia sobre azul, para conferir a borda
azul = np.zeros_like(reg); azul[:] = (140, 77, 30)
a = fino[..., None] / 255.0
cv2.imwrite(PREV, cv2.resize((reg * a + azul * (1 - a)).astype(np.uint8), (w // 2, h // 2)))
print("ok", w, h)

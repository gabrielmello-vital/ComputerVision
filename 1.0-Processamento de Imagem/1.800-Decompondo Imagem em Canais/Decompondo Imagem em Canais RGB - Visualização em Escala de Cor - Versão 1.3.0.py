# Referencia
# https://pyimagesearch.com/2021/01/23/splitting-and-merging-channels-with-opencv/

# O RGB é a forma mais comum de guardar uma cor no computador. Cada pixel tem 3 números,
# de 0 a 255, que dizem QUANTO de cada luz existe na cor, como 3 lâmpadas misturadas:
#   R - Vermelho (Red)
#   G - Verde (Green)
#   B - Azul (Blue)
# 0 quer dizer "lâmpada apagada" e 255 quer dizer "lâmpada no máximo".
# Exemplos:  (255,   0,   0) -> vermelho      (255, 255,   0) -> amarelo (vermelho + verde)
#            (  0,   0,   0) -> preto         (255, 255, 255) -> branco  (as 3 no máximo)
#            (128, 128, 128) -> cinza (as 3 lâmpadas com a MESMA força)
# ATENÇÃO: o OpenCV guarda os canais na ordem B, G, R (azul, verde, vermelho),
# e o Matplotlib espera R, G, B. Por isso a imagem é convertida antes de ser mostrada.
#
# Diferença para o HSV e o LAB:
#   - No RGB, cada eixo é uma COR de luz (vermelho, verde ou azul). Não existe um
#     eixo só para o "claro/escuro": para clarear uma cor, as 3 lâmpadas sobem juntas.
#   - No HSV e no LAB, o claro/escuro tem um eixo só dele (o V e o L).
#
# Neste exemplo, cada pixel da foto vira um PONTO dentro de um CUBO:
#   - o R decide a posição no eixo do vermelho;
#   - o G decide a posição no eixo do verde;
#   - o B decide a posição no eixo do azul.
# Cada ponto é pintado com a cor original do pixel. Os cantos do cubo são as cores
# "puras", e a diagonal que vai do preto ao branco é onde ficam os cinzas.
# Na janela do Matplotlib dá para GIRAR o cubo com o mouse.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

#
########################################################################
# Funções de Apoio
########################################################################
#
def DesenhaCuboRGB ( Eixo ):
    # Os 8 cantos do cubo: cada um é uma combinação de lâmpadas apagadas (0) ou no máximo (255)
    Cantos = {"preto":    (0, 0, 0),       "vermelho": (255, 0, 0),
              "verde":    (0, 255, 0),     "azul":     (0, 0, 255),
              "amarelo":  (255, 255, 0),   "magenta":  (255, 0, 255),
              "ciano":    (0, 255, 255),   "branco":   (255, 255, 255)}

    # Arestas do cubo: liga dois cantos que diferem em só uma das lâmpadas
    for Nome1, P1 in Cantos.items():
        for Nome2, P2 in Cantos.items():
            Diferencas = sum(1 for a, b in zip(P1, P2) if a != b)
            if Nome1 < Nome2 and Diferencas == 1:
                Eixo.plot([P1[0], P2[0]], [P1[1], P2[1]], [P1[2], P2[2]],
                          color="gray", linewidth=0.8)

    # Nome de cada canto, escrito com a própria cor (o branco fica em preto para aparecer)
    for Nome, (R, G, B) in Cantos.items():
        CorTexto = "black" if Nome in ("branco", "amarelo", "ciano") else (R / 255, G / 255, B / 255)
        Eixo.text(R, G, B, " " + Nome, fontsize=8, color=CorTexto)

    # Diagonal dos cinzas: R = G = B (as 3 lâmpadas com a mesma força)
    Eixo.plot([0, 255], [0, 255], [0, 255], color="black", linewidth=1, linestyle="--")

    Eixo.set_xlabel("R (vermelho)")
    Eixo.set_ylabel("G (verde)")
    Eixo.set_zlabel("B (azul)")
    Eixo.set_xlim(0, 255)
    Eixo.set_ylim(0, 255)
    Eixo.set_zlim(0, 255)
    Eixo.set_box_aspect((1, 1, 1), zoom=0.9)
    Eixo.view_init(elev=22, azim=-55)
    return ()

def PixelsNoCubo ( Eixo, imgRGB, QtdPontos ):
    # Uma foto tem centenas de milhares de pixels. Desenhar todos deixaria a janela
    # muito lenta, então pegamos só 1 pixel a cada "Passo" linhas e colunas.
    Altura, Largura = imgRGB.shape[:2]
    Passo = max(1, int(np.sqrt(Altura * Largura / QtdPontos)))

    # reshape(-1, 3) transforma a matriz de pixels numa lista: uma linha por pixel
    Amostra = imgRGB[::Passo, ::Passo].reshape(-1, 3)

    # No RGB, a posição do ponto é a própria cor: x = R, y = G, z = B
    Eixo.scatter(Amostra[:, 0], Amostra[:, 1], Amostra[:, 2],
                 c=Amostra / 255.0, s=6, depthshade=False)
    return ()

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Lapis.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
QtdPontos = 5000          # quantos pixels (aproximadamente) aparecem no cubo

#
########################################################################
# Lendo a Imagem
########################################################################
#
ImagemColorida = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

#
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if ImagemColorida is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem)
    exit ()

#
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
# O cv.split separa a imagem em 3 matrizes do tamanho da imagem, uma por canal.
# Como o OpenCV guarda na ordem B, G, R, o primeiro canal é o AZUL.
Azul, Verde, Vermelho = cv.split(ImagemColorida)

#
########################################################################
# Convertendo para Matplotlib (RGB)
########################################################################
#
imgRGB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)

# Escalas de cor para cada canal: 0 = preto (lâmpada apagada) até a cor pura
# (lâmpada no máximo). Assim, quanto mais forte o canal, mais forte a cor no painel.
EscalaAzul     = LinearSegmentedColormap.from_list("Azul",     ["black", "blue"])
EscalaVerde    = LinearSegmentedColormap.from_list("Verde",    ["black", "lime"])
EscalaVermelho = LinearSegmentedColormap.from_list("Vermelho", ["black", "red"])

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
# A figura é dividida numa grade de 2 linhas x 6 colunas:
#   - em cima, a foto ocupa 3 colunas e o cubo com os pixels ocupa as outras 3;
#   - embaixo, cada canal ocupa 2 colunas.
Grafico = plt.figure(figsize=(13, 8))
Grade = Grafico.add_gridspec(2, 6, height_ratios=[1.3, 1])

Grafico.add_subplot(Grade[0, 0:3])
plt.imshow(imgRGB)
plt.title("Original")
plt.axis("off")

EixoCubo = Grafico.add_subplot(Grade[0, 3:6], projection="3d")
DesenhaCuboRGB(EixoCubo)
PixelsNoCubo(EixoCubo, imgRGB, QtdPontos)
EixoCubo.set_title("Pixels da imagem no cubo RGB (gire com o mouse)", pad=20)

# Cada canal tem 1 número por pixel. O vmin e o vmax fixam a escala de 0 a 255,
# para o mesmo número aparecer sempre com a mesma força em qualquer imagem.
Grafico.add_subplot(Grade[1, 0:2])
plt.imshow(Vermelho, cmap=EscalaVermelho, vmin=0, vmax=255)
plt.title("Canal R (vermelho)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 2:4])
plt.imshow(Verde, cmap=EscalaVerde, vmin=0, vmax=255)
plt.title("Canal G (verde)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 4:6])
plt.imshow(Azul, cmap=EscalaAzul, vmin=0, vmax=255)
plt.title("Canal B (azul)")
plt.axis("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
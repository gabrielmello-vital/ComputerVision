# EQUALIZAÇÃO SÓ DO BRILHO (canal V do HSV)
# Nos exemplos anteriores, a equalização foi feita em cada canal R, G e B separado.
# Isso aumenta o contraste, mas MUDA AS CORES, porque o equilíbrio entre R, G e B muda.
# Aqui a ideia é outra:
#   1) converte a imagem para HSV, que separa a cor (H e S) do brilho (V);
#   2) equaliza SÓ o canal V, com o cv.equalizeHist;
#   3) o H (qual cor) e o S (o quanto é viva) continuam iguais.
# Resultado: o contraste aumenta, mas cada pixel continua com a MESMA cor,
# só mais claro ou mais escuro.
# Exemplo: um pixel amarelo escuro (H = 30, S = 200, V = 90) pode virar
#          (H = 30, S = 200, V = 150): continua amarelo, só que mais claro.
#
# O cv.equalizeHist faz a mesma equalização dos exemplos anteriores (espalha os
# valores para usar a faixa de 0 a 255 por igual), mas em uma linha só.
#
# Os histogramas são desenhados como imagem pelo próprio OpenCV: para cada canal
# (B, G, R), uma linha mostra quantos pixels têm cada valor de 0 (esquerda) a 255
# (direita). A altura é ajustada para o pico de cada canal caber no gráfico.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np

#
########################################################################
# Funções de Apoio
########################################################################
#
def HistogramaCurva ( tmpImgBase ):
    # "Folha" branca de 300 de altura por 256 de largura (uma coluna para cada valor)
    CorBranca = (255, 255, 255)
    imgGrafico = np.full((300, 256, 3), CorBranca, dtype=np.uint8)
    Valores = np.arange(256).reshape(256, 1)      # posições x: 0, 1, 2, ..., 255

    # Cor da linha de cada canal (na ordem B, G, R do OpenCV).
    # Para imagem em cinza (1 canal só), a linha é PRETA, para aparecer no fundo branco.
    if len(tmpImgBase.shape) == 2:
        CoresLinha = [(0, 0, 0)]
    else:
        CoresLinha = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

    for Canal, CorLinha in enumerate(CoresLinha):
        # calcHist conta quantos pixels têm cada valor (256 posições)
        Histograma = cv.calcHist([tmpImgBase], [Canal], None, [256], [0, 256])
        # normalize ajusta as contagens para caber entre 0 e 255 de altura
        cv.normalize(Histograma, Histograma, 0, 255, cv.NORM_MINMAX)
        Alturas = np.int32(np.around(Histograma))
        Pontos = np.int32(np.column_stack((Valores, Alturas)))   # pares (x, altura)
        cv.polylines(imgGrafico, [Pontos], False, CorLinha)

    # No OpenCV, a linha 0 fica EM CIMA. O flipud vira o gráfico de cabeça para
    # baixo, para a altura crescer para cima, como num gráfico normal.
    imgResultado = np.flipud(imgGrafico)
    return (imgResultado)

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Jantar.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

#
########################################################################
# Lendo a Imagem
########################################################################
#
imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

#
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if imgBase is None:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

#
########################################################################
# Convertendo para o Padrão HSV
########################################################################
#
imgHSV = cv.cvtColor(imgBase, cv.COLOR_BGR2HSV)

#
########################################################################
# Equalizando Só o Canal V (Brilho)
########################################################################
#
imgHSVCorrigida = imgHSV.copy()                                  # cópia, para não mexer na original
imgHSVCorrigida[:, :, 2] = cv.equalizeHist(imgHSV[:, :, 2])      # canal 2 = V

# Volta para BGR, para comparar com a original do mesmo jeito
imgCorrigida = cv.cvtColor(imgHSVCorrigida, cv.COLOR_HSV2BGR)

#
########################################################################
# Calculando os Histogramas (antes e depois, os dois em BGR)
########################################################################
#
imgCurvaBase = HistogramaCurva(imgBase)
imgCurvaCorrigida = HistogramaCurva(imgCorrigida)

#
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgOriginalRGB = cv.cvtColor(imgBase, cv.COLOR_BGR2RGB)
imgCorrigidaRGB = cv.cvtColor(imgCorrigida, cv.COLOR_BGR2RGB)
imgCurvaBase = cv.cvtColor(imgCurvaBase, cv.COLOR_BGR2RGB)
imgCurvaCorrigida = cv.cvtColor(imgCurvaCorrigida, cv.COLOR_BGR2RGB)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(11, 8))

Grafico.add_subplot(2, 2, 1)
plt.imshow(imgOriginalRGB)
plt.title("Imagem Original", fontsize=11, weight='bold')
plt.axis("off")

Grafico.add_subplot(2, 2, 2)
plt.imshow(imgCurvaBase)
plt.title("Histograma Original", fontsize=11, weight='bold')
plt.xlabel("Valor do pixel (0 a 255)")
plt.yticks([])      # a altura só compara canais entre si; os números do eixo não significam nada

Grafico.add_subplot(2, 2, 3)
plt.imshow(imgCorrigidaRGB)
plt.title("Imagem com o Brilho (V) Equalizado", fontsize=11, weight='bold')
plt.axis("off")

Grafico.add_subplot(2, 2, 4)
plt.imshow(imgCurvaCorrigida)
plt.title("Histograma Corrigido", fontsize=11, weight='bold')
plt.xlabel("Valor do pixel (0 a 255)")
plt.yticks([])      # a altura só compara canais entre si; os números do eixo não significam nada

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
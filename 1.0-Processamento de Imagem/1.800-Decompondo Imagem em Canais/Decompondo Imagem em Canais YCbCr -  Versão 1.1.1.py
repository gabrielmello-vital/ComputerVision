# O YCrCb separa a cor em BRILHO e COR, e é o padrão usado nas fotos JPEG e em vídeo:
#   Y  - Luminância: o quanto o pixel é CLARO (0 = preto, 255 = branco).
#   Cr - diferença do VERMELHO: acima de 128 puxa para o vermelho, abaixo para o verde.
#   Cb - diferença do AZUL:     acima de 128 puxa para o azul, abaixo para o amarelo.
# 128 é o meio: Cr = 128 e Cb = 128 é um CINZA (sem cor).
# Ex.: vermelho puro -> Y = 76, Cr = 255, Cb = 85     azul puro -> Y = 29, Cr = 107, Cb = 255
# Parecido com o LAB: dois eixos de cor cruzados no meio (cinza) e o brilho como altura.
# No gráfico 3D, cada pixel da foto vira um ponto com a sua própria cor (gire com o mouse).
# ATENÇÃO: no OpenCV a ordem dos canais é Y, Cr, Cb (o Cr vem antes do Cb).

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt

#
########################################################################
# Funções de Apoio
########################################################################
#
def PixelsNoYCrCb ( Eixo, imgYCrCb, imgRGB ):
    # Pega 1 pixel a cada 10 linhas e colunas, para o gráfico não ficar lento
    AmostraYCrCb = imgYCrCb[::10, ::10].reshape(-1, 3).astype(float)
    AmostraRGB = imgRGB[::10, ::10].reshape(-1, 3)

    # Tirando 128 do Cr e do Cb, o cinza fica no centro (0) do gráfico
    Eixo.scatter(AmostraYCrCb[:, 2] - 128,      # x = Cb (amarelo <-> azul)
                 AmostraYCrCb[:, 1] - 128,      # y = Cr (verde <-> vermelho)
                 AmostraYCrCb[:, 0],            # z = Y  (escuro <-> claro)
                 c=AmostraRGB / 255.0, s=6, depthshade=False)

    # Eixos de cor no "chão", cruzando no cinza
    Eixo.plot([-128, 128], [0, 0], [0, 0], color="gray")
    Eixo.plot([0, 0], [-128, 128], [0, 0], color="gray")
    Eixo.text(-150, 0, 0, "amarelo", fontsize=8)
    Eixo.text(135, 0, 0, "azul", fontsize=8)
    Eixo.text(0, -150, 0, "verde", fontsize=8)
    Eixo.text(0, 135, 0, "vermelho", fontsize=8)

    Eixo.set_xlabel("Cb")
    Eixo.set_ylabel("Cr")
    Eixo.set_zlabel("Y (brilho)")
    return ()

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Lapis.jpg"
dirCaminhoImagem = f"./Imagens/{NomeImagem}"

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
# Transformando para o Padrão YCrCb
########################################################################
#
imgRGB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgYCrCb = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2YCrCb)

#
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
# O cv.split separa a imagem em 3 matrizes, na ordem Y, Cr, Cb
Y, Cr, Cb = cv.split(imgYCrCb)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(12, 7))

Grafico.add_subplot(2, 3, 1)
plt.imshow(imgRGB)
plt.title("Original")
plt.axis("off")

EixoYCrCb = Grafico.add_subplot(2, 3, (2, 3), projection="3d")   # ocupa as posições 2 e 3
PixelsNoYCrCb(EixoYCrCb, imgYCrCb, imgRGB)
EixoYCrCb.set_title("Pixels no espaço YCrCb")

# Cada canal tem 1 número por pixel, por isso aparece em tons de cinza.
# No Cr e no Cb, o cinza médio (128) quer dizer "sem cor".
Grafico.add_subplot(2, 3, 4)
plt.imshow(Y, cmap="gray", vmin=0, vmax=255)
plt.title("Canal Y (brilho)")
plt.axis("off")

Grafico.add_subplot(2, 3, 5)
plt.imshow(Cr, cmap="gray", vmin=0, vmax=255)
plt.title("Canal Cr (verde <-> vermelho)")
plt.axis("off")

Grafico.add_subplot(2, 3, 6)
plt.imshow(Cb, cmap="gray", vmin=0, vmax=255)
plt.title("Canal Cb (amarelo <-> azul)")
plt.axis("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
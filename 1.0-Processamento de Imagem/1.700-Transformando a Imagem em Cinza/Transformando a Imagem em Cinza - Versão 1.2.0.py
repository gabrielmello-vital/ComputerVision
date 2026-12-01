#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: pip install numpy matplotlib scikit-image opencv-python

import cv2 as cv


########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Girassol.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem

########################################################################
# Lendo a Imagem
#######################################################################
# cv.IMREAD_COLOR lê a imagem colorida com 3 canais na ordem B, G, R.
ImagemColorida = cv.imread(dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemColorida is None:
    print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit()

########################################################################
# Transformando para Tons de Cinza
########################################################################
# Cada pixel colorido tem 3 números (B, G, R). O cinza tem só 1 número,
# calculado como uma média com pesos diferentes para cada cor:
#   cinza = 0,299 x R  +  0,587 x G  +  0,114 x B
# O verde pesa mais porque o olho humano é mais sensível a ele, e o azul
# pesa menos. Ex.: amarelo (R=255, G=204, B=0) -> 0,299x255 + 0,587x204 = 196
# Por isso a imagem passa de 3 dimensões (altura, largura, 3)
# para 2 dimensões (altura, largura).
ImagemCinza = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2GRAY)

print("Tamanho da imagem colorida:", ImagemColorida.shape)
print("Tamanho da imagem cinza:   ", ImagemCinza.shape)

########################################################################
# Apresentando as Imagens
########################################################################
# As duas janelas abririam uma em cima da outra; moveWindow coloca a
# segunda ao lado da primeira (posição x, y na tela, em pixels).
cv.imshow("Imagem Colorida", ImagemColorida)
cv.imshow("Imagem Cinza", ImagemCinza)
cv.moveWindow("Imagem Colorida", 0, 0)
cv.moveWindow("Imagem Cinza", ImagemColorida.shape[1] + 20, 0)

cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: pip install numpy matplotlib scikit-image opencv-python

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Cafeteria.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem

LarguraReduzida = 640          # largura da imagem depois de reduzir (a altura é calculada)
EspessuraBorda = 15            # espessura da borda, em pixels
CorBorda = (255, 255, 255)     # cor da borda em B, G, R -> (255, 255, 255) é branco
                               # ex.: vermelho = (0, 0, 255) | azul = (255, 0, 0)

########################################################################
# Lendo a Imagem
########################################################################
# cv.IMREAD_COLOR lê a imagem colorida com 3 canais na ordem B, G, R.
imgBase = cv.imread(dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgBase is None:
    print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit()

########################################################################
# Reduzindo as Dimensões da Imagem
########################################################################
# A altura é calculada a partir da largura para manter a PROPORÇÃO da foto
# (sem esticar nem achatar). Regra de três:
#   altura nova = altura original x (largura nova / largura original)
# Ex.: foto 1280 x 960 -> 640 x 480 ; foto 1200 x 600 -> 640 x 320
# Atenção: no resize a ordem é (largura, altura), o contrário do shape.
iAltura, iLargura = imgBase.shape[:2]
AlturaReduzida = round(iAltura * LarguraReduzida / iLargura)

imgReduzida = cv.resize(imgBase, (LarguraReduzida, AlturaReduzida), interpolation=cv.INTER_AREA)

########################################################################
# Inserindo a Borda
########################################################################
# copyMakeBorder acrescenta pixels em volta da imagem (ela não é cortada).
# top, bottom, left, right: quantos pixels acrescentar em cima, embaixo,
# à esquerda e à direita. Com 15 em cada lado, a imagem fica 30 pixels
# mais larga e 30 pixels mais alta.
# BORDER_CONSTANT pinta a borda inteira com uma cor só (value).
imgBorda = cv.copyMakeBorder(
    src=imgReduzida,
    top=EspessuraBorda,
    bottom=EspessuraBorda,
    left=EspessuraBorda,
    right=EspessuraBorda,
    borderType=cv.BORDER_CONSTANT,
    value=CorBorda
    )

print("Tamanho sem borda (altura, largura):", imgReduzida.shape[:2])
print("Tamanho com borda (altura, largura):", imgBorda.shape[:2])

########################################################################
# Apresentando a Imagem
########################################################################
# As duas janelas abririam uma em cima da outra; moveWindow coloca a
# segunda ao lado da primeira (posição x, y na tela, em pixels).
cv.imshow("Cafeteria Original", imgReduzida)
cv.imshow("Cafeteria com Borda", imgBorda)
cv.moveWindow("Cafeteria Original", 0, 0)
cv.moveWindow("Cafeteria com Borda", LarguraReduzida + 20, 0)

#
########################################################################
# Destruindo o Janelamento
########################################################################
#
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
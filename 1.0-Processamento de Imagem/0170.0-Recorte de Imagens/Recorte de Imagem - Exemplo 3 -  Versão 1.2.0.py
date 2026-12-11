# RECORTE DE IMAGEM - EXEMPLO 3: RECORTE COM FORMATO LIVRE (MÁSCARA)
# O que este programa faz:
#   Recorta da foto da mesa uma região com formato de polígono (6 pontos),
#   em vez de um retângulo. Mostra 5 resultados:
#     1. a foto original
#     2. a máscara: branco = parte que fica, preto = parte que sai
#     3. o recorte com fundo preto, no tamanho da foto inteira
#     4. o recorte com fundo branco, no tamanho da foto inteira
#     5. o recorte com fundo preto, só no tamanho do polígono
# Diferença para os Exemplos 1 e 2:
#   O fatiamento da matriz só consegue recortar retângulos. Para um formato
#   livre usamos uma MÁSCARA: uma imagem preta e branca do mesmo tamanho da
#   foto, que funciona como um estêncil. Onde a máscara é branca, o pixel da
#   foto aparece; onde é preta, o pixel vira preto.
# Os 3 exemplos desta pasta:
#   Exemplo 1 -> recorte retangular simples
#   Exemplo 2 -> recorte de um pedaço pequeno e ampliação dele (efeito de zoom)
#   Exemplo 3 -> recorte com formato livre (polígono), usando uma máscara (este)


########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Mesa.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0170.0-Recorte de Imagens/Output/Recorte de Imagem - Exemplo 3.png"

########################################################################
# Lendo a Imagem
########################################################################

imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Redefinindo o Tamanho da Imagem
########################################################################
# Reduz para 10%: a imagem fica com 346 de largura e 518 de altura.
# Os pontos do polígono abaixo precisam caber nesse tamanho.
imgBase = cv.resize (
                        imgBase,
                        (0,0),
                        fx=0.1,
                        fy=0.1,
                        interpolation = cv.INTER_AREA
                    )

########################################################################
# Definindo a Máscara e Pontos de Recorte da Imagem
########################################################################
# A máscara começa toda preta (zeros), com a mesma altura e largura da foto,
# mas com 1 canal só: imgBase.shape[0:2] = (altura, largura).
imgMascara = np.zeros(imgBase.shape[0:2], dtype=np.uint8)

# Os 6 cantos do polígono, em (x, y) = (coluna, linha), na ordem em que são
# ligados: o último ponto se liga de volta ao primeiro.
# O cv.drawContours exige números inteiros de 32 bits (np.int32).
ptsRecorte = np.array( [
                        [
                           [100,350],
                           [120,400],
                           [310,350],
                           [340,200],
                           [340,20],
                           [25,120]
                        ]
                       ], dtype=np.int32 )


########################################################################
# Recorta a Imagem nos Pontos Definidos
########################################################################
# Pinta o polígono de branco (255) dentro da máscara.
#   [ptsRecorte] -> lista de contornos (aqui só um)
#   -1           -> desenha todos os contornos da lista
#   255          -> cor branca (a máscara tem 1 canal, então basta 1 número)
#   -1           -> espessura negativa = PREENCHER por dentro, não só a borda
#   cv.LINE_AA   -> borda suavizada (sem "escadinha")
cv.drawContours(imgMascara, [ptsRecorte], -1, 255, -1, cv.LINE_AA)

########################################################################
# Exclui o Fundo Original, Recupera (x,y,w,h) e Recorta a Imagem
########################################################################
# O cv.bitwise_and com mask mantém o pixel da foto onde a máscara é branca
# e coloca preto (0, 0, 0) onde a máscara é preta. A foto continua inteira
# no tamanho (346 x 518), só que com o fundo preto.
imgRecortadaTamanhoOriginal = cv.bitwise_and ( imgBase, imgBase, mask = imgMascara)

# O cv.boundingRect acha o MENOR retângulo que contém o polígono e devolve
# (x, y, w, h) = (coluna inicial, linha inicial, largura, altura).
# Depois é só fatiar, lembrando a ordem [linhas, colunas]:
#   [y : y + h, x : x + w]
Recorte = cv.boundingRect(ptsRecorte)
x, y, w, h = Recorte
print("Retângulo que envolve o polígono (x, y, w, h):", Recorte)
imgRecortada = imgRecortadaTamanhoOriginal[y : y + h, x : x + w]

########################################################################
# Criando o Background Branco
########################################################################
# Começa com uma imagem toda branca (255 em todos os pixels e canais).
# O cv.bitwise_not inverte as cores (255 vira 0), mas, com mask, só inverte
# onde a máscara é branca. Resultado: preto DENTRO do polígono e branco FORA.
imgBackBranco = np.ones_like(imgBase, np.uint8)*255
cv.bitwise_not(imgBackBranco, imgBackBranco, mask=imgMascara)

########################################################################
# Juntando as Imagens para Resultado com Fundo Branco
########################################################################
# Soma pixel a pixel as duas imagens, que se encaixam como peças de quebra-cabeça:
#   FORA do polígono:   255 (fundo branco) +  0 (recorte preto)   = 255 -> branco
#   DENTRO do polígono:   0 (fundo preto)  + pixel da foto        = pixel da foto
# Como uma das parcelas é sempre 0, a soma nunca passa de 255.
imgFundoBranco = imgBackBranco + imgRecortadaTamanhoOriginal

########################################################################
# Convertendo para Matplotlib
########################################################################
# O OpenCV guarda as cores como B, G, R e o Matplotlib espera R, G, B.
# A máscara tem 1 canal: o GRAY2RGB copia o cinza para 3 canais, senão o
# plt.imshow a pintaria com um mapa de cores (roxo e amarelo).
imgBase = cv.cvtColor ( imgBase, cv.COLOR_BGR2RGB )
imgMascara = cv.cvtColor ( imgMascara, cv.COLOR_GRAY2RGB )
imgRecortada = cv.cvtColor ( imgRecortada, cv.COLOR_BGR2RGB )
imgRecortadaTamanhoOriginal = cv.cvtColor ( imgRecortadaTamanhoOriginal, cv.COLOR_BGR2RGB )
imgFundoBranco = cv.cvtColor ( imgFundoBranco, cv.COLOR_BGR2RGB )

########################################################################
# Apresentando a Imagem
########################################################################

Grafico = plt.figure( figsize=(10,8) )

Grafico.add_subplot(2,3,1)
plt.imshow( imgBase )
plt.title("Imagem Original")

Grafico.add_subplot(2,3,2)
plt.imshow(imgMascara )
plt.title("Imagem Máscara")

Grafico.add_subplot(2,3,3)
plt.imshow(imgRecortadaTamanhoOriginal )
plt.title("Imagem Cortada \nTamanho Original")

Grafico.add_subplot(2,3,4)
plt.imshow(imgFundoBranco )
plt.title("Imagem Cortada \nFundo Branco")

Grafico.add_subplot(2,3,5)
plt.imshow(imgRecortada )
plt.title("Imagem Cortada")

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
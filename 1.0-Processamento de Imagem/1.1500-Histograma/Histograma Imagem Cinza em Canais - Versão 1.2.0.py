# HISTOGRAMA DE UMA IMAGEM EM TONS DE CINZA
# O que este programa faz:
#   Lê a foto do farol em tons de cinza, conta quantos pixels existem de cada
#   valor (de 0 = preto até 255 = branco) e mostra esse gráfico ao lado da foto.
# O que é um histograma:
#   É como uma contagem de votos: cada pixel "vota" no seu valor de cinza, e o
#   gráfico mostra quantos votos cada valor recebeu.
#   Ex.: se 1.800 pixels valem 50, a curva fica na altura 1.800 no ponto 50.
#   Curva concentrada à esquerda = foto escura; à direita = foto clara.
# Por que está FORA da pasta Apoio:
#   Este é o jeito do dia a dia: o OpenCV conta os pixels (cv.calcHist) e o
#   Matplotlib desenha o gráfico pronto, com eixos e a quantidade REAL de pixels.
#   Os programas da pasta Apoio desenham o mesmo gráfico "à mão", com o
#   OpenCV, para mostrar o que acontece por dentro.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
from matplotlib import pyplot as plt

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Farol.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0150.0-Histograma/Output/FarolOut.jpg"

########################################################################
# Lendo a Imagem
########################################################################

# cv.IMREAD_GRAYSCALE já lê a imagem em tons de cinza: 1 número por pixel.
ImagemBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_GRAYSCALE )

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Gerando o Histograma
########################################################################
# cv.calcHist([imagem], [canal], máscara, [nº de caixinhas], [faixa de valores])
#   [ImagemBase] -> a imagem vai dentro de uma lista (a função aceita várias)
#   [0]          -> canal 0; a imagem cinza só tem esse canal
#   None         -> sem máscara: conta a imagem inteira
#   [256]        -> 256 "caixinhas", uma para cada valor de 0 a 255
#   [0, 256]     -> faixa contada; o 256 não entra, então vai de 0 até 255
# O resultado são 256 números: ImagemHistograma[50] = quantos pixels valem 50.
ImagemHistograma = cv.calcHist([ImagemBase], [0], None, [256], [0, 256])

# O plt.imshow pinta imagens de 1 canal com um mapa de cores (do roxo ao
# amarelo). Copiando o cinza para 3 canais iguais, a foto aparece em cinza mesmo.
ImagemBase = cv.cvtColor(ImagemBase, cv.COLOR_GRAY2RGB)

########################################################################
# Apresentação dos Resultados
########################################################################

Grafico = plt.figure(figsize=(10,8))

# O plt.plot liga os 256 valores com uma linha: eixo X = valor de cinza,
# eixo Y = quantidade de pixels com aquele valor.
Grafico.add_subplot(1,2,1)
plt.plot(ImagemHistograma)
plt.xlabel("Intensidade", fontweight='bold', fontsize=11)
plt.ylabel("# de Pixels", fontweight='bold', fontsize=11)
plt.title("Histograma", fontweight='bold', fontsize=11)

Grafico.add_subplot(1,2,2)
plt.imshow(ImagemBase )
plt.title("Imagem Original", fontweight='bold', fontsize=11)

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
# HISTOGRAMA DE UMA IMAGEM COLORIDA, CANAL POR CANAL
# O que este programa faz:
#   Lê a foto colorida dos balões, separa a contagem em 3 canais (azul, verde
#   e vermelho) e desenha as 3 curvas no mesmo gráfico, cada uma na sua cor.
#   Cada curva mostra quantos pixels têm cada intensidade (0 a 255) naquela cor.
#   Ex.: se a foto tem muito céu azul claro, a curva azul fica alta perto
#   do 255; se quase não tem vermelho, a curva vermelha fica alta perto do 0.
# Por que está FORA da pasta Apoio:
#   Este é o jeito do dia a dia: o OpenCV conta os pixels (cv.calcHist) e o
#   Matplotlib desenha o gráfico pronto, com eixos, legenda e a quantidade
#   REAL de pixels. O programa "Histograma em Modo Curva em Imagem Colorida",
#   da pasta Apoio, desenha as mesmas 3 curvas à mão, com o OpenCV.


########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
from matplotlib import pyplot as plt

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Baloes.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0150.0-Histograma/Output/BaloesOut.jpg"

########################################################################
# Lendo a Imagem
########################################################################

# Sem a opção de cinza, o cv.imread lê a imagem colorida: 3 canais na ordem B, G, R.
ImagemBase = cv.imread ( dirCaminhoImagem )

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Calculando o Histograma
########################################################################
# Um cv.calcHist para cada canal. O segundo argumento escolhe o canal e
# segue a ordem B, G, R do OpenCV: [0] = azul, [1] = verde, [2] = vermelho.
# Cada resultado são 256 números, um para cada valor de 0 a 255.
# Ex.: HistogramaAzul[200] = quantos pixels têm o valor 200 no canal azul.
HistogramaAzul     = cv.calcHist([ImagemBase], [0], None, [256], [0, 256])
HistogramaVerde    = cv.calcHist([ImagemBase], [1], None, [256], [0, 256])
HistogramaVermelho = cv.calcHist([ImagemBase], [2], None, [256], [0, 256])

########################################################################
# Apresentando o Resultado
########################################################################

Grafico = plt.figure(figsize=(10,8))

# As 3 curvas no mesmo gráfico. O label é o nome que aparece na legenda.
Grafico.add_subplot(1,2,1)
plt.plot(HistogramaAzul, color = "b", label= "Azul" )
plt.plot(HistogramaVerde, color = "g", label= "Verde" )
plt.plot(HistogramaVermelho, color = "r", label= "Vermelho" )
plt.xlim([0,256])
plt.xlabel("Intensidade", fontweight='bold', fontsize=11)
plt.ylabel("# de Pixels", fontweight='bold', fontsize=11)
plt.legend ()
plt.title("Histograma", fontweight='bold', fontsize=11)

# O OpenCV guarda as cores como B, G, R e o Matplotlib espera R, G, B.
# Sem converter, o azul e o vermelho da foto trocariam de lugar.
ImagemBase = cv.cvtColor(ImagemBase, cv.COLOR_BGR2RGB)
Grafico.add_subplot(1,2,2)
plt.imshow(ImagemBase )
plt.title("Imagem\nOriginal", fontweight='bold', fontsize=11)

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
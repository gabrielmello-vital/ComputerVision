# HISTOGRAMA EM MODO LINHA - ANTES E DEPOIS DA EQUALIZAÇÃO (DESENHADO À MÃO)
# O que este programa faz:
#   Lê a foto dos balões em tons de cinza, aplica a EQUALIZAÇÃO DE HISTOGRAMA
#   (cv.equalizeHist) e mostra lado a lado:
#     linha de cima  -> foto original  + histograma da original
#     linha de baixo -> foto equalizada + histograma da equalizada
# O que é equalizar:
#   É "espalhar" os tons de cinza para usar a faixa inteira de 0 a 255.
#   Ex.: numa foto apagada, quase todos os pixels ficam entre 60 e 180 e as
#   barras ficam espremidas no meio. Depois de equalizar, os mais escuros
#   descem para perto de 0 e os mais claros sobem para perto de 255:
#   as barras se espalham pelo gráfico e a foto ganha contraste.
# Por que está na pasta Apoio:
#   O gráfico é desenhado à mão com o OpenCV (igual ao "Modo Linha"), para
#   mostrar como ele é montado. Este é o único programa da pasta que, além de
#   mostrar o histograma, também MUDA a imagem.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

########################################################################
# Funções de Uso Geral
########################################################################
def HistogramaLinha(imgBase):
    # 1. Cria uma "folha" branca com 300 linhas de altura e 256 colunas de largura.
    #    Cada coluna representa um valor de cinza: coluna 0 = preto, coluna 255 = branco.
    CorBranca = (255, 255, 255)
    imgGrafico = np.full((300, 256, 3), CorBranca, dtype=np.uint8)

    # 2. Conta quantos pixels existem de cada valor (0 a 255).
    ItemHistograma = cv.calcHist([imgBase], [0], None, [256], [0, 256])

    # 3. Regra de três para caber na folha: a maior contagem vira 255 e a menor vira 0.
    cv.normalize(ItemHistograma, ItemHistograma, 0, 255, cv.NORM_MINMAX)

    # 4. Arredonda para inteiro (não existe pixel na posição 127,5) e usa o
    #    flatten para deixar tudo numa lista simples de 256 números.
    #    (Dependendo da versão do OpenCV, o calcHist devolve uma coluna com
    #    formato (256, 1) ou uma lista com formato (256,); com o flatten
    #    o resultado fica sempre igual.)
    Alturas = np.int32(np.around(ItemHistograma)).flatten()

    # 5. Desenha uma barra vertical para cada valor de cinza, de (x, 0) até (x, altura).
    #    O int() transforma o número do NumPy num inteiro comum do Python.
    for xPts, yPts in enumerate(Alturas):
        cv.line(imgGrafico, (xPts, 0), (xPts, int(yPts)), (0, 0, 0))

    # 6. A linha 0 da imagem fica EM CIMA; o np.flipud vira a imagem para
    #    as barras ficarem "em pé".
    imgResultado = np.flipud(imgGrafico)
    return (imgResultado)

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Baloes.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

########################################################################
# Lendo a Imagem
########################################################################

# cv.IMREAD_GRAYSCALE já lê a imagem em tons de cinza: 1 número por pixel.
# (O cv.equalizeHist só funciona em imagens de 1 canal.)
ImagemBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_GRAYSCALE)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

# Reduz a foto para 30% do tamanho, só para ela ficar menor na tela.
imgReduzida = cv.resize(ImagemBase, (0,0), fx=0.3, fy=0.3, interpolation = cv.INTER_AREA)

########################################################################
# Equalizando a Imagem e Executando os Histogramas
########################################################################
# O cv.equalizeHist devolve uma NOVA imagem, com os tons espalhados de 0 a 255.
# A imagem original continua igual em imgReduzida.
# Repare que o histograma equalizado fica com "falhas", como um pente: a
# equalização afasta os tons uns dos outros, mas não cria tons novos.
# Ex.: se a foto tinha 200 tons diferentes, continua com 200, só que
# espalhados de 0 a 255, e sobram colunas vazias entre eles.
imgEqualizada = cv.equalizeHist(imgReduzida)

# Calcula os dois histogramas, para comparar o antes e o depois.
imgHistOriginal = HistogramaLinha (imgReduzida)
imgHistEqualizada = HistogramaLinha (imgEqualizada)


########################################################################
# Convertendo para Matplotlib
########################################################################

# O plt.imshow pinta imagens de 1 canal com um mapa de cores (do roxo ao
# amarelo). Copiando o cinza para 3 canais iguais, a foto aparece em cinza mesmo.
imgReduzida = cv.cvtColor(imgReduzida, cv.COLOR_GRAY2RGB)
imgEqualizada = cv.cvtColor(imgEqualizada, cv.COLOR_GRAY2RGB)

########################################################################
# Apresentação dos Resultados
########################################################################
# Grade de 2 linhas x 2 colunas: o número final de add_subplot diz a posição
#   1 = em cima à esquerda    2 = em cima à direita
#   3 = embaixo à esquerda    4 = embaixo à direita
Grafico = plt.figure(figsize=(10,8))

Grafico.add_subplot(2,2,1)
plt.imshow(imgReduzida )
plt.title("Imagem Original", fontsize=11, weight='bold' )

Grafico.add_subplot(2,2,2)
plt.imshow(imgHistOriginal )
plt.title("Histograma Original", fontsize=11, weight='bold' )

Grafico.add_subplot(2,2,3)
plt.imshow(imgEqualizada )
plt.title("Imagem Equalizada", fontsize=11, weight='bold' )

Grafico.add_subplot(2,2,4)
plt.imshow(imgHistEqualizada )
plt.title("Histograma Equalizado", fontsize=11, weight='bold' )

plt.subplots_adjust ( left   = 0.1,
                      bottom = 0.1,
                      right  = 0.9,
                      top    = 0.9,
                      wspace = 0.3,
                      hspace = 0.3 )
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
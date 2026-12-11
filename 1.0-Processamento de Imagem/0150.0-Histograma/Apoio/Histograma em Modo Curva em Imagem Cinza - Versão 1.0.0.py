# HISTOGRAMA EM MODO CURVA - IMAGEM EM TONS DE CINZA (DESENHADO À MÃO
# O que este programa faz:
#   Lê a foto dos balões em tons de cinza, conta quantos pixels existem de cada
#   valor (de 0 = preto até 255 = branco) e DESENHA esse gráfico como uma curva
#   preta numa imagem branca, usando só o OpenCV.
# Por que está na pasta Apoio:
#   Os programas da pasta principal usam o Matplotlib, que entrega o gráfico
#   pronto, com eixos e números. Aqui a ideia é mostrar o que acontece por dentro:
#   o gráfico também é uma imagem (uma matriz de pixels) e dá para montá-lo passo
#   a passo, como quem desenha com régua em papel quadriculado.
#   Por isso o resultado não tem eixos, e a altura da curva vai de 0 a 255
#   (é uma escala, não a quantidade real de pixels).


########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

########################################################################
# Funções de Uso Geral
########################################################################
def HistogramaCurva (imgBase):
    # 1. Cria uma "folha" branca com 300 linhas de altura e 256 colunas de largura.
    #    Cada coluna representa um valor de cinza: coluna 0 = preto, coluna 255 = branco.
    CorBranca = (255, 255, 255)
    imgGrafico = np.full((300, 256, 3), CorBranca, dtype=np.uint8)

    # Uma cor de linha para cada canal. A imagem cinza tem só 1 canal, então
    # a lista tem 1 cor (preto) e o laço abaixo roda 1 vez só.
    # (Na versão colorida a lista tem 3 cores e o laço roda 3 vezes.)
    CorLinha = [(0, 0, 0)]

    # Posições do eixo X: 0, 1, 2, ..., 255 (uma para cada valor de cinza).
    EixoX = np.arange(256)

    for Canal, Cor in enumerate(CorLinha):
        # 2. Conta quantos pixels existem de cada valor (de 0 a 255).
        #    Ex.: ItemHistograma[50] = quantos pixels da imagem valem 50.
        ItemHistograma = cv.calcHist([imgBase], [Canal], None, [256], [0, 256])

        # 3. Ajusta as alturas para caberem na folha. Um valor pode aparecer em
        #    mais de 2.000 pixels, mas a folha só tem 300 de altura.
        #    NORM_MINMAX faz uma regra de três: a maior contagem vira 255 e a
        #    menor vira 0. Ex.: se a maior é 2.000, uma contagem de 1.000 vira 127,5.
        cv.normalize(ItemHistograma, ItemHistograma, 0, 255, cv.NORM_MINMAX)

        # 4. Arredonda para número inteiro, porque não existe pixel na posição 127,5,
        #    e usa o flatten para deixar tudo numa lista simples de 256 números.
        #    (Dependendo da versão do OpenCV, o calcHist devolve uma coluna com
        #    formato (256, 1) ou uma lista com formato (256,); com o flatten
        #    o resultado fica sempre igual.)
        Alturas = np.int32(np.around(ItemHistograma)).flatten()

        # 5. Junta cada X com a sua altura, formando pares (x, y):
        #    [[0, 12], [1, 15], ..., [255, 3]]
        Pontos = np.int32(np.column_stack((EixoX, Alturas)))

        # 6. Liga os 256 pontos com pequenas retas, formando a curva.
        #    False = não fecha a figura (não liga o último ponto ao primeiro).
        cv.polylines(imgGrafico, [Pontos], False, Cor)

    # 7. Numa imagem, a linha 0 fica EM CIMA. Como desenhamos a altura 0 na
    #    linha 0, a curva ficou de cabeça para baixo. O np.flipud ("flip up-down")
    #    vira a imagem verticalmente para o gráfico ficar na posição normal.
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
ImagemBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_GRAYSCALE)


########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

# Reduz a foto para 30% do tamanho, só para ela ficar menor na tela.
# O formato do histograma quase não muda: cada valor só recebe menos pixels.
imgReduzida = cv.resize(ImagemBase, (0,0), fx=0.3, fy=0.3, interpolation = cv.INTER_AREA)


########################################################################
# Executando o Histograma
########################################################################

imgCurva = HistogramaCurva (imgReduzida)

########################################################################
# Convertendo para Matplotlib
########################################################################

# O plt.imshow pinta imagens de 1 canal com um mapa de cores (do roxo ao
# amarelo). Copiando o cinza para 3 canais iguais, a foto aparece em cinza mesmo.
imgReduzida = cv.cvtColor(imgReduzida, cv.COLOR_GRAY2RGB)


########################################################################
# Apresentação dos Resultados
########################################################################

Grafico = plt.figure(figsize=(10,6))

Grafico.add_subplot(1,2,1)
plt.imshow(imgReduzida )
plt.title("Imagem Original", fontsize=11, weight='bold' )

Grafico.add_subplot(1,2,2)
plt.imshow(imgCurva )
plt.title("Histograma", fontsize=11, weight='bold' )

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
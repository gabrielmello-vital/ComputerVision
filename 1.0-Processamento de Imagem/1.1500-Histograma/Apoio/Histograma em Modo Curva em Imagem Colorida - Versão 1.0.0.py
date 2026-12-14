# HISTOGRAMA EM MODO CURVA - IMAGEM COLORIDA (DESENHADO À MÃO)
# O que este programa faz:
#   Lê a foto colorida dos balões e desenha 3 curvas numa imagem branca, uma
#   para cada canal: azul, verde e vermelho. Cada curva mostra quantos pixels
#   têm cada intensidade (de 0 a 255) naquela cor.
#   Ex.: se a foto tem muito céu azul claro, a curva azul fica alta no lado
#   direito (valores perto de 255).
# Por que está na pasta Apoio:
#   É a mesma ideia da "Curva em Imagem Cinza", agora repetida para os 3 canais.
#   O gráfico é desenhado à mão com o OpenCV para mostrar como ele é montado.
#   O programa da pasta principal ("Histograma Imagem Colorida em Canais") faz
#   o mesmo gráfico com o Matplotlib, que já entrega eixos, legenda e a
#   quantidade real de pixels.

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
    #    Cada coluna representa uma intensidade: coluna 0 = 0, coluna 255 = 255.
    CorBranca = (255, 255, 255)
    imgGrafico = np.full((300, 256, 3), CorBranca, dtype=np.uint8)

    # Escolhe uma cor de linha para cada canal da imagem:
    #   - Imagem cinza (shape com 2 números: altura, largura) -> 1 curva preta
    #   - Imagem colorida (shape com 3 números, o último é 3) -> 3 curvas
    # As cores estão na ordem B, G, R do OpenCV, a mesma ordem dos canais:
    #   canal 0 = azul (255,0,0), canal 1 = verde (0,255,0), canal 2 = vermelho (0,0,255)
    if len(imgBase.shape) == 2:
        CorLinha = [ (0,0,0) ]
    elif imgBase.shape[2] == 3:
        CorLinha = [ (255,0,0), (0,255,0), (0,0,255) ]

    # Posições do eixo X: 0, 1, 2, ..., 255 (uma para cada intensidade).
    EixoX = np.arange(256)

    # O enumerate devolve a posição e o item da lista ao mesmo tempo:
    #   1ª volta: Canal = 0, Cor = azul   -> curva do canal azul
    #   2ª volta: Canal = 1, Cor = verde  -> curva do canal verde
    #   3ª volta: Canal = 2, Cor = vermelho -> curva do canal vermelho
    for Canal, Cor in enumerate(CorLinha):
        # 2. Conta quantos pixels têm cada valor (0 a 255) SÓ neste canal.
        ItemHistograma = cv.calcHist([imgBase], [Canal], None, [256], [0, 256])

        # 3. Regra de três para caber na folha: a maior contagem vira 255
        #    e a menor vira 0. Cada canal é ajustado separadamente, então todas
        #    as 3 curvas chegam até o topo.
        cv.normalize(ItemHistograma, ItemHistograma, 0, 255, cv.NORM_MINMAX)

        # 4. Arredonda para inteiro (não existe pixel na posição 127,5) e usa o
        #    flatten para deixar tudo numa lista simples de 256 números.
        #    (Dependendo da versão do OpenCV, o calcHist devolve uma coluna com
        #    formato (256, 1) ou uma lista com formato (256,); com o flatten
        #    o resultado fica sempre igual.)
        Alturas = np.int32(np.around(ItemHistograma)).flatten()

        # 5. Junta cada X com a sua altura: [[0, 12], [1, 15], ..., [255, 3]]
        Pontos = np.int32(np.column_stack((EixoX, Alturas)))

        # 6. Liga os 256 pontos com pequenas retas, na cor deste canal.
        cv.polylines(imgGrafico, [Pontos], False, Cor)

    # 7. A linha 0 da imagem fica EM CIMA, então as curvas saíram de cabeça
    #    para baixo. O np.flipud vira a imagem verticalmente.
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

# Sem a opção de cinza, o cv.imread lê a imagem colorida: 3 canais na ordem B, G, R.
ImagemBase = cv.imread ( dirCaminhoImagem )

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if ImagemBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

# Reduz a foto para 30% do tamanho, só para ela ficar menor na tela.
imgReduzida = cv.resize(ImagemBase, (0,0), fx=0.3, fy=0.3, interpolation = cv.INTER_AREA)


########################################################################
# Executando o Histograma
########################################################################

imgCurva = HistogramaCurva (imgReduzida)


########################################################################
# Convertendo para Matplotlib
########################################################################

# O OpenCV guarda as cores como B, G, R e o Matplotlib espera R, G, B.
# Sem converter, o azul e o vermelho trocariam de lugar, tanto na foto
# quanto nas curvas (a curva azul apareceria vermelha).
imgReduzida = cv.cvtColor(imgReduzida, cv.COLOR_BGR2RGB)
imgCurva = cv.cvtColor(imgCurva, cv.COLOR_BGR2RGB)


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
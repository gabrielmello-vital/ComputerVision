# HISTOGRAMA EM MODO LINHA - IMAGEM EM TONS DE CINZA (DESENHADO À MÃO)
# O que este programa faz:
#   Lê a foto dos balões em tons de cinza e desenha o histograma como um
#   gráfico de BARRAS: uma barra vertical preta para cada valor de 0 a 255.
#   Quanto mais pixels têm aquele valor, mais alta é a barra.
# Diferença para o "Modo Curva":
#   No Modo Curva os 256 pontos são ligados por uma linha (cv.polylines).
#   Aqui cada ponto vira uma barra que sai do chão (cv.line), e a área
#   embaixo da curva fica toda pintada.
# Por que está na pasta Apoio:
#   O gráfico é desenhado à mão com o OpenCV, para mostrar como ele é montado.
#   Os programas da pasta principal usam o Matplotlib, que entrega o gráfico pronto.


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
    #    Canal [0] porque a imagem cinza só tem um canal.
    ItemHistograma = cv.calcHist([imgBase], [0], None, [256], [0, 256])

    # 3. Regra de três para caber na folha: a maior contagem vira 255
    #    e a menor vira 0. Ex.: se a maior é 2.000, uma contagem de 1.000 vira 127,5.
    cv.normalize(ItemHistograma, ItemHistograma, 0, 255, cv.NORM_MINMAX)

    # 4. Arredonda para inteiro (não existe pixel na posição 127,5) e usa o
    #    flatten para deixar tudo numa lista simples de 256 números.
    #    (Dependendo da versão do OpenCV, o calcHist devolve uma coluna com
    #    formato (256, 1) ou uma lista com formato (256,); com o flatten
    #    o resultado fica sempre igual.)
    Alturas = np.int32(np.around(ItemHistograma)).flatten()

    # 5. Desenha uma barra para cada valor de cinza.
    #    O enumerate devolve a posição e o item: xPts = 0, 1, ..., 255
    #    e yPts = a altura daquele valor. O int() transforma o número do
    #    NumPy num inteiro comum do Python, que é o que o cv.line espera.
    #    ATENÇÃO: o cv.line recebe os pontos como (x, y) = (coluna, linha),
    #    ao contrário da matriz, que é [linha, coluna].
    #    Ex.: valor 50 com altura 127 -> reta de (50, 0) até (50, 127).
    for xPts, yPts in enumerate(Alturas):
        cv.line(imgGrafico, (xPts, 0), (xPts, int(yPts)), (0, 0, 0))

    # 6. A linha 0 da imagem fica EM CIMA, então as barras saíram penduradas
    #    no "teto". O np.flipud vira a imagem verticalmente.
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
imgReduzida = cv.resize(ImagemBase, (0,0), fx=0.3, fy=0.3, interpolation = cv.INTER_AREA)


########################################################################
# Executando o Histograma
########################################################################

imgBarras = HistogramaLinha (imgReduzida)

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
plt.imshow(imgBarras )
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
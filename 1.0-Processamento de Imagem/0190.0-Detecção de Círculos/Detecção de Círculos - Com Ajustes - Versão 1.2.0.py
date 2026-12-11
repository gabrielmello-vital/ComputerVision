# DETECÇÃO DE CÍRCULOS - SEM AJUSTES
# O que este programa faz:
#   Procura círculos na foto do ciclista segurando a bicicleta, usando o
#   cv.HoughCircles direto na imagem em cinza, sem nenhum tratamento antes.
#   Desenha cada círculo encontrado em verde, com o centro em vermelho.
# O que acontece:
#   Ele acha 5 círculos, mas só 1 é uma roda de verdade. Os outros são
#   "círculos fantasmas": o céu, as nuvens, os raios da roda e as linhas do
#   chão têm muitas bordas pequenas, e algumas delas, por acaso, parecem
#   pedaços de círculo.
# Os 2 programas desta pasta:
#   Sem Ajustes -> HoughCircles direto na foto (este): acha círculos falsos
#   Com Ajustes -> os MESMOS parâmetros, mas a foto é suavizada antes:
#                  acha só as 2 rodas
#   Compare os dois para ver como o tratamento da imagem muda o resultado.
# Como o HoughCircles funciona (ideia geral):
#   1. Acha as bordas da imagem (lugares onde o brilho muda de repente).
#   2. Cada ponto de borda "vota" nos lugares onde poderia estar o centro de
#      um círculo que passa por ele.
#   3. Onde muitos votos se acumulam num mesmo ponto, ali está um centro.
#   É como várias pessoas apontando para o lugar de onde veio um barulho:
#   onde muitos dedos se cruzam, está a origem.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Bicicleta.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0190.0-Detecção de Círculos/Output/Detecao de Circulos - Sem Ajustes.png"

########################################################################
# Lendo a Imagem
########################################################################

imgBase = cv.imread ( dirCaminhoImagem )

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Reduzindo o Tamanho da Imagem
########################################################################
# A foto tem 3648 x 4560 pixels. Com 20% ela fica com 730 x 912, que cabe
# na tela e deixa a busca bem mais rápida (menos pixels para votar).
imgBase = cv.resize(imgBase,(0,0), fx=0.2, fy=0.2, interpolation = cv.INTER_AREA)

########################################################################
# Convertendo para Cinza (Requerimento)
########################################################################

# O HoughCircles só aceita imagem de 1 canal: ele procura bordas, e para
# isso basta saber o quanto cada pixel é claro ou escuro.
imgCinza = cv.cvtColor(imgBase, cv.COLOR_BGR2GRAY)

########################################################################
# Buscando a Existência de Círculos
########################################################################
# Os parâmetros do cv.HoughCircles:
#   imgCinza         -> imagem em cinza onde procurar
#   cv.HOUGH_GRADIENT -> método: usa as bordas e a direção delas
#   dp = 0.9         -> tamanho da "tabela de votos" em relação à imagem.
#                       1 = mesmo tamanho; menor que 1 = tabela um pouco maior
#                       (mais detalhada); maior que 1 = tabela menor (mais rápido)
#   minDist = 300    -> distância mínima, em pixels, entre dois centros.
#                       Evita achar vários círculos quase no mesmo lugar.
#   param1 = 200     -> quão forte uma borda precisa ser para contar
#                       (valor alto = só as bordas bem marcadas)
#   param2 = 40      -> votos mínimos para aceitar um círculo.
#                       Menor = acha mais círculos (inclusive falsos);
#                       maior = acha menos, só os mais "certos"
#   minRadius = 50   -> menor raio procurado, em pixels
#   maxRadius = 400  -> maior raio procurado, em pixels
Circulos = cv.HoughCircles (
                            imgCinza,
                            cv.HOUGH_GRADIENT,
                            dp = 0.9,
                            minDist = 300,
                            param1 = 200,
                            param2 = 40,
                            minRadius = 50,
                            maxRadius = 400)

# Se nenhum círculo for encontrado, o HoughCircles devolve None (nada).
# Sem esta checagem, a linha do np.around mais abaixo daria erro.
if Circulos is None:
    print( "Nenhum círculo foi encontrado." )
    exit ()

########################################################################
# Mostrando o Círculo
########################################################################
# O resultado vem com números quebrados (ex.: 204.3) e dentro de uma lista
# extra: formato (1, quantidade, 3). Cada círculo tem 3 números: x, y, raio.
# O np.around arredonda e o np.uint16 transforma em inteiros, porque o
# cv.circle desenha em posições de pixel (números inteiros).
lstCirculos = np.uint16(np.around(Circulos))
imgCirculos = imgBase.copy()

print( "Círculos encontrados:", lstCirculos.shape[1] )

# lstCirculos[0, :] = a lista dos círculos (o [0] tira a lista extra)
# Para cada círculo: i[0] = x do centro, i[1] = y do centro, i[2] = raio
for i in lstCirculos[0, :]:
    print( "   centro (x, y) = (", i[0], ",", i[1], ")   raio =", i[2] )

    # Contorno do círculo, verde (B, G, R = 0, 255, 128), espessura 5
    cv.circle(imgCirculos, (i[0], i[1]), i[2], (0, 255, 128), 5)

    # Centro: um círculo de raio 2, vermelho, que aparece como um ponto
    cv.circle(imgCirculos, (i[0], i[1]), 2, (0, 0, 255), 5)

########################################################################
# Apresentando a Imagem
########################################################################

cv.imwrite ( dirCaminhoOutput, imgCirculos )
cv.imshow ( "Deteccao de Circulos - Sem Ajustes", imgCirculos )
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
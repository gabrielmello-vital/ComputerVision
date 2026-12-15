# DETECÇÃO DE CÍRCULOS - COM AJUSTES
# O que este programa faz:
#   Procura círculos na mesma foto do ciclista, com os MESMOS parâmetros do
#   cv.HoughCircles do programa "Sem Ajustes". A diferença é que, antes da
#   busca, a imagem passa por dois tratamentos que apagam os detalhes pequenos:
#     1. Desfoque (GaussianBlur)
#     2. Abertura e fechamento (morphologyEx)
#   Resultado: ele acha só as 2 rodas, sem os círculos falsos.
# Por que funciona:
#   Os círculos falsos nascem de bordas pequenas e bagunçadas (nuvens, raios
#   da roda, textura do chão). O desfoque e a morfologia "lixam" essas bordas,
#   e sobram só as bordas grandes e firmes, como as das rodas.
#   É como apertar os olhos para ver só o formato geral das coisas.
# Os 2 programas desta pasta:
#   Sem Ajustes -> HoughCircles direto na foto: acha círculos falsos
#   Com Ajustes -> os mesmos parâmetros, com a foto tratada antes (este)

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
dirCaminhoOutput = "./1.0-Processamento de Imagem/0190.0-Detecção de Círculos/Output/Detecao de Circulos - Com Ajustes.png"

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

# A foto tem 3648 x 4560 pixels. Com 20% ela fica com 730 x 912.
imgBase = cv.resize(imgBase,(0,0), fx=0.2, fy=0.2, interpolation = cv.INTER_AREA)

########################################################################
# Convertendo para Cinza (Requerimento)
########################################################################

# O HoughCircles só aceita imagem de 1 canal.
imgCinza = cv.cvtColor(imgBase, cv.COLOR_BGR2GRAY)

########################################################################
# Reduzindo o Ruído
########################################################################
# O GaussianBlur troca cada pixel por uma média dos vizinhos numa janela de
# 9 x 9 (os mais perto do centro pesam mais). Detalhes pequenos, como os
# raios finos da roda e a textura do chão, se misturam com o fundo e quase
# somem; as bordas grandes, como o pneu, continuam visíveis.
# O 0 no final pede para o OpenCV calcular sozinho o quanto desfocar.
imgCinza = cv.GaussianBlur(imgCinza,(9,9),0)

########################################################################
# Reduzindo os Detalhes
########################################################################
# A morfologia passa um "pincel" (o kernel) sobre a imagem. Aqui o pincel
# é um quadradinho de 5 x 5 pixels.
#   MORPH_OPEN (abertura)    -> apaga pontinhos CLAROS menores que o pincel
#   MORPH_CLOSE (fechamento) -> fecha buraquinhos ESCUROS menores que o pincel
# (este assunto é explicado em detalhe no módulo 0460 - Transformação Morfológica)
# Curiosidade: só com o desfoque, o HoughCircles já acha as 2 rodas, mas pelo
# PNEU (o círculo de fora, raio de uns 106 pixels). Com a morfologia, ele
# passa a achar o ARO (o círculo de dentro, raio de uns 83 pixels).
kernel = np.ones((5,5),np.uint8)
imgCinza = cv.morphologyEx(imgCinza, cv.MORPH_OPEN, kernel)
imgCinza = cv.morphologyEx(imgCinza, cv.MORPH_CLOSE, kernel)

########################################################################
# Buscando a Existência de Círculos
########################################################################
# Os mesmos parâmetros do programa "Sem Ajustes" (lá cada um está explicado):
#   dp = 0.9         -> tamanho da "tabela de votos" em relação à imagem
#   minDist = 300    -> distância mínima entre dois centros
#   param1 = 200     -> quão forte uma borda precisa ser para contar
#   param2 = 40      -> votos mínimos para aceitar um círculo
#   minRadius / maxRadius -> menor e maior raio procurados
# Atenção ao minDist: os centros das duas rodas estão a uns 305 pixels um
# do outro, só um pouco mais que 300. Com minDist = 350, uma das rodas
# seria descartada por estar "perto demais" da outra.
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
if Circulos is None:
    print( "Nenhum círculo foi encontrado." )
    exit ()

########################################################################
# Mostrando o Círculo
########################################################################
# Arredonda e transforma em inteiros: o cv.circle desenha em posições de pixel.
# Cada círculo tem 3 números: x do centro, y do centro e raio.
lstCirculos = np.uint16(np.around(Circulos))
imgCirculos = imgBase.copy()

print( "Círculos encontrados:", lstCirculos.shape[1] )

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
cv.imshow ( "Deteccao de Circulos - Com Ajustes", imgCirculos )
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: pip install numpy matplotlib scikit-image opencv-python

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Farol.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

Fator = 1.03          # a cada quadro, a imagem fica 3% mais clara
NumeroQuadros = 60    # quantos quadros tem a animação
Atraso = 40           # tempo de cada quadro em milissegundos (40 ms = 25 quadros por segundo)

########################################################################
# Lendo a Imagem em Tons de Cinza
########################################################################
# Cada pixel vira um único número de 0 (preto) a 255 (branco).
imgOriginal = cv.imread(dirCaminhoImagem, cv.IMREAD_GRAYSCALE)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgOriginal is None:
   print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
   exit()

########################################################################
# Multiplicar a Imagem por uma Constante > 1 produz imagem mais brilhante
########################################################################
# A cada quadro k, a imagem ORIGINAL é multiplicada por Fator elevado a k:
#  k = 0  -> x 1,00 (igual à original)
#  k = 10 -> x 1,34
#  k = 59 -> x 5,72
# Calcular sempre a partir da original evita que os arredondamentos se
# acumulem de um quadro para o outro.
# np.clip(..., 0, 255) "trava" o resultado entre 0 e 255: o que passar de
# 255 vira 255 (branco). Sem isso, o uint8 "dá a volta" (ex.: 300 vira 44)
# e pixels muito claros ficariam escuros de repente.
for k in range(NumeroQuadros):

    imgClara = np.clip(imgOriginal * Fator**k, 0, 255).astype(np.uint8)

    # Junta a original (esquerda) e a clareada (direita) numa imagem só.
    # axis=1 junta lado a lado; axis=0 juntaria uma em cima da outra.
    imgResultado = np.concatenate((imgOriginal, imgClara), axis=1)

    cv.imshow("Resultado Obtido", imgResultado)
    cv.waitKey(Atraso)   # espera Atraso ms e passa para o próximo quadro

########################################################################
# Esperando o Usuário Fechar
########################################################################
# Depois da animação, a última imagem fica na tela até uma tecla ser
# apertada (com a janela selecionada).
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
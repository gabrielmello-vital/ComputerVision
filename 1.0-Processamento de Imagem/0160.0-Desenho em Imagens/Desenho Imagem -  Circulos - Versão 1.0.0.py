# EQUALIZAÇÃO DE UMA IMAGEM ESCURA
# Numa foto tirada no escuro, quase todos os pixels têm valores BAIXOS: o histograma
# fica todo amontoado do lado esquerdo (perto do 0), e os detalhes somem na sombra.
# A equalização "espalha" esses valores pela faixa inteira de 0 a 255, e os detalhes
# que estavam escondidos aparecem.
#
# Lembrando os dois gráficos:
#   Histograma (PDF): que FRAÇÃO dos pixels tem cada valor.
#   CDF (acumulada):  que fração dos pixels tem aquele valor OU MENOS (sobe de 0 a 1).
# Numa imagem que usa todos os valores por igual, a CDF é uma RETA (linha vermelha).
# Numa imagem escura, a CDF sobe muito rápido no começo (linha azul), porque quase
# todos os pixels já estão nos valores baixos.
#
# Como o programa equaliza: novo valor = CDF do valor x 255.
# Exemplo: se 80% dos pixels valem 40 ou menos, o 40 vira 0.80 x 255 = 204.
#          Um cinza quase preto (40) vira um cinza claro (204)!
# Cuidado: junto com os detalhes, o RUÍDO escondido na sombra também aparece,
# então a imagem pode ficar granulada.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
from skimage.exposure import histogram, cumulative_distribution

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Escuridao5.jpg"
NomeOutput = "Escuridao5Equalizada.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./Imagens/" + NomeOutput      # troque pela pasta Output do módulo

#
########################################################################
# Lendo a Imagem
########################################################################
#
imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

#
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem)
    exit ()

#
########################################################################
# Convertendo para Cinza
########################################################################
#
# O OpenCV mistura os canais B, G, R numa média ponderada e devolve uint8 (0 a 255)
imgCinza = cv.cvtColor(imgBase, cv.COLOR_BGR2GRAY)

#
########################################################################
# Calculando o Histograma e a CDF
########################################################################
#
FrqHistograma, ValHistograma = histogram(imgCinza)      # quantos pixels têm cada valor
PDF = FrqHistograma / FrqHistograma.sum()                # vira fração do total
CDF, ValCumulativa = cumulative_distribution(imgCinza)   # fração com valor <= v

#
########################################################################
# Equalizando
########################################################################
#
ValoresObjetivo = np.arange(256)                               # 0, 1, 2, ..., 255
FrequenciaObjetivo = np.linspace(0, 1, len(ValoresObjetivo))   # a reta de 0 a 1

# Para cada fração da CDF atual, acha o valor que tem essa MESMA fração na reta
NovosValores = np.interp(CDF, FrequenciaObjetivo, ValoresObjetivo)

# Tabela de troca: a posição v guarda o novo valor do pixel que valia v.
# A CDF só traz os valores que aparecem na imagem (do menor ao maior),
# então montamos a tabela inteira, de 0 a 255.
Tabela = np.zeros(256)
Tabela[ValCumulativa] = NovosValores
Tabela[ValCumulativa[-1]:] = NovosValores[-1]

imgEqualizada = Tabela[imgCinza].astype(np.uint8)

#
########################################################################
# Salvando o Resultado
########################################################################
#
if not cv.imwrite(dirCaminhoOutput, imgEqualizada):
    print("Não foi possível salvar em:", dirCaminhoOutput)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(11, 8))

Grafico.add_subplot (2, 2, 1)
plt.imshow (imgCinza, cmap="gray", vmin=0, vmax=255)
plt.title ("Imagem Original", fontsize=11, weight="bold")
plt.axis ("off")

Grafico.add_subplot (2, 2, 2)
plt.step (ValHistograma, PDF)
plt.xlim (0, 255)
plt.xlabel ("Valor da Intensidade")
plt.ylabel ("Fração de Pixels")
plt.title ("Histograma das Intensidades", fontsize=11, weight="bold")

Grafico.add_subplot (2, 2, 3)
plt.step (ValCumulativa, CDF, color="b", label="CDF atual")
plt.plot (ValoresObjetivo, FrequenciaObjetivo, color="r", label="CDF objetivo")
plt.legend ()
plt.xlim (0, 255)
plt.ylim (0, 1)
plt.xlabel ("Valor da Intensidade")
plt.ylabel ("Fração Cumulativa de Pixels")
plt.title ("CDF Atual x Objetivo", fontsize=11, weight="bold")

Grafico.add_subplot (2, 2, 4)
plt.imshow (imgEqualizada, cmap="gray", vmin=0, vmax=255)
plt.title ("Imagem Equalizada", fontsize=11, weight="bold")
plt.axis ("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
# EQUALIZAÇÃO DE HISTOGRAMA (imagem em tons de cinza)
# Fotos escuras, lavadas ou com pouco contraste usam só uma PARTE da faixa de 0 a 255.
# A equalização "espalha" os valores para a imagem usar a faixa inteira, o que
# aumenta o contraste. Aqui fazemos isso numa versão em CINZA da foto.
#
# Dois gráficos ajudam a entender:
#   PDF (histograma): para cada valor v, que FRAÇÃO dos pixels vale exatamente v.
#        Ex.: se 2% dos pixels valem 100, a PDF no 100 é 0.02.
#   CDF (acumulada):  para cada valor v, que fração dos pixels vale v OU MENOS.
#        Ex.: se 30% dos pixels valem 100 ou menos, a CDF no 100 é 0.30.
#        A CDF sempre sobe, de 0 até 1 (100% dos pixels).
# Numa imagem com todos os valores usados por igual, a CDF seria uma RETA de 0 a 1.
#
# Como o programa equaliza: troca cada valor pelo valor que teria a MESMA fração
# na reta. Na prática: novo valor = CDF do valor x 255.
# Exemplo: 30% dos pixels valem 100 ou menos -> o 100 vira 0.30 x 255 = 76.
#          90% dos pixels valem 150 ou menos -> o 150 vira 0.90 x 255 = 229.
# Assim, a faixa de 100 a 150 (estreita) passa a ocupar de 76 a 229 (larga).
# No gráfico de baixo, a linha verde é a CDF DEPOIS da correção: ela fica quase
# em cima da reta vermelha.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread
from skimage import img_as_ubyte
from skimage.color import rgb2gray
from skimage.exposure import histogram, cumulative_distribution

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Jantar.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

#
########################################################################
# Lendo a Imagem
########################################################################
#
# O imread do scikit-image já lê na ordem R, G, B (não precisa de cvtColor).
# Diferente do OpenCV, ele não devolve None: se não achar o arquivo, dá erro.
try:
   imgJantar = imread(dirCaminhoImagem)
except FileNotFoundError:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

#
########################################################################
# Convertendo para Tons de Cinza
########################################################################
#
# O rgb2gray mistura os 3 canais numa média ponderada (o verde pesa mais, porque o
# olho humano é mais sensível a ele) e devolve valores de 0 a 1 (float).
# O img_as_ubyte converte para inteiros de 0 a 255 (uint8).
imgCinza = img_as_ubyte(rgb2gray(imgJantar))

#
########################################################################
# Calculando a PDF e a CDF
########################################################################
#
FrqHistograma, ValHistograma = histogram(imgCinza)          # quantos pixels têm cada valor
PDF = FrqHistograma / FrqHistograma.sum()                    # vira fração do total
CDF, ValCumulativa = cumulative_distribution(imgCinza)       # fração com valor <= v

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

imgCorrigida = Tabela[imgCinza].astype(np.uint8)
CDFCorrigida, ValCorrigida = cumulative_distribution(imgCorrigida)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Figura, Grafico = plt.subplots(2, 2, figsize=(11, 8), constrained_layout=True)

Grafico[0, 0].imshow(imgCinza, cmap="gray", vmin=0, vmax=255)
Grafico[0, 0].set_title("Imagem Cinza Original", fontweight="bold", fontsize=9)
Grafico[0, 0].axis("off")

# PDF e CDF no mesmo gráfico: o twinx cria um segundo eixo Y, à direita,
# porque a PDF tem valores bem pequenos e a CDF vai até 1.
GraficoPDF = Grafico[0, 1]
GraficoCDF = GraficoPDF.twinx()
GraficoPDF.step(ValHistograma, PDF, color="b")
GraficoCDF.step(ValCumulativa, CDF, color="r")
GraficoPDF.set_ylabel("PDF (fração com cada valor)", color="b", fontweight="bold", fontsize=9)
GraficoCDF.set_ylabel("CDF (fração com valor <= v)", color="r", fontweight="bold", fontsize=9)
GraficoPDF.set_xlabel("Valor da intensidade", fontweight="bold", fontsize=9)
GraficoPDF.set_xlim(0, 255)
GraficoPDF.set_title("Histograma da Intensidade dos Pixels", fontweight="bold", fontsize=9)

Grafico[1, 0].step(ValCumulativa, CDF, color="b", label="CDF atual")
Grafico[1, 0].plot(ValoresObjetivo, FrequenciaObjetivo, color="r", label="CDF objetivo")
Grafico[1, 0].step(ValCorrigida, CDFCorrigida, color="g", linestyle="--", label="CDF depois da correção")
Grafico[1, 0].legend(fontsize=8)
Grafico[1, 0].set_xlim(0, 255)
Grafico[1, 0].set_xlabel("Valor da intensidade", fontweight="bold", fontsize=9)
Grafico[1, 0].set_title("CDF Atual x Objetivo", fontweight="bold", fontsize=9)

Grafico[1, 1].imshow(imgCorrigida, cmap="gray", vmin=0, vmax=255)
Grafico[1, 1].set_title("Imagem Cinza Corrigida", fontweight="bold", fontsize=9)
Grafico[1, 1].axis("off")

plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
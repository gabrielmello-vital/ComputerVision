#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: python -m pip install numpy matplotlib scikit-image opencv-python pandas

import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from skimage.io import imread
from skimage.util import img_as_ubyte

########################################################################
# Funções de Apoio
########################################################################
def EstatisticaCanal(imgImagem):
    Linhas = []
    for iCanal in range(3):
        Canal = imgImagem[:, :, iCanal]      # matriz 2D só com aquele canal
        Linhas.append((
            np.max(Canal),
            np.mean(Canal),
            np.median(Canal),
            np.percentile(Canal, 90),
            np.percentile(Canal, 95),
            np.percentile(Canal, 99),
        ))

    dfResultado = pd.DataFrame(
                                Linhas,
                                index=["Vermelho", "Verde", "Azul"],
                                columns=["Maximo", "Media", "Mediana", "Percentil_90", "Percentil_95", "Percentil_99"]
                              )
    return dfResultado


def CalculaDivisores(imgReferencia, PercentilVermelho, PercentilVerde, PercentilAzul):
    return [
                np.percentile(imgReferencia[:, :, 0], PercentilVermelho),
                np.percentile(imgReferencia[:, :, 1], PercentilVerde),
                np.percentile(imgReferencia[:, :, 2], PercentilAzul),
           ]


# Corrige o "véu" de cor (balanço de branco): DIVIDE cada canal da imagem
# pelo seu divisor. O divisor de cada cor vira 1,0 (o máximo) e o canal é
# "esticado" até o branco; quanto MENOR o divisor, MAIS aquela cor aumenta.
#   Ex.: pixel com verde 101 e divisor do verde 203 -> 101 / 203 = 0,5
# clip(0, 1) "trava" o que passar de 1 (vira branco) e img_as_ubyte
# converte de volta de 0,0-1,0 para 0-255 (formato de imagem).
def AplicaCorrecao(imgImagem, Divisores):
    return img_as_ubyte((imgImagem / Divisores).clip(0, 1))

########################################################################
# Definições Gerais
########################################################################
NomeImagem = "Praia.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

PercentilAzul = 99.75   # percentil do azul na correção da imagem inteira

LinhaHorizonte = 320    # linha da imagem onde o céu termina e o mar começa
                        # (para outra foto, olhe os números do eixo vertical
                        #  no gráfico e ajuste este valor)

########################################################################
# Lendo a Imagem
########################################################################
# imread (scikit-image) devolve a imagem em R, G, B e DÁ ERRO quando não
# acha o arquivo (diferente do cv.imread, que devolve None).
try:
    imgBase = imread(dirCaminhoImagem)
except FileNotFoundError:
    print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit()

# Se a imagem tiver transparência (4º canal, alfa), fica só com R, G, B.
imgBase = imgBase[:, :, :3]

########################################################################
# Mostrando a Imagem nos Diferentes Canais
########################################################################
# Cada canal é pintado com a sua cor: quanto mais forte a cor no desenho,
# mais daquela cor existe naquele ponto da foto (claro = pouca cor).
rgbLista = ["Reds", "Greens", "Blues"]
rgbTitulo = ["Canal Vermelho", "Canal Verde", "Canal Azul"]
Figura, Grafico = plt.subplots(1, 3, figsize=(12, 4))

for iCanal in range(3):
    Grafico[iCanal].imshow(imgBase[:, :, iCanal], cmap=rgbLista[iCanal])
    Grafico[iCanal].set_title(rgbTitulo[iCanal], fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# Identifica Qual o Canal Predominante
########################################################################
# Nesta foto de pôr do sol, o VERMELHO tem a média mais alta: é ele que
# está "sobrando" e deixa a foto rosada.
dfResultado = EstatisticaCanal(imgBase)
print(dfResultado)

########################################################################
# Aplica a Correção na Imagem Inteira
########################################################################
# Mesmo teste do Exemplo 1: 5 percentis para o vermelho e o verde
# (99, 95, 90, 85 e 80) e o azul quase sem mudança (99,75).
Figura, Grafico = plt.subplots(2, 3, figsize=(13, 7))

Grafico[0][0].imshow(imgBase)
Grafico[0][0].set_title("Original", fontsize=11)

Grafico[0][1].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, 99, 99, PercentilAzul)))
Grafico[0][1].set_title(f"Azul : {PercentilAzul}, Outros : 99", fontsize=11)

Grafico[0][2].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, 95, 95, PercentilAzul)))
Grafico[0][2].set_title(f"Azul : {PercentilAzul}, Outros : 95", fontsize=11)

Grafico[1][0].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, 90, 90, PercentilAzul)))
Grafico[1][0].set_title(f"Azul : {PercentilAzul}, Outros : 90", fontsize=11)

Grafico[1][1].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, 85, 85, PercentilAzul)))
Grafico[1][1].set_title(f"Azul : {PercentilAzul}, Outros : 85", fontsize=11)

Grafico[1][2].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, 80, 80, PercentilAzul)))
Grafico[1][2].set_title(f"Azul : {PercentilAzul}, Outros : 80", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# Melhorando a Correção em Partes
########################################################################
# O céu e o mar têm problemas diferentes, então cada parte recebe uma
# correção própria. A imagem é cortada na LinhaHorizonte:
#   imgBase[:LinhaHorizonte]  -> da linha 0 até antes da 320 (céu)
#   imgBase[LinhaHorizonte:]  -> da linha 320 até o final (mar)
imgCeu = imgBase[:LinhaHorizonte]
imgOceano = imgBase[LinhaHorizonte:]

# Aqui é o VERMELHO que fica quase igual (percentil alto) e o verde e o azul
# são esticados, para tirar o tom rosado. O mar recebe uma correção mais
# forte (92) que o céu (97,75).
# Os percentis são calculados sobre a imagem INTEIRA (imgBase), e a correção
# é aplicada só na parte (céu ou mar).
DivisoresCeu = CalculaDivisores(imgBase, 99.9, 97.75, 97.75)
DivisoresOceano = CalculaDivisores(imgBase, 99.75, 92, 92)

imgCeuAjustado = AplicaCorrecao(imgCeu, DivisoresCeu)
imgOceanoAjustado = AplicaCorrecao(imgOceano, DivisoresOceano)

Figura, Grafico = plt.subplots(2, 2, figsize=(10, 6))

Grafico[0][0].imshow(imgCeu)
Grafico[0][0].set_title("Céu Original", fontsize=11)

Grafico[0][1].imshow(imgCeuAjustado)
Grafico[0][1].set_title("Céu Ajustado", fontsize=11)

Grafico[1][0].imshow(imgOceano)
Grafico[1][0].set_title("Oceano Original", fontsize=11)

Grafico[1][1].imshow(imgOceanoAjustado)
Grafico[1][1].set_title("Oceano Ajustado", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# Resultado Final
########################################################################
# Junta o céu ajustado (em cima) e o mar ajustado (embaixo) numa imagem só.
# axis=0 junta uma em cima da outra; axis=1 juntaria lado a lado.
imgFinal = np.concatenate((imgCeuAjustado, imgOceanoAjustado), axis=0)

Figura, Grafico = plt.subplots(1, 1, figsize=(6, 6))
Grafico.imshow(imgFinal)
Grafico.set_title("Resultado Final", fontsize=11)
plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
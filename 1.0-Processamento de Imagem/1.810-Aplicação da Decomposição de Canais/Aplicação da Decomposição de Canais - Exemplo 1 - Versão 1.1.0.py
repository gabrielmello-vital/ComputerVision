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
# Calcula, para cada canal (vermelho, verde e azul), alguns números que
# resumem o quanto daquela cor existe na imagem, e devolve uma tabela.
#   Máximo     : o pixel mais forte daquele canal
#   Média      : a intensidade média
#   Mediana    : o valor do meio (metade dos pixels está abaixo dele)
#   Percentil 90, 95, 99 : o valor que deixa 90%, 95% ou 99% dos pixels abaixo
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


# Corrige o "véu" de cor da imagem (balanço de branco pelo percentil).
# Para cada canal, descobre o valor do percentil escolhido e DIVIDE o canal
# inteiro por esse valor. Assim, esse valor vira 1,0 (o máximo) e o canal
# é "esticado" até o branco.
#   Ex.: se o percentil 90 do vermelho é 172, todo pixel vermelho é dividido
#   por 172: o 172 vira 1,0 (branco) e o 86 vira 0,5.
# O azul usa um percentil mais alto (quase 100%), então ele é dividido por
# um número maior e é "esticado" MENOS que os outros. Isso diminui o excesso
# de azul em relação ao vermelho e ao verde.
def CorrigePercentil(imgImagem, PercentilOutros, PercentilAzul):
    Divisores = [
                    np.percentile(imgImagem[:, :, 0], PercentilOutros),   # vermelho
                    np.percentile(imgImagem[:, :, 1], PercentilOutros),   # verde
                    np.percentile(imgImagem[:, :, 2], PercentilAzul),     # azul
                ]

    # imgImagem / Divisores divide cada canal pelo seu divisor (broadcasting).
    # O resultado tem números decimais; clip(0, 1) "trava" tudo entre 0 e 1
    # (o que passar de 1 vira 1, ou seja, branco).
    imgCorrigida = (imgImagem / Divisores).clip(0, 1)

    # img_as_ubyte converte de volta de 0,0-1,0 para 0-255 (formato de imagem).
    return img_as_ubyte(imgCorrigida)

########################################################################
# Definições Gerais
########################################################################
NomeImagem = "Paisagem.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

PercentilAzul = 99.75   # percentil usado no azul (fica quase igual ao original)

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
# Cada canal é uma matriz 2D (um número por pixel). Para facilitar a
# leitura, cada uma é pintada com a cor do seu canal: quanto mais forte
# a cor no desenho, mais daquela cor existe naquele ponto da foto.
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
# Na tabela, o canal com Média e Mediana bem maiores que os outros é o
# que está "sobrando" na foto (numa foto azulada, é o azul).
dfResultado = EstatisticaCanal(imgBase)
print(dfResultado)


########################################################################
# Aplica a Correção
########################################################################
# Testa 5 percentis para o vermelho e o verde (99, 95, 90, 85 e 80).
# Quanto MENOR o percentil, MAIS esses canais são esticados e mais a foto
# perde o tom azul (mas, se exagerar, as partes claras viram branco puro).
Figura, Grafico = plt.subplots(2, 3, figsize=(13, 7))

Grafico[0][0].imshow(imgBase)
Grafico[0][0].set_title("Original", fontsize=11)

Grafico[0][1].imshow(CorrigePercentil(imgBase, 99, PercentilAzul))
Grafico[0][1].set_title(f"Azul : {PercentilAzul}, Outros : 99", fontsize=11)

Grafico[0][2].imshow(CorrigePercentil(imgBase, 95, PercentilAzul))
Grafico[0][2].set_title(f"Azul : {PercentilAzul}, Outros : 95", fontsize=11)

Grafico[1][0].imshow(CorrigePercentil(imgBase, 90, PercentilAzul))
Grafico[1][0].set_title(f"Azul : {PercentilAzul}, Outros : 90", fontsize=11)

Grafico[1][1].imshow(CorrigePercentil(imgBase, 85, PercentilAzul))
Grafico[1][1].set_title(f"Azul : {PercentilAzul}, Outros : 85", fontsize=11)

Grafico[1][2].imshow(CorrigePercentil(imgBase, 80, PercentilAzul))
Grafico[1][2].set_title(f"Azul : {PercentilAzul}, Outros : 80", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
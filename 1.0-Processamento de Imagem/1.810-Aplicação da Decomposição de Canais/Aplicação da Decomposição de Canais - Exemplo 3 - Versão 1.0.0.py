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
# Monta a tabela com máximo, média, mediana e percentis de cada canal.
# (explicação detalhada no Exemplo 1)
def EstatisticaCanal(imgImagem):
    Linhas = []
    for iCanal in range(3):
        Canal = imgImagem[:, :, iCanal]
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

# Acha o número de referência (percentil) de cada cor.
# (explicação detalhada no Exemplo 1)
def CalculaDivisores(imgReferencia, PercentilVermelho, PercentilVerde, PercentilAzul):
    return [
                np.percentile(imgReferencia[:, :, 0], PercentilVermelho),
                np.percentile(imgReferencia[:, :, 1], PercentilVerde),
                np.percentile(imgReferencia[:, :, 2], PercentilAzul),
           ]

# Divide a imagem pelos divisores, aplica o clip e volta para 0-255.
# Divisores pode ser uma lista com 3 números (um por cor) ou um número só
# (aí as 3 cores são divididas pelo mesmo valor).
# (explicação detalhada no Exemplo 1)
def AplicaCorrecao(imgImagem, Divisores):
    return img_as_ubyte((imgImagem / Divisores).clip(0, 1))

#######################################################################
# Definições Gerais
########################################################################
# Caminho relativo à raiz do repositório: rode o código com o terminal
# (ou o VS Code) aberto na pasta ComputerVision.
NomeImagem = "Predio.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

PercentilVermelho = 99.75   # nesta foto o vermelho está sobrando: ele fica quase igual

########################################################################
# Lendo a Imagem
########################################################################
try:
    imgBase = imread(dirCaminhoImagem)
except FileNotFoundError:
    print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit()

imgBase = imgBase[:, :, :3]   # se tiver canal alfa (transparência), descarta

########################################################################
# Mostrando a Imagem nos Diferentes Canais
########################################################################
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

dfResultado = EstatisticaCanal(imgBase)
print(dfResultado)

########################################################################
# Ajusta os Pontos pela Média, Mediana e Máximo
########################################################################
# Aqui a imagem INTEIRA é dividida por UM número só (o mesmo para as 3
# cores), calculado com todos os pixels de todos os canais juntos.
# Como as 3 cores são divididas pelo mesmo valor, a proporção entre elas
# não muda: a foto fica mais CLARA, mas o tom avermelhado CONTINUA.
#   - Média e mediana são valores "do meio", então dividir por eles quase
#     dobra os pixels, e boa parte da foto estoura para o branco.
#   - O máximo é perto de 255, então a foto quase não muda.
Figura, Grafico = plt.subplots(2, 2, figsize=(10, 8))

Grafico[0][0].imshow(imgBase)
Grafico[0][0].set_title("Imagem Original", fontsize=11)

Grafico[0][1].imshow(AplicaCorrecao(imgBase, np.mean(imgBase)))
Grafico[0][1].set_title("Ajustada pela Média", fontsize=11)

Grafico[1][0].imshow(AplicaCorrecao(imgBase, np.median(imgBase)))
Grafico[1][0].set_title("Ajustada pela Mediana", fontsize=11)

Grafico[1][1].imshow(AplicaCorrecao(imgBase, np.max(imgBase)))
Grafico[1][1].set_title("Ajustada pelo Máximo", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# Reduzindo o Vermelho
########################################################################
# Agora cada cor tem o SEU divisor:
#   - vermelho dividido pelo seu MÁXIMO (quase não muda)
#   - verde e azul divididos pela sua MÉDIA ou MEDIANA (valores baixos,
#     então eles aumentam MUITO)
# O verde e o azul sobem tanto que passam do vermelho, e a foto vai para o
# lado oposto: fica CIANO (a cor "contrária" do vermelho). É um exemplo de
# correção exagerada.
Figura, Grafico = plt.subplots(1, 3, figsize=(13, 4))

Grafico[0].imshow(imgBase)
Grafico[0].set_title("Original", fontsize=11)

DivisoresMedia = [np.max(imgBase[:, :, 0]), np.mean(imgBase[:, :, 1]), np.mean(imgBase[:, :, 2])]
Grafico[1].imshow(AplicaCorrecao(imgBase, DivisoresMedia))
Grafico[1].set_title("Vermelho : Max, Outros : Média", fontsize=11)

DivisoresMediana = [np.max(imgBase[:, :, 0]), np.median(imgBase[:, :, 1]), np.median(imgBase[:, :, 2])]
Grafico[2].imshow(AplicaCorrecao(imgBase, DivisoresMediana))
Grafico[2].set_title("Vermelho : Max, Outros : Mediana", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# Aplica a Correção pelo Percentil
########################################################################
# A mesma técnica dos Exemplos 1 e 2, agora com o VERMELHO quase parado
# (percentil 99,75) e o verde e o azul esticados (99, 95, 90, 85 e 80).
# É o meio-termo entre "não corrigir" e "corrigir demais".
Figura, Grafico = plt.subplots(2, 3, figsize=(13, 7))

Grafico[0][0].imshow(imgBase)
Grafico[0][0].set_title("Original", fontsize=11)

Grafico[0][1].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, PercentilVermelho, 99, 99)))
Grafico[0][1].set_title(f"Vermelho : {PercentilVermelho}, Outros : 99", fontsize=11)

Grafico[0][2].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, PercentilVermelho, 95, 95)))
Grafico[0][2].set_title(f"Vermelho : {PercentilVermelho}, Outros : 95", fontsize=11)

Grafico[1][0].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, PercentilVermelho, 90, 90)))
Grafico[1][0].set_title(f"Vermelho : {PercentilVermelho}, Outros : 90", fontsize=11)

Grafico[1][1].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, PercentilVermelho, 85, 85)))
Grafico[1][1].set_title(f"Vermelho : {PercentilVermelho}, Outros : 85", fontsize=11)

Grafico[1][2].imshow(AplicaCorrecao(imgBase, CalculaDivisores(imgBase, PercentilVermelho, 80, 80)))
Grafico[1][2].set_title(f"Vermelho : {PercentilVermelho}, Outros : 80", fontsize=11)

plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
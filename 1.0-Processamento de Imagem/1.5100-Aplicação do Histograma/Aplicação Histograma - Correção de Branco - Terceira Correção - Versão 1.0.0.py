# BALANÇO DE BRANCO PELO PERCENTIL
# Mesma ideia do método "White Patch": dividir cada canal (R, G, B) por um valor de
# referência, para que a parte mais clara da foto fique branca e o tom amarelado suma.
# A diferença: em vez do MAIOR valor de cada canal, usamos o PERCENTIL 97.5, que é o
# valor abaixo do qual estão 97,5% dos pixels. Assim, os 2,5% mais claros (reflexos,
# lâmpadas, pontos estourados) não atrapalham a referência.
# Exemplo: numa foto amarelada, 97,5% dos pixels azuis ficam abaixo de 163, enquanto
# os vermelhos vão até 254. Dividindo o azul por 163 e o vermelho por 254, os três
# canais passam a terminar no mesmo lugar, e o branco volta a ser branco.
# Este exemplo usa o percentil 99 (o anterior usa 97.5). Com 99, só o 1% mais claro
# fica de fora: a referência fica MAIOR, então a correção é mais suave e menos pixels
# estouram para branco. Com 97.5, a correção é mais forte, mas mais pixels estouram.
# O histograma mostra, para cada canal, quantos pixels têm cada valor de 0 a 255.
# A linha tracejada marca o percentil, que é o valor usado na divisão.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import numpy as np
import matplotlib.pyplot as plt
import cv2 as cv

#
########################################################################
# Funções de Apoio
########################################################################
#
def BalancoBrancoPercentil ( imgRGB, Percentil ):
    Grafico = plt.figure(figsize=(15, 4.5))

    # Histograma de cada canal, com uma linha tracejada no percentil
    Grafico.add_subplot(1, 3, 1)
    for Canal, Cor in enumerate("rgb"):
        ValoresCanal = imgRGB[:, :, Canal]
        Referencia = np.percentile(ValoresCanal, Percentil)
        # bincount conta quantos pixels têm cada valor (0 a 255); dividir pelo total vira fração
        Fracao = np.bincount(ValoresCanal.flatten(), minlength=256) / ValoresCanal.size
        plt.step(np.arange(256), Fracao, color=Cor)
        plt.axvline(Referencia, linestyle="--", color=Cor)
        plt.text(0.02, 0.95 - 0.07 * Canal, f"{Cor.upper()}: {Percentil}% abaixo de {Referencia:.0f}",
                 transform=plt.gca().transAxes, color=Cor, weight="bold", fontsize=9)
    plt.xlim(0, 255)
    plt.xlabel("Valor do pixel")
    plt.ylabel("Fração de pixels")
    plt.title("Histograma de cada canal (RGB)")

    # Divide cada canal pelo seu percentil; o clip trava em 1 o que passar (os mais claros)
    Referencias = np.percentile(imgRGB, Percentil, axis=(0, 1))
    print("Percentil", Percentil, "de cada canal (R, G, B):", Referencias.round(1))
    imgBalanceada = (imgRGB / Referencias).clip(0, 1)
    imgBalanceada = (imgBalanceada * 255).astype(np.uint8)     # volta para 0 a 255 (uint8)

    Grafico.add_subplot(1, 3, 2)
    plt.imshow(imgRGB)
    plt.title("Imagem Original", weight='bold')
    plt.axis("off")

    Grafico.add_subplot(1, 3, 3)
    plt.imshow(imgBalanceada)
    plt.title(f"Balanceada pelo percentil {Percentil}", weight='bold')
    plt.axis("off")

    plt.tight_layout()
    plt.show ()
    return ()

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Jantar.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
Percentil = 99            # o exemplo anterior usa 97.5; compare os dois resultados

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
# Convertendo para Matplotlib
########################################################################
#
imgJantar = cv.cvtColor ( imgBase, cv.COLOR_BGR2RGB )

#
########################################################################
# Acertando o Branco pelo Percentil
########################################################################
#
BalancoBrancoPercentil(imgJantar, Percentil)

########################################################################
# FIM DO PROGRAMA
########################################################################
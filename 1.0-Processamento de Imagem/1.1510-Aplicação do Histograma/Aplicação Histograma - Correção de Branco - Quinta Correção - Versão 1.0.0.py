# BALANÇO DE BRANCO PELO "MUNDO CINZA" (Gray World)
# Suposição do método: numa foto comum, se misturarmos TODAS as cores, o resultado
# deveria ser um CINZA. Se a média de um canal está mais alta que a dos outros, é
# porque a luz "pintou" a foto (por exemplo, luz de lâmpada deixa tudo amarelado).
# Como o programa faz:
#   1) calcula a média de cada canal (R, G, B) e a média geral da imagem;
#   2) multiplica cada canal por (média geral / média do canal).
# Assim, as 3 médias ficam iguais: o canal que "sobrava" desce e o que "faltava" sobe.
# Exemplo: médias R = 150, G = 120, B = 80 -> média geral = 116,7.
#   Fatores: R x 0,78   G x 0,97   B x 1,46.   O pixel (180, 150, 100) vira (140, 146, 146).
# Limitação: se a cena tiver de verdade uma cor dominante (uma floresta, um prato
# vermelho), o método acha que é culpa da luz e tira cor que era real.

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
# Acertando o Branco pelo Mundo Cinza (Gray World)
########################################################################
#
MediaGeral = imgJantar.mean()                    # um número: média de todos os pixels e canais
MediaCanais = imgJantar.mean(axis=(0, 1))        # três números: média de R, de G e de B
Fatores = MediaGeral / MediaCanais               # quanto cada canal sobe (> 1) ou desce (< 1)

print("Média geral                :", round(MediaGeral, 1))
print("Médias dos canais (R, G, B):", MediaCanais.round(1))
print("Fatores de correção        :", Fatores.round(2))

# Multiplica cada canal pelo seu fator. O clip trava os valores entre 0 e 255,
# e o astype volta para uint8 (o tipo de uma imagem comum).
imgBalanceada = (imgJantar * Fatores).clip(0, 255).astype(np.uint8)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(12, 5))

Grafico.add_subplot(1, 2, 1)
plt.imshow(imgJantar)
plt.title("Imagem Original", weight='bold')
plt.xticks(np.arange(0, imgJantar.shape[1], 500))

Grafico.add_subplot(1, 2, 2)
plt.imshow(imgBalanceada)
plt.title("Balanceada (Gray World)", weight='bold')
plt.xticks(np.arange(0, imgJantar.shape[1], 500))

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
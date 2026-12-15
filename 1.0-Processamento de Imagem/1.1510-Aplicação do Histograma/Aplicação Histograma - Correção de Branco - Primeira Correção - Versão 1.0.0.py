# BALANÇO DE BRANCO (White Balance) - método "White Patch" (ou Max-RGB)
# Fotos tiradas sob luz de lâmpada costumam sair AMARELADAS ou ALARANJADAS: a luz
# não é branca, então um dos canais (geralmente o azul) fica sempre mais fraco.
# Ideia do método: "a parte mais clara da foto deveria ser branca".
#   1) acha o MAIOR valor de cada canal (R, G e B) na imagem inteira;
#   2) divide cada canal pelo seu próprio maior valor.
# Assim, os 3 canais passam a ir de 0 até 1, e o canal mais fraco é o que mais sobe.
# Exemplo: maiores valores R = 255, G = 240, B = 180. Uma toalha branca que saiu
# amarelada (200, 190, 140) vira (0.78, 0.79, 0.78): os 3 canais ficam iguais = cinza claro.
# O resultado é float, de 0 a 1, que o Matplotlib mostra normalmente.
# Limitação: se a foto tiver um ponto estourado (255 nos 3 canais, como um reflexo),
# o método não muda nada, porque todos os canais já chegam no máximo.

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
# Acertando o Branco pelo Máximo (White Patch)
########################################################################
#
MaximoCanais = imgJantar.max(axis=(0, 1))       # três números: o maior valor de R, de G e de B
print("Maior valor de cada canal (R, G, B):", MaximoCanais)

# Divide cada canal pelo seu maior valor. O "* 1.0" transforma em float,
# então o resultado vai de 0 a 1.
imgBalanceada = imgJantar * 1.0 / MaximoCanais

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
plt.title("Balanceada (White Patch)", weight='bold')
plt.xticks(np.arange(0, imgJantar.shape[1], 500))

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
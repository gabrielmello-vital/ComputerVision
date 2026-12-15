# BALANÇO DE BRANCO PELA MÉDIA
# Mesma ideia do método "White Patch": dividir cada canal (R, G, B) por um valor de
# referência, para que os 3 canais fiquem na mesma escala e o tom amarelado suma.
# A diferença: aqui a referência é a MÉDIA de cada canal, e não o maior valor.
#   1) calcula a média de cada canal (R, G e B);
#   2) divide cada canal pela sua média;
#   3) o np.clip trava o resultado entre 0 e 1 (o Matplotlib mostra float de 0 a 1).
# Exemplo: médias R = 190, G = 160, B = 110. Um pixel (190, 160, 110), que é exatamente
# a cor média da foto, vira (1, 1, 1) = BRANCO. Um pixel (95, 80, 55) vira (0.5, 0.5, 0.5).
# ATENÇÃO: como a média vira branco, todo pixel mais claro que a média passa de 1 e
# é travado em 1 pelo clip. Por isso, boa parte da imagem fica "estourada" (branca),
# e a foto fica muito mais clara que a original. O print mostra quantos pixels estouram.
# Compare com o White Patch (usa o máximo), o Percentil (usa quase o máximo) e o
# Gray World (usa a média, mas leva a média para CINZA em vez de branco).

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
# Acertando o Branco pela Média
########################################################################
#
MediaCanais = imgJantar.mean(axis=(0, 1))       # três números: a média de R, de G e de B
print("Média de cada canal (R, G, B):", MediaCanais.round(1))

# Divide cada canal pela sua média. O "* 1.0" transforma em float.
imgBalanceada = imgJantar * 1.0 / MediaCanais

# Quantos pixels passaram de 1 (mais claros que a média) e vão virar branco no clip
Estourados = (imgBalanceada > 1).mean() * 100
print("Valores que passaram de 1 e viraram 1 (%):", round(Estourados, 1))

imgBalanceada = np.clip(imgBalanceada, 0, 1)    # trava entre 0 e 1

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(12, 5))

Grafico.add_subplot(1, 2, 1)
plt.imshow(imgJantar)
plt.title("Imagem Original", fontsize=11, weight='bold')
plt.xticks(np.arange(0, imgJantar.shape[1], 500))

Grafico.add_subplot(1, 2, 2)
plt.imshow(imgBalanceada)
plt.title("Balanceada pela Média", fontsize=11, weight='bold')
plt.xticks(np.arange(0, imgJantar.shape[1], 500))

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
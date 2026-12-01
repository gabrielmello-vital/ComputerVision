#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: pip install numpy matplotlib scikit-image opencv-python

import cv2 as cv
import matplotlib.pyplot as plt

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Homem.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

TamanhoBloco = 20  # tamanho de cada "pixelzão", em pixels (maior = mais pixelado)

##Colocar Imagens com 20 40 e 60

########################################################################
# Lendo a Imagem
########################################################################

# cv.IMREAD_COLOR lê a imagem colorida com 3 canais na ordem B, G, R.
imgBase = cv.imread(dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgBase is None:
   print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
   exit()

########################################################################
# Pixelando a Imagem
########################################################################
# A ideia tem 2 passos:
#   1) ENCOLHER a imagem até ela ficar com poucos pixels
#   2) AUMENTAR de volta ao tamanho original sem suavizar, para que cada
#      pixel pequeno vire um quadrado grande (o "pixelzão")
# shape devolve (altura, largura, canais); [:2] pega só altura e largura.
iAltura, iLargura = imgBase.shape[:2]

# Quantos blocos cabem na largura e na altura.
# // é a divisão inteira (sem casas decimais): 640 // 20 = 32.
# max(1, ...) garante pelo menos 1 bloco, mesmo se TamanhoBloco for
# maior que a imagem (senão o resize daria erro).
BlocosLargura = max(1, iLargura // TamanhoBloco)
BlocosAltura = max(1, iAltura // TamanhoBloco)

# Passo 1: encolher. INTER_AREA calcula a MÉDIA das cores de cada região,
# então cada bloco fica com a cor média do pedaço da foto que ele cobre.
# Atenção: no resize a ordem é (largura, altura), o contrário do shape.
imgPequena = cv.resize(imgBase, (BlocosLargura, BlocosAltura), interpolation=cv.INTER_AREA)

# Passo 2: aumentar. INTER_NEAREST copia o pixel mais próximo, sem misturar
# cores, e é isso que forma os quadrados com bordas retas.
imgResultado = cv.resize(imgPequena, (iLargura, iAltura), interpolation=cv.INTER_NEAREST)

########################################################################
# Convertendo para Matplotlib
########################################################################
# O OpenCV usa B, G, R e o Matplotlib usa R, G, B.
imgBase = cv.cvtColor(imgBase, cv.COLOR_BGR2RGB)
imgResultado = cv.cvtColor(imgResultado, cv.COLOR_BGR2RGB)


########################################################################
# Apresentação do Resultado
########################################################################

Grafico = plt.figure()

Grafico.add_subplot(1, 2, 1)
plt.imshow(imgBase)
plt.title("Imagem Original")

Grafico.add_subplot(1, 2, 2)
plt.imshow(imgResultado)
plt.title(f"Imagem Pixelada (blocos de {TamanhoBloco} pixels)")

plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
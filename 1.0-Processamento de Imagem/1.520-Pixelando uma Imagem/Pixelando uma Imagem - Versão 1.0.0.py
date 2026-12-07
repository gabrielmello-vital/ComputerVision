#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: pip install numpy matplotlib scikit-image opencv-python

import cv2 as cv
import matplotlib.pyplot as plt

########################################################################
# Funções de Apoio
########################################################################
# Pixela a imagem usando blocos de TamanhoBloco x TamanhoBloco pixels.
# A ideia tem 2 passos:
#   1) ENCOLHER a imagem até ela ficar com poucos pixels
#   2) AUMENTAR de volta ao tamanho original sem suavizar, para que cada
#      pixel pequeno vire um quadrado grande (o "pixelzão")
def PixelaImagem(img, TamanhoBloco):

    # shape devolve (altura, largura, canais); [:2] pega só altura e largura.
    iAltura, iLargura = img.shape[:2]

    # Quantos blocos cabem na largura e na altura.
    # // é a divisão inteira (sem casas decimais): 640 // 20 = 32.
    # max(1, ...) garante pelo menos 1 bloco, mesmo se TamanhoBloco for
    # maior que a imagem (senão o resize daria erro).
    BlocosLargura = max(1, iLargura // TamanhoBloco)
    BlocosAltura = max(1, iAltura // TamanhoBloco)

    # Passo 1: encolher. INTER_AREA calcula a MÉDIA das cores de cada região,
    # então cada bloco fica com a cor média do pedaço da foto que ele cobre.
    # Atenção: no resize a ordem é (largura, altura), o contrário do shape.
    imgPequena = cv.resize(img, (BlocosLargura, BlocosAltura), interpolation=cv.INTER_AREA)

    # Passo 2: aumentar. INTER_NEAREST copia o pixel mais próximo, sem misturar
    # cores, e é isso que forma os quadrados com bordas retas.
    imgPixelada = cv.resize(imgPequena, (iLargura, iAltura), interpolation=cv.INTER_NEAREST)

    return imgPixelada


########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Homem.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

# Três tamanhos de bloco, em pixels, para comparar:
# quanto MAIOR o bloco, MAIS pixelada fica a imagem.
TamanhoBloco1 = 20
TamanhoBloco2 = 40
TamanhoBloco3 = 60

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
# Pixelando a Imagem com os Três Tamanhos de Bloco
########################################################################

imgPixelada1 = PixelaImagem(imgBase, TamanhoBloco1)
imgPixelada2 = PixelaImagem(imgBase, TamanhoBloco2)
imgPixelada3 = PixelaImagem(imgBase, TamanhoBloco3)

########################################################################
# Convertendo para Matplotlib
########################################################################
# O OpenCV usa B, G, R e o Matplotlib usa R, G, B.
imgBase = cv.cvtColor(imgBase, cv.COLOR_BGR2RGB)
imgPixelada1 = cv.cvtColor(imgPixelada1, cv.COLOR_BGR2RGB)
imgPixelada2 = cv.cvtColor(imgPixelada2, cv.COLOR_BGR2RGB)
imgPixelada3 = cv.cvtColor(imgPixelada3, cv.COLOR_BGR2RGB)

########################################################################
# Apresentação do Resultado
########################################################################
#Grade 2 x 2: original em cima à esquerda e as três pixeladas,
#da menos pixelada (blocos pequenos) para a mais pixelada (blocos grandes).
Grafico = plt.figure(figsize=(10, 8))

Grafico.add_subplot(2, 2, 1)
plt.imshow(imgBase)
plt.title("Imagem Original")

Grafico.add_subplot(2, 2, 2)
plt.imshow(imgPixelada1)
plt.title(f"Blocos de {TamanhoBloco1} pixels")

Grafico.add_subplot(2, 2, 3)
plt.imshow(imgPixelada2)
plt.title(f"Blocos de {TamanhoBloco2} pixels")

Grafico.add_subplot(2, 2, 4)
plt.imshow(imgPixelada3)
plt.title(f"Blocos de {TamanhoBloco3} pixels")

plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
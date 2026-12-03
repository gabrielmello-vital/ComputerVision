# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt
import numpy as np
# 
########################################################################
# Definições Gerais
########################################################################
#

NomeImagem = "Lapis.jpg"
NomeDiagrama = "DiagramaRGB.png"
dirAula = "1.0-Processamento de Imagem/1.800-Decompondo Imagem em Canais"
dirCaminhoImagem = f"./Imagens/{NomeImagem}"
dirCaminhoDiagrama = f"./Imagens/{NomeDiagrama}"

# 
########################################################################
# Lendo a Imagem
########################################################################
#
ImagemColorida = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)
ImgDiagrama = cv.imread ( dirCaminhoDiagrama, cv.IMREAD_COLOR)

# 
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if ImagemColorida is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem)
    exit ()

if ImgDiagrama is None:
    print( "Não Foi Localizada a Imagem : ", NomeDiagrama)
    exit ()

# 
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
# O cv.split separa a imagem em 3 matrizes (uma por canal). Como o OpenCV guarda
# na ordem B, G, R, a primeira matriz que sai é a do AZUL.
Azul, Verde, Vermelho = cv.split(ImagemColorida)

# Cria uma matriz nova, cheia de zeros, com a mesma ALTURA e LARGURA da imagem
# (shape[:2] pega só altura e largura, sem os canais). O uint8 deixa ela do mesmo
# tipo dos canais (0 a 255). Ela é a "lâmpada apagada".
zeros = np.zeros(ImagemColorida.shape[:2], dtype="uint8")

# O cv.merge EMPILHA 3 matrizes, formando uma imagem colorida.
# Ele também usa a ordem B, G, R: cada canal vai na SUA posição, e os outros dois
# recebem zeros. A partir daqui, essas variáveis deixam de ser um canal só e passam
# a ser imagens coloridas de 3 canais.
Vermelho = cv.merge([zeros, zeros, Vermelho])   # B = 0, G = 0, R = canal vermelho
Verde    = cv.merge([zeros, Verde, zeros])      # B = 0, G = canal verde, R = 0
Azul     = cv.merge([Azul, zeros, zeros])       # B = canal azul, G = 0, R = 0

# 

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
ImagemColorida = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgAzul = cv.cvtColor(Azul, cv.COLOR_BGR2RGB)
imgVerde = cv.cvtColor(Verde, cv.COLOR_BGR2RGB)
imgVermelho = cv.cvtColor(Vermelho, cv.COLOR_BGR2RGB)

# 
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure()

Grafico.add_subplot(2,3,1)
plt.imshow(ImagemColorida )
plt.title("Original")

Grafico.add_subplot(2,3,2)
plt.imshow(ImgDiagrama )
plt.axis ( "off")
plt.title("Diagrama RGB")

Grafico.add_subplot(2,3,4)
plt.imshow(imgAzul )
plt.title("Canal Azul")

Grafico.add_subplot(2,3,5)
plt.imshow(imgVerde )
plt.title("Canal Verde")

Grafico.add_subplot(2,3,6)
plt.imshow(imgVermelho )
plt.title("Canal Vermelho")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


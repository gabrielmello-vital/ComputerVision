# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt


# 
########################################################################
# Definições Gerais
########################################################################
#

NomeImagem = "Lapis.jpg"
NomeDiagrama = "DiagramaLAB.jpg"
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
# Transformando para o Padrào HSV
########################################################################
#
imgLAB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2LAB)

# 
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
L, A, B = cv.split(imgLAB)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
ImagemColorida = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgL = cv.cvtColor(L, cv.COLOR_BGR2RGB)
imgA = cv.cvtColor(A, cv.COLOR_BGR2RGB)
imgB = cv.cvtColor(B, cv.COLOR_BGR2RGB)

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
plt.title("Diagrama LAB")

Grafico.add_subplot(2,3,4)
plt.imshow(imgL )
plt.title("Canal Lightness")

Grafico.add_subplot(2,3,5)
plt.imshow(imgA )
plt.title("Canal A")

Grafico.add_subplot(2,3,6)
plt.imshow(imgB )
plt.title("Canal B")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


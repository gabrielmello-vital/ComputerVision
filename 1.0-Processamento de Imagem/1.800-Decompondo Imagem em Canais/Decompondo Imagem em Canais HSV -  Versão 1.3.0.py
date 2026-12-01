# O HSV( Hue Saturations Value) basicamete descreve de outra forma cor, por exemplo o RGB diz o quanto há de vermelho, ver e azul
# Já o HSV vai dizar a cor o quanto é saturada ou seja uma escala de cinza e o brilho dela.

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
NomeDiagrama = "DiagramaHSV.png"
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
imgRGB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgHSV = cv.cvtColor(imgRGB, cv.COLOR_RGB2HSV)

# 
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
Matiz, Saturacao, Valor = cv.split(imgHSV) # O cv.split separa as camadas ou seja 3 matrizes cada uma com seus respectivos valores, no caso de matiz, saturação valor
# 
########################################################################
# Convertendo para Matplotlib, ou seja. para RGB
########################################################################
#
ImagemColorida = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgMatiz = cv.cvtColor(Matiz, cv.COLOR_BGR2RGB)
imgSaturacao = cv.cvtColor(Saturacao, cv.COLOR_BGR2RGB)
imgValor = cv.cvtColor(Valor, cv.COLOR_BGR2RGB)

# 
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure( )

Grafico.add_subplot(2,3,1)
plt.imshow(ImagemColorida )
plt.title("Original")

Grafico.add_subplot(2,3,2)
plt.imshow(ImgDiagrama )
plt.axis ( "off")
plt.title("Diagrama HSV")

Grafico.add_subplot(2,3,4)
plt.imshow(imgMatiz )
plt.title("Canal Matiz")

Grafico.add_subplot(2,3,5)
plt.imshow(imgSaturacao )
plt.title("Canal Saturacao")

Grafico.add_subplot(2,3,6)
plt.imshow(imgValor )
plt.title("Canal Intensidade")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


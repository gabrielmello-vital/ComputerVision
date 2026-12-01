# O HSV (Hue, Saturation, Value) é outra forma de descrever uma cor com 3 números.
# O RGB diz QUANTO de vermelho, verde e azul existe na cor (como misturar 3 lâmpadas).
# O HSV descreve a cor do jeito que falamos no dia a dia:
#   H - Matiz (Hue):           QUAL é a cor (vermelho, amarelo, verde, azul...).
#                              É um ângulo na roda de cores; no OpenCV vai de 0 a 179.
#   S - Saturação (Saturation): o quanto a cor é VIVA. 0 = cinza, 255 = cor pura.
#   V - Valor (Value):          o quanto a cor é CLARA. 0 = preto, 255 = brilho máximo.
# Exemplo: vermelho puro, rosa claro e vinho têm o MESMO H (0); o que muda é o S e o V.
# Isso facilita achar objetos pela cor: mesmo com sombra, o H do lápis amarelo
# continua perto de 30, só o V muda.
# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
#todo repensar o exemplo do cone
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


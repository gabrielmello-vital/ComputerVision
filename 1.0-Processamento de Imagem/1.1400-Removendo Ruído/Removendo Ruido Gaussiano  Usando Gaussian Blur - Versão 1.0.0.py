# REMOVENDO RUÍDO COM O FILTRO GAUSSIANO (cv.GaussianBlur)
# Este programa lê a imagem com ruído gaussiano (gerada pelo exemplo anterior, que
# precisa ser rodado ANTES) e tenta suavizar esse ruído.
#
# Ideia: o ruído deixa cada pixel um pouco diferente dos vizinhos, de forma aleatória.
# Se trocarmos cada pixel pela MÉDIA dele com os vizinhos, essas diferenças diminuem.
# O cv.GaussianBlur faz uma média PONDERADA numa janela de 3x3 pixels: o pixel do meio
# pesa mais e os dos cantos pesam menos, seguindo a curva de Gauss (o sino):
#        1  2  1
#        2  4  2      (divididos por 16, que é a soma dos pesos)
#        1  2  1
# Exemplo: um pixel com ruído vale 180, e os 8 vizinhos valem 100.
#   (4 x 180 + 12 x 100) / 16 = 120  -> o "pico" de ruído cai de 180 para 120.
#
# Os parâmetros: cv.GaussianBlur(imagem, (3, 3), 0)
#   (3, 3) -> tamanho da janela (sempre ímpar, para ter um pixel no meio).
#             Janela maior = suaviza mais, mas também borra mais a imagem.
#   0      -> o OpenCV calcula sozinho o "espalhamento" do sino a partir da janela.
#
# ATENÇÃO: o filtro não "adivinha" a imagem original. Ele REDUZ o ruído, mas também
# borra um pouco os detalhes (bordas, cordas da caravela). É sempre uma troca:
# menos ruído <-> menos nitidez.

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

NomeImagem  = "Caravela.jpg"
ImagemRuido  = 'CaravelaRuidoGausiano.jpg'
NomeOutput  = 'CaravelaRuidoGausiano.jpg'
dirCaminhoOriginal = "./Imagens/" + NomeImagem
dirCaminhoRuido = "./1.0-Processamento de Imagem/1.1300-Inserindo Ruído/Output/" + ImagemRuido

# 
########################################################################
# Lendo e Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
ImagemOriginal = cv.imread ( dirCaminhoOriginal, cv.IMREAD_COLOR)
if ImagemOriginal is None:

   print( "Não Foi Localizada a Imagem : ", ImagemOriginal)
   exit ()

ImagemRuido = cv.imread ( dirCaminhoRuido, cv.IMREAD_COLOR)
if ImagemRuido is None:
   print( "Não Foi Localizada a Imagem : ", ImagemRuido)
   exit ()

# 
########################################################################
# Removendo o Ruído  
########################################################################
#
ImagemSemRuido = cv.GaussianBlur(ImagemRuido,(3,3),0)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgCaravela = cv.cvtColor(ImagemOriginal, cv.COLOR_BGR2RGB)
imgRuido = cv.cvtColor(ImagemRuido, cv.COLOR_BGR2RGB)
imgSemRuido = cv.cvtColor(ImagemSemRuido, cv.COLOR_BGR2RGB)

# 
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure( )
  
Grafico.add_subplot(1,3,1)
plt.imshow(imgCaravela )
plt.title("Original")

Grafico.add_subplot(1,3,2)
plt.imshow(imgRuido )
plt.title("Imagem Ruído")

Grafico.add_subplot(1,3,3)
plt.imshow(imgSemRuido )
plt.title("Imagem\nsem Ruído")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################

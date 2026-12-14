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
NomeRuido  = 'CaravelaRuidoGausiano.jpg'
NomeOutput  = 'CaravelaRuidoGausiano.jpg'
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoRuido = "./1.0-Processamento de Imagem/1.1300-Inserindo Ruído/Output/" + NomeRuido
# 
########################################################################
# Lendo e Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
ImagemOriginal= cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)
if ImagemOriginal is None:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

ImagemRuido = cv.imread ( dirCaminhoRuido, cv.IMREAD_COLOR)
if ImagemRuido is None:
   print( "Não Foi Localizada a Imagem : ", NomeRuido)
   exit ()

# 
########################################################################
# Removendo o Ruído  
########################################################################
#
ImagemSemRuido = cv.fastNlMeansDenoisingColored (ImagemRuido,None,9,10,7,21)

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
Grafico = plt.figure()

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

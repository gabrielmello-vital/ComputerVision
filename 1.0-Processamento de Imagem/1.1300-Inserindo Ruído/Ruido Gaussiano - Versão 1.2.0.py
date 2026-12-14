#RUÍDO GAUSSIANO
# Ruído é uma "sujeira" que aparece na imagem: pequenas variações aleatórias no valor
# dos pixels, como o chuvisco de uma TV ou o granulado de uma foto tirada no escuro.
# No ruído GAUSSIANO, os valores sorteados seguem a curva em forma de sino (curva de
# Gauss): a maioria fica perto de um valor médio, e valores muito longe dele são raros.
#
# Como este programa faz:
#   1) cria uma matriz do tamanho da imagem, cheia de zeros;
#   2) o cv.randn sorteia um número para cada posição, com MÉDIA 128 e DESVIO 20
#      (a maioria fica entre 108 e 148);
#   3) multiplica tudo por 0.5, então o ruído passa a ter média 64 e desvio 10
#      (quase sempre entre 44 e 84), e converte para uint8 (inteiros de 0 a 255);
#   4) o cv.merge repete a mesma matriz nos 3 canais (B, G, R), então o ruído é CINZA;
#   5) o cv.add soma o ruído à imagem, pixel a pixel.
# Exemplo: um pixel que valia 100 recebe um ruído de, por exemplo, 70 e vira 170.
# Como a média do ruído é 64, a imagem final também fica MAIS CLARA, além de granulada.
#
# Por que cv.add e não o "+" do NumPy?
#   O cv.add TRAVA o resultado em 255: 230 + 70 = 300 vira 255 (branco).
#   Com o "+", o uint8 "dá a volta": 230 + 70 = 300 vira 300 - 256 = 44 (quase preto!).
# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import numpy as np

# 
########################################################################
# Definições Gerais
########################################################################
#

NomeImagem  = "Caravela.jpg"
NomeOutput  = 'CaravelaRuidoGausiano.jpg'
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/1.1300-Inserindo Ruído/Output"
EscalaPercentual = 0.80

# 
########################################################################
# Lendo e Reduzindo a Imagem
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
# Reduzindo a Imagem
########################################################################
#
imgCaravela = cv.resize(imgBase, (0, 0),fx=EscalaPercentual, fy=EscalaPercentual, interpolation = cv.INTER_AREA)

# 
########################################################################
# Recuperando as Dimensões da Imagem 
########################################################################
#
ImagemAltura = imgCaravela.shape[0]
ImagemLargura  = imgCaravela.shape[1]
ImagemCanais = imgCaravela.shape[2]

# 
########################################################################
# Inserindo o Ruído (Média 128 e sigma 20)
########################################################################
#
RuidoGausiano = np.zeros((ImagemAltura, ImagemLargura) )
cv.randn(RuidoGausiano,128,20)
RuidoGausiano =(RuidoGausiano*0.5).astype(np.uint8)
RuidoGausiano = cv.merge((RuidoGausiano,RuidoGausiano,RuidoGausiano))

# 
########################################################################
# Recuperando as Dimensões da Imagem com Ruido
########################################################################
#
RuidoAltura = RuidoGausiano.shape[0]
RuidoLargura = RuidoGausiano.shape[1]
RuidoCanais  = RuidoGausiano.shape[2]

# 
########################################################################
# Checando se as Imagens São do Mesmo Tamanho
########################################################################
#
print ( "########################################################################")
print ( "# Avaliando as Condições para o Merge")
print ( "########################################################################")
print ( "# Altura Imagem Original .....: ", ImagemAltura)
print ( "# Largura Imagem Original ....: ", ImagemLargura)
print ( "# Canais Imagem Original .....: ", ImagemCanais)
print ( "# ")
print ( "# Altura Imagem Ruido ........: ", RuidoAltura)
print ( "# Largura Imagem Ruido .......: ", RuidoLargura)
print ( "# Canais Imagem Ruido ........: ", RuidoCanais)
print ( "########################################################################")

# 
########################################################################
# Combinando as Imagens
########################################################################
#
ImagemResultado = cv.add ( imgCaravela,RuidoGausiano) 

# 
########################################################################
# Salvando o Resultado
########################################################################
#
cv.imwrite (dirCaminhoOutput + "/" + NomeOutput, ImagemResultado)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgCaravela = cv.cvtColor(imgCaravela, cv.COLOR_BGR2RGB)
RuidoGausiano = cv.cvtColor(RuidoGausiano, cv.COLOR_BGR2RGB)
ImagemResultado = cv.cvtColor(ImagemResultado, cv.COLOR_BGR2RGB)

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
plt.imshow(RuidoGausiano )
plt.title("Ruído Gausiano")

Grafico.add_subplot(1,3,3)
plt.imshow(ImagemResultado )
plt.title("Imagens \n Combinadas")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################

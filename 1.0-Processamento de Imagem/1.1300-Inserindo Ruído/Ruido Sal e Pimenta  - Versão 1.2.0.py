# RUÍDO SAL E PIMENTA
# É um ruído feito de PONTINHOS isolados: alguns pixels viram branco puro ("sal") e,
# no ruído completo, outros viram preto puro ("pimenta"). Aparece, por exemplo, quando
# um sensor de câmera tem pixels com defeito ou quando a imagem é transmitida com erros.
# Diferente do ruído gaussiano, ele não mexe um pouquinho em todos os pixels: ele
# estraga POUCOS pixels, mas estraga por completo.
#
# Como este programa faz:
#   1) cria uma matriz do tamanho da imagem, cheia de zeros (uint8, de 0 a 255);
#   2) o cv.randu sorteia um número para cada posição, entre 0 e 254, todos com a
#      MESMA chance (distribuição uniforme, como um dado de 255 lados);
#   3) o cv.merge repete a mesma matriz nos 3 canais (B, G, R);
#   4) o cv.threshold separa em só 2 valores: o que for MAIOR que 245 vira 255 (branco)
#      e o resto vira 0 (preto). Só os números de 246 a 254 passam, ou seja, 9 de 255
#      possíveis: cerca de 3,5% dos pixels viram branco;
#   5) o cv.add soma o ruído à imagem. Onde o ruído é 0, o pixel não muda.
#      Onde é 255, a soma passa de 255 e o cv.add trava em 255: o pixel vira BRANCO.
# Exemplo: um pixel que valia 90 + ruído 0 = 90 (igual);  90 + ruído 255 = 255 (sal).
# Para ter MAIS pontinhos, basta diminuir o 245 (com 230, por exemplo, ficam uns 10%).
# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

# 
########################################################################
# Definições Gerais
########################################################################
#


NomeImagem  = "Caravela.jpg"
NomeOutput  = 'CaravelaRuidoGausiano.jpg'
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/1.1300-Inserindo Ruído/Output/"+ NomeOutput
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
# Inserindo o Ruído 
########################################################################
#
RuidoSalPimenta = np.zeros((ImagemAltura, ImagemLargura), dtype=np.uint8)
cv.randu(RuidoSalPimenta,0,255)
RuidoSalPimenta = cv.merge((RuidoSalPimenta,RuidoSalPimenta,RuidoSalPimenta))
RuidoSalPimenta = cv.threshold(RuidoSalPimenta,245,255,cv.THRESH_BINARY)[1]

# 
########################################################################
# Recuperando as Dimensões da Imagem com Ruido
########################################################################
#
RuidoAltura  = RuidoSalPimenta.shape[0]
RuidoLargura = RuidoSalPimenta.shape[1]
RuidoCanais  = RuidoSalPimenta.shape[2]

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
ImagemResultado = cv.add ( imgCaravela, RuidoSalPimenta ) 

# 
########################################################################
# Salvando o Resultado
########################################################################
#
cv.imwrite (dirCaminhoOutput, ImagemResultado)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgCaravela = cv.cvtColor ( imgCaravela, cv.COLOR_BGR2RGB )
RuidoSalPimenta = cv.cvtColor ( RuidoSalPimenta, cv.COLOR_BGR2RGB )
ImagemResultado = cv.cvtColor ( ImagemResultado, cv.COLOR_BGR2RGB )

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
plt.imshow(RuidoSalPimenta )
plt.title("Ruído \n Sal e Pimenta")

Grafico.add_subplot(1,3,3)
plt.imshow(ImagemResultado )
plt.title("Imagens \n Combinadas")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


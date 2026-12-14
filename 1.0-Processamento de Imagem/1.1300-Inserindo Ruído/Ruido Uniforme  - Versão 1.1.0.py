# RUÍDO UNIFORME
# Ruído é uma "sujeira" na imagem: pequenas variações aleatórias no valor dos pixels.
# No ruído UNIFORME, todos os valores de uma faixa têm a MESMA chance de ser sorteados,
# como num dado: tirar 1 é tão provável quanto tirar 6.
#
# Como este programa faz:
#   1) cria uma matriz do tamanho da imagem, cheia de zeros (float, aceita vírgula);
#   2) o cv.randu sorteia um número para cada posição, entre 0 e 255, todos com a
#      mesma chance;
#   3) multiplica tudo por 0.5 (a faixa vira 0 a 127) e converte para uint8;
#   4) o cv.merge repete a mesma matriz nos 3 canais (B, G, R), então o ruído é CINZA;
#   5) o cv.add soma o ruído à imagem, pixel a pixel (travando em 255 no máximo).
# Exemplo: um pixel que valia 100 pode receber qualquer valor de 0 a 127 e virar
# qualquer coisa entre 100 e 227. Como a média do ruído é perto de 63, a imagem
# também fica MAIS CLARA, além de granulada.
#
# Diferença para o ruído GAUSSIANO (o outro exemplo desta aula):
#   - Gaussiano: a maioria dos valores fica PERTO da média (curva em forma de sino),
#     e valores muito altos ou muito baixos são raros.
#   - Uniforme: qualquer valor da faixa é igualmente provável, então os pixels
#     variam MAIS uns dos outros, e o granulado fica mais forte.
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
# Reduzindo o Tamanho da Imagem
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
RuidoUniforme = np.zeros((ImagemAltura, ImagemLargura) )
cv.randu(RuidoUniforme,0,255)
RuidoUniforme=(RuidoUniforme*0.5).astype(np.uint8)
RuidoUniforme = cv.merge((RuidoUniforme,RuidoUniforme,RuidoUniforme))

# 
########################################################################
# Recuperando as Dimensões da Imagem com Ruido
########################################################################
#
RuidoAltura = RuidoUniforme.shape[0]
RuidoLargura = RuidoUniforme.shape[1]
RuidoCanais  = RuidoUniforme.shape[2]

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
ImagemResultado = cv.add ( imgCaravela,RuidoUniforme) 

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
imgCaravela = cv.cvtColor(imgCaravela, cv.COLOR_BGR2RGB)
RuidoUniforme = cv.cvtColor(RuidoUniforme, cv.COLOR_BGR2RGB)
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
plt.imshow(RuidoUniforme )
plt.title("Ruído Uniforme")

Grafico.add_subplot(1,3,3)
plt.imshow(ImagemResultado )
plt.title("Imagens \n Combinadas")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


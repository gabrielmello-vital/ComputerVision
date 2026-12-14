# REMOVENDO RUÍDO COM O FILTRO DE MEDIANA (cv.medianBlur)
# Este programa lê a imagem com ruído (gerada por um dos exemplos anteriores, que
# precisa ser rodado ANTES) e tenta remover esse ruído.
#
# Ideia: para cada pixel, o filtro olha uma janela de 3x3 (o pixel e seus 8 vizinhos),
# coloca os 9 valores em ORDEM e escolhe o do MEIO (a mediana, o 5º de 9).
# Exemplo com um pontinho de "sal" (255) no meio de pixels perto de 100:
#   valores da janela:   100 102  98 101 255  99 103 100  97
#   em ordem:             97  98  99 100 [100] 101 102 103 255
#   mediana = 100  -> o pontinho branco SOME, e o pixel volta a um valor normal.
# Com a MÉDIA (como no filtro gaussiano), o 255 entraria na conta:
#   (100 + 102 + 98 + 101 + 255 + 99 + 103 + 100 + 97) / 9 = 117
#   -> o pontinho não some, só vira uma manchinha mais apagada.
#
# Por isso a mediana é o filtro ideal para o ruído SAL E PIMENTA: os pontinhos são
# valores "absurdos" (0 ou 255) e sempre vão parar na ponta da fila, nunca no meio.
# Outra vantagem: a mediana sempre escolhe um valor que JÁ EXISTIA na janela, então
# borra menos as bordas do que a média.
#
# O parâmetro: cv.medianBlur(imagem, 3)
#   3 -> tamanho da janela (3x3). Precisa ser ímpar, para existir um valor do meio.
#        Janela maior remove pontos maiores, mas apaga também detalhes finos.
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
ImagemOriginal= cv.imread ( dirCaminhoOriginal, cv.IMREAD_COLOR)
if ImagemOriginal is None:

   print( "Não Foi Localizada a Imagem : ", NomeImagem)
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
ImagemSemRuido = cv.medianBlur(ImagemRuido,3)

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


# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv

# 
########################################################################
# Definições Gerais
########################################################################
#


NomeImagem  = "Audi.jpg"
dirCaminhoImagem = f"./Imagens/{NomeImagem}"
dirCaminhoOutput = f"./1.0-Processamento de Imagem/0050.0-Resize da Imagem/Output/{NomeImagem}"

# 
########################################################################
# Lendo a Imagem
########################################################################
#
imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR) #Passando a imagem para a variável imgBase, cv.IMREAD_COLOR lê a imagem colorida com 3 canais na ordem B, G, R (azul, verde, vermelho), com valores inteiros de 0 a 255 (uint8).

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
# Apresentando a Imagem
########################################################################
#
#(0,0) = (largura, altura) da imagem final. Se for (0,0), então a largura e altura da imagem final serão calculadas a partir dos fatores fx e fy.
#interpolation = cv.INTER_AREA é recomendado para redução de imagens, pois utiliza uma média dos pixels vizinhos para calcular o valor do pixel na imagem reduzida, resultando em uma imagem mais suave e menos pixelada.
imgReduzida = cv.resize(imgBase, (0,0), fx=0.3, fy=0.5, interpolation = cv.INTER_AREA)
cv.imshow ( "Imagem Reduzida x != y", imgReduzida)
cv.imshow ( "Imagem Grande" , imgBase )
cv.waitKey(0) #espera até que uma tecla seja pressionada para fechar a janela
cv.destroyAllWindows() #fecha todas as janelas abertas pelo OpenCV

fileOutput = cv.imwrite(dirCaminhoOutput, imgReduzida) #Salva a imagem reduzida no caminho especificado
########################################################################
# FIM DO PROGRAMA
########################################################################

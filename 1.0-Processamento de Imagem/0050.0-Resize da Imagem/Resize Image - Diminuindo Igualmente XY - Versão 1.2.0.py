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
# Apresentando a Imagem
########################################################################
#

imgReduzida = cv.resize(imgBase, (0,0), fx=0.5, fy=0.5, interpolation = cv.INTER_AREA)
cv.imshow ( "Imagem Reduzida x=y", imgReduzida)
cv.imshow ( "Imagem Grande" , imgBase )
cv.waitKey(0)
cv.destroyAllWindows()
fileOutput = cv.imwrite(dirCaminhoOutput, imgReduzida) #Salva a imagem reduzida no caminho especificado

########################################################################
# FIM DO PROGRAMA
########################################################################

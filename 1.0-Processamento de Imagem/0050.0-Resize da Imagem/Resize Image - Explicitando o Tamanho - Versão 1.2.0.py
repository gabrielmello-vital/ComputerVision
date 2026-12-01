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
#Agora ao inves de passar os fatores fx e fy, passamos diretamente o tamanho final da imagem (450, 300) em pixels. A interpolação cv.INTER_AREA é mantida, pois ainda estamos reduzindo a imagem.
imgReduzida = cv.resize(imgBase, (450, 300), interpolation = cv.INTER_AREA)
cv.imshow ( "Janela Base", imgReduzida)
cv.imshow ( "Imagem Grande" , imgBase )
cv.waitKey(0)
cv.destroyAllWindows()
fileOutput = cv.imwrite(dirCaminhoOutput, imgReduzida) #Salva a imagem reduzida no caminho especificado

########################################################################
# FIM DO PROGRAMA
########################################################################

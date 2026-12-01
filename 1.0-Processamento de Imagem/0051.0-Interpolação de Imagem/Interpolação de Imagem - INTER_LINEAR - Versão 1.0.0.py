# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt


# 
########################################################################
# Funções de Apoio
########################################################################
#

def CenarioInterpolacaoImagem ( imgOriginal, imgDobro, imgMetade, strTituloDobro, strTituloMetade ):
    Grafico = plt.figure( )

    Grafico.add_subplot(1,3,1)
    plt.imshow(imgOriginal )
    plt.title("Original")

    Grafico.add_subplot(1,3,2)
    plt.imshow(imgDobro )
    plt.title(strTituloDobro)

    Grafico.add_subplot(1,3,3)
    plt.imshow(imgMetade )
    plt.title(strTituloMetade)
      
    plt.tight_layout()
    plt.show ()
    return ()
      
def EscalaImagemProporcao (imgOriginal, EscalaX, EscalaY, MetodoInterpolacao ):   
    return (cv.resize ( imgOriginal,
                        None,
                        fx=EscalaX, 
                        fy=EscalaY, 
                        interpolation = MetodoInterpolacao ))

# 
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem  = "Olho.png"
dirCaminhoImagem = f"./Imagens/{NomeImagem}"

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
# Convertendo de BGR para RGB
########################################################################
#
imgBase = cv.cvtColor ( imgBase, cv.COLOR_BGR2RGB )

# 
########################################################################
# Executa o Aumento e Redução da Imagem
########################################################################
#
#Agora utilizando o método de interpolação INTER_LINEAR, que é recomendado para aumento de imagens, pois utiliza uma média ponderada dos pixels vizinhos para calcular o valor do pixel na imagem aumentada, resultando em uma imagem mais nítida e detalhada.
CenarioInterpolacaoImagem ( imgBase,
                            EscalaImagemProporcao(imgBase,2,2,cv.INTER_LINEAR),
                            EscalaImagemProporcao(imgBase,.5,.5,cv.INTER_NEAREST),
                            "2 x Original",
                            "1/2 x Original")

########################################################################
# FIM DO PROGRAMA
########################################################################
# 						  
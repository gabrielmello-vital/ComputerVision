# Método: INTER_CUBIC (bicúbica)
# Como funciona: para cada pixel novo, olha os 4×4 = 16 pixels antigos mais próximos e
# faz uma média ponderada. Os pesos vêm de uma curva de grau 3 (um polinômio cúbico,
# daí o nome). É como ligar vários pontos com uma curva suave em vez de retas: os
# pixels mais próximos pesam mais, e a transição de cor fica mais natural.
# O que observar:
#   - ×2: é um dos melhores para AMPLIAR. Fica mais nítido que o INTER_LINEAR, e as
#     bordas, como o contorno da íris, ficam mais bem definidas. Em bordas com muito
#     contraste pode aparecer um leve contorno claro (halo), efeito da curva.
#   - ×½: dá um resultado bom, mas NÃO é o recomendado para reduzir. Em reduções
#     maiores (×¼, por exemplo), detalhes finos podem serrilhar. Para reduzir,
#     prefira o INTER_AREA.
# Custo: mais lento que o NEAREST e o LINEAR, porque faz contas com 16 pixels por ponto.

# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import os
from pathlib import Path

# 
########################################################################
# Funções de Apoio
########################################################################
#
def LimpaTerminal ():
    if os.name == "nt":
       _ = os.system( "cls" )
    else:
      _ = os.system( "clear ")
    return ()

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
dirRaiz = Path.home()
dirBase = "Atividades/LocalCV"
dirImagem = "Imagens"  
dirCaminhoImagem = str(Path(dirRaiz, dirBase, dirImagem, NomeImagem))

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
   LimpaTerminal ()
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgBase = cv.cvtColor ( imgBase, cv.COLOR_BGR2RGB )

# 
########################################################################
# Executa o Aumento e Redução da Imagem
########################################################################
#
CenarioInterpolacaoImagem ( imgBase,
                            EscalaImagemProporcao(imgBase,2,2,cv.INTER_CUBIC),
                            EscalaImagemProporcao(imgBase,.5,.5,cv.INTER_CUBIC),
                            "2 x Original",
                            "1/2 x Original")

########################################################################
# FIM DO PROGRAMA
########################################################################
# 						  
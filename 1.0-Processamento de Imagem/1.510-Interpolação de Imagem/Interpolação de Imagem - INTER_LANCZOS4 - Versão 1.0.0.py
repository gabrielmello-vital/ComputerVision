# Método: INTER_LANCZOS4 (Lanczos)
# Como funciona: olha uma vizinhança ainda maior, de 8×8 = 64 pixels antigos. Os pesos
# vêm de uma função baseada no SENO, que tem forma de onda: os vizinhos mais próximos
# têm peso positivo, e alguns mais distantes têm peso NEGATIVO. Esse peso negativo
# realça a diferença entre regiões claras e escuras, o que mantém a imagem nítida.
# O que observar:
#   - ×2: geralmente é o mais NÍTIDO para ampliar. Preserva bem detalhes finos, como
#     os cílios e o reflexo de luz no olho. Em bordas muito contrastadas podem
#     aparecer pequenas "ondinhas" ou halos em volta (efeito dos pesos negativos).
#   - ×½: funciona, mas não é o recomendado. Para reduzir, o INTER_AREA costuma dar
#     um resultado mais limpo.
# Custo: é o mais LENTO de todos, porque calcula com 64 pixels para cada pixel novo.
# Numa foto só não se nota, mas em vídeo ou em muitas imagens o tempo pesa.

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
    Grafico = plt.figure()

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
                            EscalaImagemProporcao(imgBase,2,2,cv.INTER_LANCZOS4),
                            EscalaImagemProporcao(imgBase,.5,.5,cv.INTER_LANCZOS4),
                            "2 x Original",
                            "1/2 x Original")

########################################################################
# FIM DO PROGRAMA
########################################################################
# 						  
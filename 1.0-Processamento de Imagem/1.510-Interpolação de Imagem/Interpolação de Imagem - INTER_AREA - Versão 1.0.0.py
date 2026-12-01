# O QUE É INTERPOLAÇÃO?
# Uma imagem é uma grade de pixels, e cada pixel guarda 3 números de 0 a 255 (R, G e B).
# Ao mudar o tamanho da imagem, a grade nova tem outra quantidade de pixels, e a maioria
# das posições novas cai "entre" os pixels antigos. Interpolar é decidir a cor desses
# pixels novos usando os pixels antigos que estão em volta.
#   - Ao AMPLIAR (×2), é preciso INVENTAR pixels que não existiam.
#   - Ao REDUZIR (×½), é preciso RESUMIR vários pixels em um só.
# Cada método (NEAREST, LINEAR, AREA, CUBIC, LANCZOS4) faz isso de um jeito diferente.
# Neste script, o MESMO método é usado para ampliar e para reduzir, então dá para ver
# em qual das duas tarefas ele vai bem e em qual vai mal.

#Nesse primeiro exemplo é usado o INTER_AREA(média por área)
# Como funciona: imagine a grade nova colocada por cima da imagem original. Cada pixel
# novo "cobre" um pedaço da imagem antiga, e a cor dele é a MÉDIA de todos os pixels
# antigos que ficaram embaixo.
# Exemplo na redução ×½: cada pixel novo cobre um quadrado de 2×2 = 4 pixels antigos.
#   Se esses 4 valem 10, 20, 30 e 40, o pixel novo vale (10+20+30+40)/4 = 25.
#   Nenhum pixel antigo é jogado fora: todos entram na média.
# O que observar:
#   - ×½: é o MELHOR método para reduzir. Os cílios e a borda da íris ficam suaves,
#     sem bordas serrilhadas nem padrões estranhos.
#   - ×2: ao ampliar, cada pixel novo cobre só 1/4 de um pixel antigo, então não há
#     vários pixels para tirar a média. Ele simplesmente copia a cor, igual ao
#     INTER_NEAREST, e a imagem ampliada fica "quadriculada".
# Resumo: ótimo para diminuir, ruim para aumentar.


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
                            EscalaImagemProporcao(imgBase,2,2,cv.INTER_AREA),
                            EscalaImagemProporcao(imgBase,.5,.5,cv.INTER_AREA),
                            "2 x Original",
                            "1/2 x Original")

########################################################################
# FIM DO PROGRAMA
########################################################################
# 						  
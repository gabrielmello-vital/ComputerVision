# A ideia aqui é mostrar a mesma imagem pintada com 21 paletas diferentes,
# que são os COLORMAPS. O cv.applyColorMap transforma a imagem em cinza
# (valores de 0 a 255) e troca cada valor de cinza pela cor correspondente
# no colormap escolhido.
#
# Esse método é muito usado em câmeras térmicas, mapas de profundidade e
# imagens médicas, porque as diferenças de intensidade ficam muito mais
# fáceis de ver em cores do que em cinza.
#
# Obs.: o OpenCV tem 22 colormaps (0 a 21), mas o loop mostra 7 janelas
# com 3 imagens = 21. O DEEPGREEN (21) fica de fora.

# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt

# 
########################################################################
# Funções de Uso Geral
########################################################################
#
def NomeMapaCor (id) :
    switcher = {
                    0 : "COLORMAP_AUTUMN",
                    1 : "COLORMAP_BONE",
                    2 : "COLORMAP_JET",
                    3 : "COLORMAP_WINTER",
                    4 : "COLORMAP_RAINBOW",
                    5 : "COLORMAP_OCEAN",
                    6 : "COLORMAP_SUMMER",
                    7 : "COLORMAP_SPRING",
                    8 : "COLORMAP_COOL",
                    9 : "COLORMAP_HSV",
                    10: "COLORMAP_PINK",
                    11: "COLORMAP_HOT",
                    12: "COLORMAP_PARULA",
                    13: "COLORMAP_MAGMA",
                    14: "COLORMAP_INFERNO",
                    15: "COLORMAP_PLASMA",
                    16: "COLORMAP_VIRIDIS",
                    17: "COLORMAP_CIVIDIS",
                    18: "COLORMAP_TWILIGHT",
                    19: "COLORMAP_TWILIGHT_SHIFTED",
                    20: "COLORMAP_TURBO",
                    21: "COLORMAP_DEEPGREEN"
                }
    return switcher.get(id, "NONE")

# 
########################################################################
# Definições Gerais
########################################################################
#

NomeImagem  = "Monalisa.jpg"
dirImagem = "Imagens"  
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirOutput = "./1.0-Processamento de Imagem/1.1200-Mapa de Cores/Output"
ListaMonaliza = [ "Monaliza1.jpg", "Monaliza2.jpg", "Monaliza3.jpg", "Monaliza4.jpg", "Monaliza5.jpg", "Monaliza6.jpg", "Monaliza7.jpg"]

# 
########################################################################
# Lendo a Imagem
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
# Reduz o Tamanho da Imagem e Cria a Matriz
########################################################################
#
imgReduzida = cv.resize(imgBase, (250, 350), interpolation = cv.INTER_AREA)
# 
########################################################################
# Processa e Apresenta o Resultado
########################################################################
#
iColuna = 1
iGrafico = 0
for iLinha in range (0,7):
    Grafico = plt.figure()  
    for iColuna in range (0,3):
        imgTemporaria = cv.applyColorMap(imgReduzida, iGrafico+iColuna)
        imgTemporaria = cv.cvtColor(imgTemporaria, cv.COLOR_BGR2RGB)        
        Grafico.add_subplot(1,3,iColuna+1)
        plt.imshow ( imgTemporaria )
        plt.title ( NomeMapaCor (iGrafico+iColuna) , fontsize=9 )     

    plt.tight_layout()
    plt.savefig(dirOutput + "/" + ListaMonaliza[iLinha])   # salva a janela: Monaliza1.jpg, Monaliza2.jpg...
    plt.show ()
    iGrafico = iGrafico + 3


########################################################################
# FIM DO PROGRAMA
########################################################################

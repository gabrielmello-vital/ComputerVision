#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import pandas as pd
import matplotlib.pyplot as plt
from PIL import Image
from matplotlib.offsetbox import OffsetImage, AnnotationBbox
import cv2 as cv
import extcolors
from colormap import rgb2hex
import webbrowser

#
########################################################################
# Funções de Apoio
########################################################################
#

# Diminui a imagem para iTamanho de largura (só se ela for maior que isso),
# mantendo a proporção. Com menos pixels, o extcolors roda mais rápido.
def TamanhoImagemPadrao ( pilImgTmpBase,  iTamanho ):
    iLargura = iTamanho
    if pilImgTmpBase.size[0] >= iTamanho:
        TamanhoPercentual = (iLargura/float(pilImgTmpBase.size[0]))
        TamanhoAltura = int((float(pilImgTmpBase.size[1])*float(TamanhoPercentual)))
        pilImgTmpBase = pilImgTmpBase.resize((iLargura,TamanhoAltura), Image.LANCZOS)
    return (pilImgTmpBase)


# Usa o extcolors para agrupar e contar as cores da imagem.
# - iTolerancia: o quanto duas cores podem ser diferentes e ainda contar como a mesma (0 a 100)
# - iLimite: quantas cores devolver, das mais frequentes para as menos frequentes
# O extcolors devolve: ( [ ((R, G, B), quantidade), ... ], total de pixels )
# Retorna um DataFrame com as colunas Codigo (cor em hex, ex.: #FF0000)
# e Quantidade (quantos pixels têm aquela cor).
def ConverteCorDF (imgTmpBase, iTolerancia, iLimite):
    lstCores, iTotalPixels = extcolors.extract_from_image(imgTmpBase, tolerance = iTolerancia, limit = iLimite)

    lstLinhas = [ (rgb2hex(*rgb), iQuantidade) for rgb, iQuantidade in lstCores ]
    dfResultado = pd.DataFrame(lstLinhas, columns = [ "Codigo", "Quantidade"])
    return (dfResultado)


# Separa o DataFrame em listas para o matplotlib usar.
def CriaLista (dfCor):
    lstCor = list(dfCor["Codigo"])
    lstQuantidade = [int(i) for i in list(dfCor["Quantidade"])]
    return (lstCor, lstQuantidade)


# Desenha um gráfico de rosca: cada fatia é uma cor, o tamanho da fatia é a
# quantidade de pixels dela, e a própria imagem aparece no meio.
def MostraResultado (imgEntrada, iTamanho, iTolerancia, iZoom, iTamanhoLista):

    imgBase = TamanhoImagemPadrao ( imgEntrada, iTamanho )
    dfCor = ConverteCorDF(imgBase, iTolerancia, iTamanhoLista)
    lstCor, lstQuantidade = CriaLista (dfCor)

    Grafico, pltArte = plt.subplots(1, 1, figsize=(160,120), dpi = 10)
    Separador, Texto = pltArte.pie (lstQuantidade,labels= lstCor,labeldistance= 1.05,colors = lstCor,textprops={'fontsize': 110, 'color':'black'})
    plt.setp(Separador, width=0.3)   # deixa só a borda da pizza (30% do raio) -> vira uma rosca

    imgCentroPie = OffsetImage(imgBase, zoom=iZoom)   # coloca a imagem no buraco do meio
    adicionaFigura = AnnotationBbox(imgCentroPie, (0, 0))
    pltArte.add_artist(adicionaFigura)

    plt.tight_layout()
    return (plt.show())

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem  = "IdentificaCor.jpg"
NomeOutput  = "Resultado.html"
dirOutput = "./1.0-Processamento de Imagem/1.910-Identificação das Cores de uma Imagem/Output"
dirOutputHtml = "./1.0-Processamento de Imagem/1.910-Identificação das Cores de uma Imagem/HTML"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoResultado = dirOutput + "/" + NomeOutput
dirCaminhoResultadoHTML = dirOutputHtml + "/" + NomeOutput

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
# Convertendo de OpenCV para Imagem PIL
########################################################################
#
# O extcolors só aceita imagem no formato PIL. O OpenCV guarda as cores
# como BGR e o PIL como RGB, então é preciso trocar a ordem antes de converter.
imgTmpBase = cv.cvtColor(imgBase, cv.COLOR_BGR2RGB)
pilImgBase = Image.fromarray(imgTmpBase)

#
########################################################################
# Apresentando o Resultado
########################################################################
#
MostraResultado ( pilImgBase, 900, 12, 2.5, 13)

#
########################################################################
# Criando a Tabela com Todas as Cores
########################################################################
#
# A tabela é salva como uma página HTML, que deve ser aberta no navegador.
imgBase = TamanhoImagemPadrao ( pilImgBase, 900 )
dfCor = ConverteCorDF(imgBase, 12, 200)
lstCor, lstQuantidade = CriaLista (dfCor)

fleOut = open(dirCaminhoResultadoHTML, 'w', encoding = "utf-8")
iTotal = sum(lstQuantidade)   # total de pixels somando todas as cores da tabela

print ( "<!DOCTYPE html> \n" +
"        <html lang=\"pt\"> \n" +
"        <head> \n" +
"           <meta charset=\"utf-8\"> \n" +
"           <title>Tabela de Cores</title> \n" +
"        </head> \n" +
"       <body> \n" +
"           <table border=\"1\" width=\"500\" > \n" +
"           <thead> \n" +
"               <tr> \n" +
"                   <th>Cor</th> \n" +
"                   <th>Código</th> \n" +
"                   <th>Quantidade</th> \n" +
"                   <th>Percentual</th> \n" +
"               </tr> \n" +
"           </thead> \n" +
"       <tbody> \n" ,  file=fleOut)

# Uma linha da tabela para cada cor: amostra da cor, código, quantidade e percentual
for iAux in range (0, len(lstCor)):
    print ( "<tr> \n" ,  file=fleOut)
    print ( "<td style=\"text-align: center\">\n" ,  file=fleOut)
    print ( "<svg width=\"100\" height=\"20\">\n" ,  file=fleOut)
    print ( "<rect width=\"100\" height=\"20\" style=\"fill:" + lstCor[iAux] + "\"/> \n" ,  file=fleOut)
    print ( "</svg>",  file=fleOut)
    print ( "</td>",  file=fleOut)
    print ( "<td width=\"auto\" style=\"text-align: center\">"+ str(lstCor[iAux]) + "</td> \n",  file=fleOut)
    print ( "<td width=\"auto\" style=\"text-align: center\">"+ str(lstQuantidade[iAux] )+ "</td> \n",  file=fleOut)
    print ( "<td width=\"auto\" style=\"text-align: center\">"+ str(round((lstQuantidade[iAux]/iTotal)*100,2)) + "</td> \n",  file=fleOut)
    print ( "</tr> \n" ,  file=fleOut)
    print (  lstCor[iAux]  )

print ( "    </tbody> \n" +
        " </table> \n" +
        " </body> \n" +
        "</html>" ,  file=fleOut)

# Fecha o arquivo para o HTML ser gravado inteiro no disco antes de abrir no navegador
fleOut.close()
webbrowser.open(dirCaminhoResultadoHTML)

########################################################################
# FIM DO PROGRAMA
########################################################################
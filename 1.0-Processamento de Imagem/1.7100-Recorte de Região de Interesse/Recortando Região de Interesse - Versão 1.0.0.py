# RECORTANDO UMA REGIÃO DE INTERESSE (ROI) ESCOLHIDA COM O MOUSE
# O que este programa faz:
#   Abre a foto do estacionamento e deixa VOCÊ escolher, com o mouse, a parte
#   que quer recortar. Depois mostra o recorte, imprime os dados da região
#   (x, y, largura, altura) e marca a região escolhida na foto com um
#   retângulo vermelho.
# Como usar a janela de seleção:
#   1. Clique e arraste o mouse para desenhar um retângulo
#   2. Aperte ENTER ou ESPAÇO para confirmar
#   (para cancelar, aperte C)
# Diferença para o módulo 0170 (Recorte de Imagens):
#   Lá as coordenadas do recorte estavam escritas no código. Aqui quem
#   escolhe é a pessoa, na hora, com o mouse: o cv.selectROI devolve as
#   coordenadas, e o recorte é feito com o mesmo fatiamento de antes.
#   ROI vem do inglês "Region Of Interest" (região de interesse).

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Estacionamento.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem

########################################################################
# Lendo e Checando se a Imagem Foi Lida com Sucesso
########################################################################

imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)
if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Reduzindo o Tamanho da Imagem
########################################################################

# A foto tem 1500 x 1500 pixels e não caberia na tela. Com 40% ela fica
# com 600 x 600.
imgReduzida = cv.resize(imgBase, (0,0), fx=0.4, fy=0.4, interpolation = cv.INTER_AREA)

########################################################################
# Selecionando a Região de Interesse
########################################################################
# O cv.selectROI abre uma janela com a imagem e espera você desenhar o
# retângulo e apertar ENTER. Ele devolve 4 números: (x, y, largura, altura)
#   x, y    -> canto de cima à esquerda do retângulo (coluna, linha)
#   largura -> quantas colunas o retângulo tem
#   altura  -> quantas linhas o retângulo tem
# Ex.: (150, 95, 85, 185) = começa na coluna 150, linha 95, e tem 85 de
#      largura por 185 de altura.
datRegiao = cv.selectROI("Selecione a Regiao", imgReduzida)

# A janela de seleção continua aberta depois do ENTER; fechamos ela aqui.
cv.destroyWindow("Selecione a Regiao")

# Se a pessoa apertar C (cancelar) ou não desenhar nada, o selectROI
# devolve (0, 0, 0, 0). Um recorte de largura 0 não tem nenhum pixel e
# o cv.imshow daria erro, então paramos o programa.
if datRegiao[2] == 0 or datRegiao[3] == 0:
    print( "Nenhuma região foi selecionada." )
    exit ()

########################################################################
# Definindo os Pontos de Referência da Imagem
########################################################################
# Separa os 4 números com nomes claros e calcula o canto de baixo à direita:
#   x final = x inicial + largura
#   y final = y inicial + altura
# Ex.: x = 150 e largura = 85 -> x final = 235
ptsXInicial = datRegiao[0]
ptsYInicial = datRegiao[1]
iLargura    = datRegiao[2]
iAltura     = datRegiao[3]

ptsXFinal = ptsXInicial + iLargura
ptsYFinal = ptsYInicial + iAltura

########################################################################
# Recortando a Região
########################################################################
# Fatiamento na ordem [linhas (y), colunas (x)], igual ao módulo 0170.
# Por que o .copy()?
#   O fatiamento NÃO cria uma imagem nova: ele cria uma "janela" que olha
#   para os mesmos pixels da imagem original. É como recortar um buraco
#   numa folha e colocar sobre a foto: o que você vê pelo buraco é a própria
#   foto. Se depois alguém desenhar na foto, o desenho aparece no buraco.
#   Logo abaixo desenhamos um retângulo vermelho na imgReduzida. Sem o
#   .copy(), a borda desse retângulo apareceria dentro do recorte.
imgRecorte = imgReduzida[ptsYInicial:ptsYFinal, ptsXInicial:ptsXFinal].copy()


########################################################################
# Mostrando os Dados da Região
########################################################################

print ( "########################################################################" )
print ( "# Dados da Região " )
print ( "########################################################################" )
print ( "# Ponto X Inicial ...: ",  ptsXInicial)
print ( "# Ponto Y Inicial ...: ",  ptsYInicial)
print ( "# Largura ...........: ",  iLargura)
print ( "# Altura ............: ",  iAltura)
print ( "# Shape do recorte ..: ",  imgRecorte.shape, " -> (altura, largura, canais)")
print ( "########################################################################" )

########################################################################
# Indicando a Região na Imagem Selecionada
########################################################################
# O cv.rectangle recebe os dois cantos em (x, y) e desenha DIRETO na imagem.
# CorLinha está em B, G, R: (0, 0, 255) = vermelho.
LarguraLinha = 9
CorLinha = (0, 0, 255 )
PontoInicial = (ptsXInicial, ptsYInicial)
PontoFinal = (ptsXFinal, ptsYFinal)
cv.rectangle (imgReduzida, PontoInicial, PontoFinal, CorLinha, LarguraLinha)

########################################################################
# Apresentando a Imagem
########################################################################

cv.imshow ( "Imagem Recortada", imgRecorte)
cv.imshow ( "Imagem Resultado", imgReduzida)
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
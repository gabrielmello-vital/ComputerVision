# DETECÇÃO DE PADRÃO FIXO EM IMAGEM (TEMPLATE MATCHING)
# O que este programa faz:
#   Procura o logo da Ford (a "figurinha", chamada de TEMPLATE) dentro da foto
#   do carro e desenha um retângulo vermelho em volta de onde ele está.
# Como a busca funciona (cv.matchTemplate):
#   O template é colocado no canto de cima à esquerda da foto e vai sendo
#   "arrastado" pixel por pixel, para a direita e para baixo, como um carimbo.
#   Em cada posição, o OpenCV dá uma NOTA dizendo o quanto o pedaço da foto
#   embaixo do carimbo se parece com o template.
#   O resultado é uma nova imagem em que cada pixel é a nota daquela posição.
#   A melhor nota mostra onde o logo está.
# Os 6 métodos de dar nota:
#   O programa calcula a busca com os 6 métodos do OpenCV e mostra o "mapa de
#   notas" de cada um. Um círculo vermelho marca a melhor posição de cada mapa.
#   Repare que:
#     - Nos métodos SQDIFF a nota é a DIFERENÇA entre os pixels, então o melhor
#       lugar é o MENOR valor (o ponto mais escuro do mapa).
#     - Nos outros 4 métodos a nota é a SEMELHANÇA, então o melhor lugar é o
#       MAIOR valor (o ponto mais claro do mapa).
#     - O TM_CCORR (sem NORMED) erra: ele prefere as regiões mais claras da
#       foto, mesmo que não se pareçam com o logo.
# Limite do método:
#   O template precisa aparecer na foto do MESMO tamanho e na MESMA posição
#   (sem girar). Por isso se chama "padrão fixo". Se o logo estivesse maior,
#   menor ou inclinado, a busca não o encontraria.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import matplotlib.pyplot as plt

########################################################################
# Funções de Apoio
########################################################################
# Devolve a melhor posição (x, y) de um mapa de notas.
# Nos métodos SQDIFF o melhor é o MENOR valor; nos outros, o MAIOR.
# O cv.minMaxLoc devolve 4 coisas: menor valor, maior valor, posição do
# menor e posição do maior. As posições vêm em (x, y) = (coluna, linha).
def MelhorPosicao ( imgMapa, Metodo ):
    min_val, max_val, min_loc, max_loc = cv.minMaxLoc(imgMapa)
    if Metodo in (cv.TM_SQDIFF, cv.TM_SQDIFF_NORMED):
        return min_loc
    return max_loc

########################################################################
# Definições Gerais
########################################################################

NomeImagem  = "CarroFord.jpg"
NomeTemplate = "LogoFord.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoTemplate = "./Imagens/" + NomeTemplate
dirCaminhoOutput = "./1.0-Processamento de Imagem/0200.0-Detecção de Padrão Fixo em Imagem/Output/Resultado.png"

########################################################################
# Lendo e Checando se a Imagem Foi Lida com Sucesso a Imagem
########################################################################

imgBase = cv.imread ( dirCaminhoImagem )
if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

# O template já é lido em cinza (1 canal), porque a busca vai ser feita na
# foto em cinza: as duas imagens precisam ter o mesmo número de canais.
imgTemplate = cv.imread ( dirCaminhoTemplate, cv.IMREAD_GRAYSCALE)
if imgTemplate is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoTemplate)
    exit ()

########################################################################
# Convertendo para Cinza (Requerimento)
########################################################################

imgCinza = cv.cvtColor(imgBase, cv.COLOR_BGR2GRAY)

# O shape de uma imagem cinza é (altura, largura). O [::-1] inverte a ordem,
# para ficar (largura, altura).
# Ex.: o logo tem shape (36, 64) -> Largura = 64 e Altura = 36
Largura, Altura = imgTemplate.shape[::-1]

########################################################################
# Aplicando o Template e Recuperando os Maximos e Minimos da Imagem
########################################################################
# O mapa de notas é MENOR que a foto, porque o carimbo não pode passar da
# borda: ele só cabe em (altura da foto - altura do logo + 1) linhas.
# Ex.: foto 427 x 601 e logo 36 x 64 -> mapa com 392 x 538
#      (427 - 36 + 1 = 392 linhas e 601 - 64 + 1 = 538 colunas)
# TM_CCOEFF_NORMED dá notas de -1 a 1: 1 = igual ao logo, 0 = nada a ver.
imgResultado = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_CCOEFF_NORMED)
min_val, max_val, min_loc, max_loc = cv.minMaxLoc(imgResultado)

# A nota máxima mostra o quanto o melhor lugar se parece com o logo.
# Ex.: 0.999 -> praticamente idêntico
print( "Melhor nota (TM_CCOEFF_NORMED): ", round(max_val, 3), " na posição (x, y) =", max_loc)

########################################################################
# Acrescentando Outros Modificadores
########################################################################
# Os mesmos dados, com os outros 5 jeitos de dar nota.
#   CCOEFF -> compara o "desenho" (claros e escuros em relação à média)
#   CCORR  -> multiplica os pixels: regiões claras ganham nota alta
#   SQDIFF -> soma das diferenças ao quadrado: 0 = igual
#   _NORMED -> a mesma conta, mas ajustada para ficar entre 0 e 1 (ou -1 e 1),
#              o que deixa a nota independente do brilho da região
imgCCOEFF = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_CCOEFF)
imgCCORR = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_CCORR )
imgCCORR_NORMED = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_CCORR_NORMED)
imgSQDIFF = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_SQDIFF)
imgSQDIFFNORMED = cv.matchTemplate(imgCinza, imgTemplate, cv.TM_SQDIFF_NORMED)

########################################################################
# Melhor Posição de Cada Método
########################################################################
# Lista com (título, mapa de notas, método) de cada busca, na ordem em que
# os mapas aparecem na figura.
lstMapas = [ ("TM_CCOEFF_NORMED", imgResultado,    cv.TM_CCOEFF_NORMED),
             ("TM_CCOEFF",        imgCCOEFF,       cv.TM_CCOEFF),
             ("TM_CCORR",         imgCCORR,        cv.TM_CCORR),
             ("TM_CCORR_NORMED",  imgCCORR_NORMED, cv.TM_CCORR_NORMED),
             ("TM_SQDIFF",        imgSQDIFF,       cv.TM_SQDIFF),
             ("TM_SQDIFF_NORMED", imgSQDIFFNORMED, cv.TM_SQDIFF_NORMED) ]

print( "\nMelhor posição (x, y) encontrada por cada método:")
for Titulo, imgMapa, Metodo in lstMapas:
    Posicao = MelhorPosicao(imgMapa, Metodo)
    if Posicao == max_loc:
        Situacao = "achou o logo"
    else:
        Situacao = "ERROU"
    print( f"  {Titulo:<17} {Posicao}  -> {Situacao}")

########################################################################
# Recuperando as Coordenadas (Esquerda Superior e Direita Inferior)
########################################################################
# A posição do mapa é o canto de cima à esquerda do carimbo. O canto de
# baixo à direita fica uma largura para a direita e uma altura para baixo.
# Ex.: (150, 192) + (64, 36) -> (214, 228)
xEsquerdaSuperior, yEsquerdaSuperior = max_loc
xDireitaInferior, yDireitaInferior = (xEsquerdaSuperior + Largura, yEsquerdaSuperior+ Altura)

########################################################################
# Desenhando a Identificação do Logo na Imagem
########################################################################
# Cor em B, G, R: (0, 0, 255) = vermelho.
cv.rectangle ( imgBase,
                (xEsquerdaSuperior, yEsquerdaSuperior),
                (xDireitaInferior, yDireitaInferior ),
                (0, 0, 255),
                2 )

########################################################################
# Normalizando e Apresentando a Imagem
########################################################################
# Estica as notas para a faixa de 0 a 1 (0 = pior nota, 1 = melhor).
# Isso só muda a escala do mapa na tela; a melhor posição continua a mesma.
cv.normalize(imgResultado, imgResultado, 0, 1, cv.NORM_MINMAX, -1 )

########################################################################
# Convertendo para Matplotlib
########################################################################

imgBase = cv.cvtColor(imgBase, cv.COLOR_BGR2RGB)

########################################################################
# Apresentação dos Resultados
########################################################################
Grafico = plt.figure( figsize=(12, 8) )

Grafico.add_subplot(3,3,1)
plt.imshow(imgBase)
plt.title("Imagem Identificada", fontsize=11, weight='bold' )

# Um mapa em cada quadro, com um círculo vermelho na melhor posição.
# No mapa claro = nota alta e escuro = nota baixa.
for iPosicao, (Titulo, imgMapa, Metodo) in enumerate(lstMapas):
    Grafico.add_subplot(3,3,iPosicao + 2)
    plt.imshow(imgMapa, cmap="gray")
    xMelhor, yMelhor = MelhorPosicao(imgMapa, Metodo)
    plt.plot(xMelhor, yMelhor, "o", color="red", markersize=12, fillstyle="none", markeredgewidth=2)
    plt.title(Titulo, fontsize=11, weight='bold' )

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
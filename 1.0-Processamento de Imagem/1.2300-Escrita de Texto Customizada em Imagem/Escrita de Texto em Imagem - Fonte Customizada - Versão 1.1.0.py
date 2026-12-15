# ESCREVENDO TEXTO NA IMAGEM COM UMA FONTE TrueType (PIL / Pillow)
# O OpenCV tem o cv.putText, mas ele só conhece poucas fontes, simples, e NÃO
# escreve acentos nem "ç" (o "Atenção" sai com pontos de interrogação).
# Por isso usamos a biblioteca PIL (Pillow), que aceita qualquer fonte .ttf
# (os arquivos de fonte que o computador usa) e escreve em português.
#
# Como o programa faz:
#   1) lê a imagem com o OpenCV (que guarda as cores na ordem B, G, R);
#   2) converte para R, G, B, porque o PIL usa essa ordem;
#   3) transforma o array do NumPy numa imagem do PIL (Image.fromarray);
#   4) escreve os textos com o ImageDraw, usando a fonte escolhida;
#   5) volta para array do NumPy e para B, G, R, para o OpenCV mostrar.
# Se pular a conversão de cores, o texto amarelo aparece AZUL-CLARO e o azul
# aparece VERMELHO, porque o PIL e o OpenCV leem os 3 números em ordens diferentes.
#
# Posição e alinhamento:
#   - (x, y) é o ponto onde o texto é "pendurado". O anchor diz qual parte do
#     texto fica nesse ponto: "la" = canto de cima à esquerda, "ma" = meio de cima,
#     "ra" = canto de cima à direita.
#   - align diz como as LINHAS do texto se alinham entre si, quando o texto tem
#     mais de uma linha (o "\n" quebra a linha).
# Exemplo: anchor = "ra" no ponto (largura - 5, 5) encosta o texto no canto
# direito da imagem, qualquer que seja o tamanho dela.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import numpy as np
from PIL import ImageFont, ImageDraw, Image
import cv2 as cv

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem  = "Girassol.png"
NomeFonte   = "Oswald-SemiBold.ttf"
dirFontes   = "./FontesTT"
dirOswald   = "Oswald"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoFonte  = dirFontes + "/" + dirOswald + "/" + NomeFonte
TamanhoFonte = 32

#
########################################################################
# Lendo e Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
Imagem = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR )
if Imagem is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem )
    exit ()

ImagemAltura  = Imagem.shape[0]
ImagemLargura = Imagem.shape[1]

#
########################################################################
# Selecionando a Fonte de Texto
########################################################################
#
# Se o arquivo da fonte não existir, o ImageFont dá erro (OSError)
try:
    Fonte = ImageFont.truetype ( dirCaminhoFonte, TamanhoFonte )
except OSError:
    print( "Não Foi Localizada a Fonte : ", dirCaminhoFonte )
    exit ()

#
########################################################################
# Passando a Imagem do OpenCV para o PIL
########################################################################
#
ImagemRGB = cv.cvtColor ( Imagem, cv.COLOR_BGR2RGB )    # o PIL usa a ordem R, G, B
imgPIL = Image.fromarray ( ImagemRGB )                  # array do NumPy -> imagem do PIL
Desenho = ImageDraw.Draw ( imgPIL )                     # a "caneta" que escreve na imgPIL

#
########################################################################
# Escrevendo o Texto
########################################################################
#
# Canto de cima à esquerda
Desenho.text ( (5, 5), "Alinhamento\nà Esquerda",
               font = Fonte, anchor = "la", align = "left", fill = "yellow" )

# Canto de cima à direita: o ponto fica 5 pixels antes da borda direita
Desenho.text ( (ImagemLargura - 5, 5), "Alinhamento\nà Direita",
               font = Fonte, anchor = "ra", align = "right", fill = "blue" )

# Centro da imagem (na horizontal), mais ou menos no meio da altura
Desenho.text ( (ImagemLargura // 2, ImagemAltura // 2), "Alinhamento\nao Centro",
               font = Fonte, anchor = "ma", align = "center", fill = "green" )

#
########################################################################
# Voltando a Imagem do PIL para o OpenCV
########################################################################
#
ImagemEscrita = np.array ( imgPIL )                                 # imagem do PIL -> array
ImagemEscrita = cv.cvtColor ( ImagemEscrita, cv.COLOR_RGB2BGR )     # volta para B, G, R

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
cv.imshow ( "Imagem com Texto", ImagemEscrita )
cv.waitKey ( 0 )
cv.destroyAllWindows ()

########################################################################
# FIM DO PROGRAMA
########################################################################
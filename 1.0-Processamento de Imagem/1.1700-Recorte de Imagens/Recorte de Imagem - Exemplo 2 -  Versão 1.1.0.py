# RECORTE DE IMAGEM - EXEMPLO 2: RECORTE COM AMPLIAÇÃO (ZOOM)
# O que este programa faz:
#   Reduz a foto da mesa, marca com um retângulo vermelho uma flor pequena,
#   recorta só esse pedaço e depois o amplia 3 vezes, como um zoom.
#   Mostra lado a lado: a foto original, o retângulo projetado e a flor ampliada.
# Diferença para o Exemplo 1:
#   O recorte é o mesmo (fatiamento da matriz), mas aqui o pedaço é pequeno
#   (97 x 102 pixels) e, depois de recortado, passa pelo cv.resize para ficar
#   3 vezes maior. É assim que funciona o "zoom digital" do celular: ele recorta
#   e estica, por isso a imagem ampliada fica mais borrada.
# Os 3 exemplos desta pasta:
#   Exemplo 1 -> recorte retangular simples
#   Exemplo 2 -> recorte de um pedaço pequeno e ampliação dele (este)
#   Exemplo 3 -> recorte com formato livre (polígono), usando uma máscara

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import matplotlib.pyplot as plt

########################################################################
# Funções de Apoio
########################################################################
# Amplia (ou reduz) a imagem pelo mesmo fator na largura e na altura.
# Ex.: iFator = 3 -> um recorte de 97 x 102 vira 291 x 306.
# None no lugar do tamanho quer dizer "calcule o tamanho pelo fator".
# Sem o parâmetro interpolation, o cv.resize usa o INTER_LINEAR
# (veja o módulo 1.510 - Interpolação de Imagem).
def AproximaImagem ( imgTmpImagem, iFator ):
    return (cv.resize(imgTmpImagem, None, fx=iFator, fy=iFator))

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Mesa.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0170.0-Recorte de Imagens/Output/Recorte de Imagem - Exemplo 2.png"

########################################################################
# Lendo a Imagem
########################################################################

imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if imgBase is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Reduzindo o Tamanho
########################################################################
# Reduz para 10% (345 de largura x 518 de altura); as coordenadas abaixo
# valem para esse tamanho. Lembre: o cv.resize recebe (largura, altura).
EscalaPercentual = 10
LarguraAlterada = int(imgBase.shape[1] * EscalaPercentual / 100)
AlturaAlterada  = int(imgBase.shape[0] * EscalaPercentual / 100)
NovoTamanho = (LarguraAlterada, AlturaAlterada)
ImagemReduzida = cv.resize(imgBase, NovoTamanho, interpolation = cv.INTER_AREA)

# O cv.rectangle desenha DIRETO na imagem que recebe. Guardamos uma cópia
# limpa antes, para recortar dela sem a borda vermelha.
ImagemOriginal = ImagemReduzida.copy ()

########################################################################
# Desenhando o Retangulo
########################################################################
# Pontos em (x, y) = (coluna, linha):
#   PontoInicial = canto de cima à esquerda  -> coluna 160, linha 230
#   PontoFinal   = canto de baixo à direita  -> coluna 257, linha 332
LarguraLinha = 3
CorLinha = (0, 0, 255 )
PontoInicial = (160, 230)
PontoFinal = (257, 332)
NovaImagem = cv.rectangle(ImagemReduzida, PontoInicial, PontoFinal, CorLinha, LarguraLinha)

########################################################################
# Recortando a Imagem
########################################################################
# No fatiamento a ordem é [linhas (y), colunas (x)], ao contrário dos pontos:
#   [230:332, 160:257] -> 102 linhas de altura e 97 colunas de largura
# O recorte sai da cópia limpa (ImagemOriginal), para não trazer a borda vermelha.
RecorteImagem = ImagemOriginal[230:332, 160:257]

########################################################################
# Aumentando a Imagem
########################################################################
imgAumentada = AproximaImagem (RecorteImagem, 3)

print("Tamanho do recorte  :", RecorteImagem.shape)
print("Tamanho da ampliação:", imgAumentada.shape)

########################################################################
# Convertendo para Matplotlib
########################################################################
# O OpenCV guarda as cores como B, G, R e o Matplotlib espera R, G, B.
ImagemOriginal = cv.cvtColor(ImagemOriginal, cv.COLOR_BGR2RGB)
NovaImagem = cv.cvtColor(NovaImagem, cv.COLOR_BGR2RGB)
imgAumentada = cv.cvtColor(imgAumentada, cv.COLOR_BGR2RGB)

########################################################################
# Apresentando a Imagem
########################################################################
Grafico = plt.figure( )

Grafico.add_subplot(1,3,1)
plt.imshow( ImagemOriginal )
plt.title("Imagem\nOriginal")

Grafico.add_subplot(1,3,2)
plt.imshow(NovaImagem )
plt.title("Recorte\nProjetado")

Grafico.add_subplot(1,3,3)
plt.imshow(imgAumentada )
plt.title("Imagem\nResultado")

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
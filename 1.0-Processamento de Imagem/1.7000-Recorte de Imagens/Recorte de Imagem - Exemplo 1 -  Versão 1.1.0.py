# RECORTE DE IMAGEM - EXEMPLO 1: RECORTE RETANGULAR
# O que este programa faz:
#   Reduz a foto da mesa, desenha um retângulo vermelho mostrando a parte que
#   vai ser recortada (a metade de baixo, com as flores) e recorta essa parte.
#   Mostra lado a lado: a foto original, o retângulo projetado e o recorte.
# A ideia principal:
#   Uma imagem é uma matriz, então recortar é só pegar um "pedaço" da matriz
#   com o fatiamento do NumPy: imagem[linha inicial : linha final, coluna inicial : coluna final].
#   Não precisa de nenhuma função especial do OpenCV.
# Os 3 exemplos desta pasta:
#   Exemplo 1 -> recorte retangular simples (este)
#   Exemplo 2 -> recorte de um pedaço pequeno e ampliação dele (efeito de zoom)
#   Exemplo 3 -> recorte com formato livre (polígono), usando uma máscara

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import matplotlib.pyplot as plt

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Mesa.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
dirCaminhoOutput = "./1.0-Processamento de Imagem/0170.0-Recorte de Imagens/Output/Recorte de Imagem - Exemplo 1.png"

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
# A foto original tem 3456 x 5184 pixels. Reduzindo para 10%, ela fica com
# 345 de largura e 518 de altura, e as coordenadas usadas abaixo valem para
# esse tamanho reduzido.
# Atenção: o cv.resize recebe o tamanho como (largura, altura), mas o
# shape devolve (altura, largura, canais). Por isso shape[1] é a largura.
EscalaPercentual = 10
LarguraAlterada = int(imgBase.shape[1] * EscalaPercentual / 100)
AlturaAlterada  = int(imgBase.shape[0] * EscalaPercentual / 100)
NovoTamanho = (LarguraAlterada, AlturaAlterada)
ImagemReduzida = cv.resize(imgBase, NovoTamanho, interpolation = cv.INTER_AREA)

# O cv.rectangle desenha DIRETO na imagem que recebe, não cria uma nova.
# Por isso guardamos uma cópia limpa ANTES de desenhar: é dela que o
# recorte vai sair, sem a borda vermelha.
ImagemOriginal = ImagemReduzida.copy ()

########################################################################
# Desenhando o Retangulo
########################################################################
# Os pontos do cv.rectangle são (x, y) = (coluna, linha):
#   PontoInicial = canto de cima à esquerda  -> coluna 0,   linha 175
#   PontoFinal   = canto de baixo à direita  -> coluna 344, linha 516
# CorLinha está em B, G, R: (0, 0, 255) = vermelho.
LarguraLinha = 9
CorLinha = (0, 0, 255 )
PontoInicial = (0,175)
PontoFinal = (344, 516 )
NovaImagem = cv.rectangle(ImagemReduzida, PontoInicial, PontoFinal, CorLinha, LarguraLinha)

########################################################################
# Recortando a Imagem
########################################################################
# No fatiamento da matriz a ordem é a CONTRÁRIA dos pontos: primeiro as
# linhas (y), depois as colunas (x).
#   [175:516, 0:344] = [linha 175 até 515, coluna 0 até 343]
# (o número final não entra, igual ao range do Python)
# O recorte sai da cópia limpa. Se saísse da ImagemReduzida, a borda
# vermelha que acabamos de desenhar viria junto.
RecorteImagem = ImagemOriginal[175:516, 0:344]

print("Tamanho da imagem reduzida:", ImagemOriginal.shape)
print("Tamanho do recorte        :", RecorteImagem.shape)

########################################################################
# Convertendo para Matplotlib
########################################################################

# O OpenCV guarda as cores como B, G, R e o Matplotlib espera R, G, B.
# Sem converter, o azul e o vermelho trocariam de lugar.
ImagemOriginal = cv.cvtColor(ImagemOriginal, cv.COLOR_BGR2RGB)
NovaImagem = cv.cvtColor(NovaImagem, cv.COLOR_BGR2RGB)
RecorteImagem = cv.cvtColor(RecorteImagem, cv.COLOR_BGR2RGB)

########################################################################
# Apresentando a Imagem
########################################################################
Grafico = plt.figure()

Grafico.add_subplot(1,3,1)
plt.imshow( ImagemOriginal )
plt.title("Imagem\nOriginal")

Grafico.add_subplot(1,3,2)
plt.imshow(NovaImagem )
plt.title("Recorte\nProjetado")

Grafico.add_subplot(1,3,3)
plt.imshow(RecorteImagem )
plt.title("Imagem\nResultado")

plt.tight_layout()

# Salva a figura na pasta Output ANTES do plt.show: depois que a janela
# é fechada, a figura é apagada e o arquivo sairia em branco.
plt.savefig(dirCaminhoOutput)
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
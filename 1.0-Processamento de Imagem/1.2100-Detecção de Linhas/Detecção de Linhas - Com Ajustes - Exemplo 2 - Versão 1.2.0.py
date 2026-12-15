# DETECTANDO LINHAS RETAS (Transformada de Hough)
# Objetivo: achar as linhas pintadas de um estacionamento e desenhá-las por cima da foto.
# Este exemplo usa uma FOTO DE VERDADE (o anterior usa uma imagem mais simples), então
# a foto é reduzida antes, e o resultado tem mais "sujeira": sombras, carros e manchas
# no asfalto também viram bordas, e algumas viram linhas.
# O programa faz isso em 4 etapas:
#
#   1) CINZA: para achar bordas, só importa o claro/escuro, não a cor.
#
#   2) TIRAR O RUÍDO (cv.GaussianBlur): suaviza a imagem, para que pequenas manchas
#      e granulados não sejam confundidos com bordas.
#
#   3) ACHAR AS BORDAS (cv.Canny): marca de branco os pixels onde a imagem muda de
#      repente de escuro para claro (ou o contrário), e deixa o resto preto.
#      Ele usa dois limites para decidir o que é borda:
#        - mudança MAIOR que o LimiteAlto (150)       -> é borda, com certeza;
#        - mudança MENOR que o LimiteBaixo (50)       -> não é borda;
#        - entre os dois                              -> só é borda se estiver
#          encostada numa borda "com certeza" (assim a linha não fica picotada).
#
#   4) ACHAR AS RETAS (cv.HoughLinesP): olha os pixels de borda e procura RETAS.
#      Ideia da "votação": cada pixel de borda "vota" em todas as retas que passam
#      por ele. Uma reta que recebe MUITOS votos tem muitos pixels de borda em cima
#      dela, então provavelmente é uma linha de verdade.
#      Exemplo: os pontos (1, 1), (2, 2) e (3, 3) votam todos na reta y = x,
#      então ela recebe 3 votos. Um ponto sozinho, longe dos outros, não forma reta.
#
# No final, as retas encontradas são desenhadas numa imagem preta e "misturadas"
# com a foto original (cv.addWeighted), para aparecerem por cima dela.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem  = "LinhasEstacionamento2.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
EscalaPercentual = 0.15     # a foto é reduzida para 15% do tamanho

#
########################################################################
# Lendo a Imagem
########################################################################
#
imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR )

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
# Reduzindo o Tamanho da Imagem
########################################################################
#
# A foto original é muito grande. Reduzir deixa o programa mais rápido e a janela
# cabe na tela. ATENÇÃO: os parâmetros em pixels (MinLineLength, MaxLineGap) valem
# para a imagem JÁ REDUZIDA. Se mudar a escala, eles também precisam mudar.
imgBase = cv.resize ( imgBase, (0, 0),
                      fx = EscalaPercentual,
                      fy = EscalaPercentual,
                      interpolation = cv.INTER_AREA )

#
########################################################################
# Convertendo para Cinza (o Canny trabalha com 1 canal só)
########################################################################
#
imgCinza = cv.cvtColor ( imgBase, cv.COLOR_BGR2GRAY )

#
########################################################################
# Reduzindo o Ruído
########################################################################
#
TamanhoKernel = 5           # janela 5 x 5 (sempre ímpar). Maior = suaviza mais
imgSemRuido = cv.GaussianBlur ( imgCinza, (TamanhoKernel, TamanhoKernel), 0 )

#
########################################################################
# Destacando os Contornos (Bordas)
########################################################################
#
LimiteBaixo = 50            # abaixo disso: não é borda
LimiteAlto  = 150           # acima disso: é borda com certeza
imgContornos = cv.Canny ( imgSemRuido, LimiteBaixo, LimiteAlto )

#
########################################################################
# Parâmetros da Busca de Linhas
########################################################################
#
Rho = 1                     # de quantos em quantos pixels a distância das retas é testada
Theta = np.pi / 180         # de quanto em quanto o ângulo é testado (pi/180 = 1 grau)
Threshold = 15              # número mínimo de votos para uma reta ser aceita
MinLineLength = 50          # tamanho mínimo da linha, em pixels (linhas menores são ignoradas)
MaxLineGap = 20             # buraco máximo, em pixels, para juntar dois pedaços na mesma linha

#
########################################################################
# Buscando as Linhas
########################################################################
#
# Cada linha encontrada tem 4 números, x1, y1, x2, y2: o ponto inicial e o ponto final.
Linhas = cv.HoughLinesP ( imgContornos,
                          rho = Rho,
                          theta = Theta,
                          threshold = Threshold,
                          minLineLength = MinLineLength,
                          maxLineGap = MaxLineGap )

# Se nenhuma linha for encontrada, o HoughLinesP devolve None
if Linhas is None:
    print("Nenhuma linha encontrada. Tente diminuir o Threshold ou o MinLineLength.")
    exit ()

print("Linhas encontradas:", len(Linhas))

#
########################################################################
# Desenhando as Linhas numa Imagem Preta
########################################################################
#
# Imagem do mesmo tamanho da original, toda PRETA (zeros), só para as linhas
imgLinhas = np.zeros_like ( imgBase )

# O reshape(-1, 4) deixa cada linha como [x1, y1, x2, y2], qualquer que seja a versão
# do OpenCV (no 4.x elas vêm como [[x1, y1, x2, y2]], no 5.x como [x1, y1, x2, y2]).
for x1, y1, x2, y2 in Linhas.reshape(-1, 4):
    # Cor (255, 0, 0) no OpenCV (ordem B, G, R) = AZUL. Espessura 5 pixels.
    cv.line ( imgLinhas, (int(x1), int(y1)), (int(x2), int(y2)), (255, 0, 0), 5 )

#
########################################################################
# Juntando as Linhas com a Foto
########################################################################
#
# addWeighted faz: resultado = foto x 0.8 + linhas x 1 + 0
# A foto fica um pouco mais escura (80%) para as linhas se destacarem.
# Onde a imgLinhas é preta (0), só a foto aparece.
imgResultado = cv.addWeighted ( imgBase, 0.8, imgLinhas, 1, 0 )

#
########################################################################
# Apresentando os Resultados
########################################################################
#
cv.imshow ( "Bordas (Canny)", imgContornos )
cv.imshow ( "Resultado", imgResultado )
cv.waitKey ( 0 )
cv.destroyAllWindows ()

########################################################################
# FIM DO PROGRAMA
########################################################################
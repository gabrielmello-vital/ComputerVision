# CONTRASTE E BRILHO COM BARRAS DE AJUSTE (TRACKBARS)
# O que este programa faz:
#   Abre a foto do girassol numa janela com duas barras deslizantes, "Brilho"
#   e "Contraste". Cada vez que você mexe numa barra, o programa recalcula a
#   foto e mostra o resultado numa segunda janela, na hora.
#   Para sair, clique numa das janelas e aperte qualquer tecla.
#
# Brilho x Contraste:
#   - BRILHO muda todos os pixels na mesma direção: a foto inteira fica mais
#     clara ou mais escura.
#   - CONTRASTE afasta ou aproxima os pixels do cinza médio (127): com mais
#     contraste, o claro fica mais claro e o escuro fica mais escuro.
#
# A conta por trás dos dois:
#   As duas coisas usam a mesma fórmula, com números diferentes:
#       pixel novo = pixel x Alpha + Gamma
#   O Alpha "estica" ou "encolhe" os valores e o Gamma "empurra" todos para
#   cima ou para baixo. Quem faz a conta é o cv.addWeighted.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeImagem = "Girassol.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem
NomeJanela = "Processamento de Imagem"

########################################################################
# Funções de Uso Geral
########################################################################
def Controlador (tmpImagem, Brilho=255, Contraste=127):

    # As barras não aceitam números negativos: a de brilho vai de 0 a 510 e a
    # de contraste vai de 0 a 254. O MEIO de cada barra quer dizer "sem mudança".
    # Subtraindo o meio, a posição vira um ajuste que pode ser negativo:
    #   Brilho:    posição 0 -> -255 | posição 255 -> 0 | posição 510 -> +255
    #   Contraste: posição 0 -> -127 | posição 127 -> 0 | posição 254 -> +127
    Brilho = Brilho - 255
    Contraste = Contraste - 127

    # ------------------------------------------------------------------
    # BRILHO
    # ------------------------------------------------------------------
    # Em vez de só somar um número (o que faria os pixels claros "estourarem"
    # em 255), a conta encaixa a faixa de 0 a 255 numa faixa menor:
    #   Brilho positivo: o preto sobe para "Brilho" e o branco continua 255.
    #     Ex.: Brilho = 100 -> pixel 0 vira 100, pixel 255 continua 255
    #   Brilho negativo: o preto continua 0 e o branco desce para 255 + Brilho.
    #     Ex.: Brilho = -100 -> pixel 0 continua 0, pixel 255 vira 155
    if Brilho != 0:
        if Brilho > 0:
            Sombra = Brilho          # para onde vai o preto
            Maximo = 255             # para onde vai o branco
        else:
            Sombra = 0
            Maximo = 255 + Brilho

        # Alpha = tamanho da nova faixa dividido pelo tamanho da faixa antiga (255)
        # Gamma = quanto a faixa inteira sobe
        # Ex.: Brilho = 100 -> Alpha = (255 - 100) / 255 = 0,61 e Gamma = 100
        #      pixel 200 -> 200 x 0,61 + 100 = 222
        AlphaBrilho = (Maximo - Sombra) / 255
        GammaBrilho = Sombra

        # cv.addWeighted(img1, peso1, img2, peso2, soma) calcula
        #   img1 x peso1 + img2 x peso2 + soma
        # Aqui a segunda imagem tem peso 0, então sobra: imagem x Alpha + Gamma.
        # O resultado é sempre "travado" entre 0 e 255 (nunca passa disso).
        ImagemResultado = cv.addWeighted(tmpImagem, AlphaBrilho, tmpImagem, 0, GammaBrilho)

    else:
        ImagemResultado = tmpImagem

    # ------------------------------------------------------------------
    # CONTRASTE
    # ------------------------------------------------------------------
    # O cinza médio (127) fica parado, e os outros valores se afastam dele
    # (Alpha maior que 1) ou se aproximam dele (Alpha menor que 1):
    #   pixel novo = (pixel - 127) x Alpha + 127
    # Escrevendo de outro jeito: pixel x Alpha + 127 x (1 - Alpha), por isso
    # o Gamma abaixo é 127 x (1 - Alpha).
    #
    # Como o Alpha muda com a barra (Contraste vai de -127 a +127):
    #   Contraste -127 -> Alpha = 0     (tudo vira cinza 127)
    #   Contraste    0 -> Alpha = 1     (nada muda)
    #   Contraste   64 -> Alpha = 2,9   (bem mais contraste)
    #   Contraste  127 -> Alpha = 65,5  (quase só preto e branco)
    # O 131 é um número um pouco maior que 127, para a conta (131 - Contraste)
    # nunca dar zero, o que seria uma divisão por zero.
    # Ex.: com Alpha = 2, o pixel 177 vira (177 - 127) x 2 + 127 = 227
    #      e o pixel 77 vira (77 - 127) x 2 + 127 = 27
    if Contraste != 0:
        Alpha = float(131 * (Contraste + 127)) / (127 * (131 - Contraste))
        Gamma = 127 * (1 - Alpha)
        ImagemResultado = cv.addWeighted(ImagemResultado, Alpha, ImagemResultado, 0, Gamma)

    return ImagemResultado

# Esta função é chamada AUTOMATICAMENTE pelo OpenCV toda vez que uma barra
# se mexe. O OpenCV entrega a posição da barra que mexeu (Posicao), mas
# como precisamos das duas, lemos as duas com o cv.getTrackbarPos.
def EfeitoContrasteBrilho (Posicao=0):
    Brilho = cv.getTrackbarPos("Brilho", NomeJanela)
    Contraste = cv.getTrackbarPos("Contraste", NomeJanela)
    EfeitoResultado = Controlador (Imagem, Brilho, Contraste)
    cv.imshow("Efeito Resultante", EfeitoResultado)
    return ()

########################################################################
# Lendo a Imagem
########################################################################

Imagem = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################

if Imagem is None:
    print( "Não Foi Localizada a Imagem : ", dirCaminhoImagem)
    exit ()

########################################################################
# Criando a Janela e as Barras de Ajuste
########################################################################

cv.namedWindow(NomeJanela)
cv.imshow(NomeJanela, Imagem)

# cv.createTrackbar(nome, janela, posição inicial, posição máxima, função)
#   A barra vai de 0 até a posição máxima. As duas começam no meio (sem
#   mudança), e a função EfeitoContrasteBrilho é chamada a cada movimento.
cv.createTrackbar("Brilho", NomeJanela, 255, 2 * 255, EfeitoContrasteBrilho)
cv.createTrackbar("Contraste", NomeJanela, 127, 2 * 127, EfeitoContrasteBrilho)

# Chama a função uma vez "na mão", para a janela de resultado já aparecer
# antes de você mexer em alguma barra.
EfeitoContrasteBrilho (0)

cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
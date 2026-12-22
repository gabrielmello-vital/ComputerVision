# HOMOGRAFIA DE VÍDEO (COLOCANDO UM VÍDEO DENTRO DE UM OUTDOOR)
# O que este programa faz:
#   Mostra a foto de um outdoor vazio. Você clica nos 4 cantos da parte branca,
#   e o programa passa um vídeo ali dentro, como se fosse um telão.
#
# Como usar:
#   1. Clique nos 4 cantos da parte branca do outdoor, em qualquer ordem. Cada
#      clique vira uma bolinha vermelha
#   2. Depois do 4º clique, o vídeo começa sozinho
#   3. Para sair, clique na janela e aperte a tecla ESC, ou feche a janela no X
#
# O que é homografia:
#   É a conta que "entorta" uma imagem plana para ela caber em outra posição.
#   O frame do vídeo é um retângulo certinho, mas o outdoor foi fotografado de
#   lado, e por isso aparece torto. A homografia puxa os 4 cantos do frame até
#   os 4 cantos do outdoor, como quem estica um pano, e o resto acompanha.
#
# Como rodar:
#   Rode a partir da pasta principal do repositório (ComputerVision), porque
#   os caminhos "./Imagens/" e "./Videos/" são procurados a partir da pasta
#   aberta no terminal.
#
# Referência:
#   https://github.com/GSNCodes/Image_Overlaying_Using_Perspective_Transform/blob/master/main.py

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################

NomeJanelaPontos    = "Clique nos 4 cantos do outdoor"
NomeJanelaResultado = "Imagem Resultado"
NomeImagemOutDoor = "OutDoor.jpg"
NomeVideo = "EscritorioComposto.mp4"
CaminhoImagem = "./Imagens/" + NomeImagemOutDoor
CaminhoVideo  = "./Videos/" + NomeVideo

# Lista onde ficam guardados os pontos clicados
lstPontos = []

########################################################################
# Funções de Apoio
########################################################################

# O OpenCV chama esta função sozinho toda vez que o mouse faz alguma coisa em
# cima da janela.
#   event -> o que aconteceu (mexeu, clicou, soltou...)
#   x, y  -> onde o mouse estava: x é a coluna, e y é a linha
#   flags e params não são usados aqui, mas o OpenCV sempre envia
def CapturaEvento (event, x, y, flags, params):

    # EVENT_LBUTTONDOWN = apertou o botão esquerdo. Só aceita 4 pontos.
    if event == cv.EVENT_LBUTTONDOWN and len(lstPontos) < 4:
        lstPontos.append([x, y])

        # Desenha uma bolinha vermelha onde clicou
        #   4 = tamanho | (0, 0, 255) = vermelho em BGR | -1 = pintada por dentro
        cv.circle(imgOutDoorComPontos, (x, y), 4, (0, 0, 255), -1)
        cv.imshow(NomeJanelaPontos, imgOutDoorComPontos)


# Coloca os 4 pontos sempre na mesma ordem: superior-esquerda,
# superior-direita, inferior-direita, inferior-esquerda. Assim, a pessoa pode
# clicar em qualquer ordem, e o vídeo não aparece virado.
#
# O truque é fazer duas contas com cada ponto (x, y):
#   Ponto                | x + y | y - x
#   (188, 133) sup. esq. |  321  |  -55     -> menor soma
#   (388,  41) sup. dir. |  429  | -347     -> menor diferença
#   (392, 276) inf. dir. |  668  | -116     -> maior soma
#   (189, 338) inf. esq. |  527  |  149     -> maior diferença
def OrdenaPontos (lstPontos):
    ptsOrdenado = np.zeros((4, 2), dtype="float32")

    # argmin e argmax dizem a POSIÇÃO do menor e do maior valor
    Soma = np.sum(lstPontos, axis=1)
    ptsOrdenado[0] = lstPontos[np.argmin(Soma)]
    ptsOrdenado[2] = lstPontos[np.argmax(Soma)]

    # np.diff faz a conta y - x
    Diferenca = np.diff(lstPontos, axis=1)
    ptsOrdenado[1] = lstPontos[np.argmin(Diferenca)]
    ptsOrdenado[3] = lstPontos[np.argmax(Diferenca)]

    return ptsOrdenado


# Responde True se a janela está aberta e False se alguém clicou no X.
#   - No Windows, com a janela fechada, o resultado é menor que 1
#   - No Linux, o OpenCV pode dar um erro, e por isso o try/except
def JanelaAberta (NomeJanela):
    try:
        return cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) >= 1
    except cv.error:
        return False

########################################################################
# Lendo a Imagem
########################################################################

# Se o arquivo não existe, o OpenCV não para o programa: só devolve None.
imgOutDoor = cv.imread(CaminhoImagem, cv.IMREAD_COLOR)
if imgOutDoor is None:
    print ("Não Foi Localizada a Imagem : ", CaminhoImagem)
    exit()

########################################################################
# Lendo o Vídeo
########################################################################

VideoEscritorio = cv.VideoCapture(CaminhoVideo)
if not VideoEscritorio.isOpened():
    print ("Não Foi Localizado o Vídeo : ", CaminhoVideo)
    exit()

########################################################################
# Capturando os 4 Pontos
########################################################################

# As bolinhas são desenhadas numa cópia, para não aparecerem no resultado
imgOutDoorComPontos = imgOutDoor.copy()

print ("Clique nos 4 cantos da parte branca do outdoor.")
cv.imshow(NomeJanelaPontos, imgOutDoorComPontos)

# Avisa ao OpenCV qual função chamar quando o mouse for usado nesta janela
cv.setMouseCallback(NomeJanelaPontos, CapturaEvento)

# Espera até ter 4 pontos. Se a pessoa desistir (ESC ou X), o programa termina.
# 27 é o número que representa a tecla ESC no computador.
while len(lstPontos) < 4:
    if cv.waitKey(20) & 0xFF == 27 or JanelaAberta(NomeJanelaPontos) == False:
        print ("Programa encerrado antes de marcar os 4 pontos.")
        exit()

# Espera meio segundo, para dar tempo de ver a última bolinha
cv.waitKey(500)
cv.destroyAllWindows()

########################################################################
# Calculando a Homografia
########################################################################

# Tudo isto é calculado uma vez só, antes do vídeo começar, porque o outdoor
# não se mexe: o resultado seria igual em todos os frames.
lstPontosOrdenados = OrdenaPontos(lstPontos)

# Os 4 cantos precisam formar uma figura de 4 lados. Se dois cliques foram no
# mesmo lugar, por exemplo, não dá para encaixar o vídeo.
if len(np.unique(lstPontosOrdenados, axis=0)) < 4 or cv.isContourConvex(np.int32(lstPontosOrdenados)) == False:
    print ("Os pontos não formam uma figura de 4 lados. Rode de novo e clique em cada canto.")
    exit()

AlturaOutDoor, LarguraOutDoor = imgOutDoor.shape[:2]
LarguraVideo = int(VideoEscritorio.get(cv.CAP_PROP_FRAME_WIDTH))
AlturaVideo  = int(VideoEscritorio.get(cv.CAP_PROP_FRAME_HEIGHT))

# De onde sai cada canto (frame do vídeo) e para onde ele vai (outdoor). A ordem
# dos cantos é a mesma nas duas listas.
ptsInicial = np.float32([[0, 0], [LarguraVideo, 0], [LarguraVideo, AlturaVideo], [0, AlturaVideo]])
ptsFinal   = lstPontosOrdenados

# Calcula a matriz 3 x 3 da homografia: é a "receita" de como entortar o frame
MatrizTransformacao = cv.getPerspectiveTransform(ptsInicial, ptsFinal)

########################################################################
# Abrindo o "Buraco" no Outdoor
########################################################################

# Máscara: uma imagem toda preta, com a região do outdoor pintada de branco
Mascara = np.zeros(imgOutDoor.shape, dtype=np.uint8)
cv.fillConvexPoly(Mascara, np.int32(lstPontosOrdenados), (255, 255, 255))

# Inverte: agora a região é preta, e o resto é branco
MascaraInvertida = cv.bitwise_not(Mascara)

# O bitwise_and mantém a foto onde a máscara é branca e deixa preto onde ela é
# preta. O resultado é a foto com um "buraco" preto no lugar do outdoor.
imgOutDoorFurado = cv.bitwise_and(imgOutDoor, MascaraInvertida)

########################################################################
# Passando o Vídeo Dentro do Outdoor
########################################################################

# Quantos milissegundos esperar entre um frame e outro
#   Ex.: 25 FPS -> 1000 / 25 = 40 milissegundos para cada frame
EsperaFrame = int(1000 / VideoEscritorio.get(cv.CAP_PROP_FPS))

while (VideoEscritorio.isOpened()):

    # Status     -> True se conseguiu ler, False se não há mais frames
    # VideoFrame -> a imagem lida (uma matriz de pixels)
    Status, VideoFrame = VideoEscritorio.read()

    if Status == True:
        # Usa a "receita" para entortar o frame. O resultado tem o tamanho da
        # foto: o frame fica no lugar do outdoor, e o resto fica preto.
        imgTransformada = cv.warpPerspective(VideoFrame, MatrizTransformacao, (LarguraOutDoor, AlturaOutDoor))

        # O bitwise_or junta as duas imagens. Onde uma é preta (0), aparece a
        # outra. É como encaixar duas peças de quebra-cabeça.
        imgResultado = cv.bitwise_or(imgTransformada, imgOutDoorFurado)

        cv.imshow(NomeJanelaResultado, imgResultado)

        # Sai com a tecla ESC ou no X da janela
        if cv.waitKey(EsperaFrame) & 0xFF == 27 or JanelaAberta(NomeJanelaResultado) == False:
            break

    else:
        # Não há mais frames: o vídeo acabou
        break

########################################################################
# Fechando o Vídeo e a Janela
########################################################################

VideoEscritorio.release()
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
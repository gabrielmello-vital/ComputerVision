# MARCADORES DE MÃOS - EXEMPLO 2 (ESCOLHENDO AS CORES DO DESENHO)
# O que este programa faz:
#   Liga a webcam, encontra até duas mãos na imagem e desenha por cima delas 21
#   pontos (as juntas e as pontas dos dedos), ligados por linhas, como um
#   esqueleto da mão. As cores e os tamanhos do desenho são escolhidos por nós.
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# O que este exemplo tem de novo:
#   - No Exemplo 1, o MediaPipe usava as cores e os tamanhos padrão dele
#   - Aqui a gente escolhe a cor, a grossura e o tamanho dos pontos e das linhas
#
# Os 21 pontos têm sempre o mesmo número:
#   0 = pulso
#   4, 8, 12, 16, 20 = pontas do polegar, indicador, médio, anelar e mindinho

# Referências:
#   https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python
#   https://learnopencv.com/introduction-to-mediapipe/

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import mediapipe as mp
import time
from mediapipe.tasks.python import vision

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Captura de Gestos"
WebCam = 0

# Tamanho de imagem que vamos pedir para a câmera, em pixels
CameraLargura = 800
CameraAltura  = 600

# Arquivo com a rede neural já treinada
CaminhoModelo = "./Modelos/hand_landmarker.task"

# Aparência do desenho. Mude os números e rode de novo.
# As cores estão em BGR (azul, verde, vermelho), de 0 a 255.
CorPontos      = (0, 0, 255)     # vermelho
CorLinhas      = (0, 255, 0)     # verde
TamanhoPontos  = 4               # raio da bolinha, em pixels
GrossuraLinhas = 2               # em pixels

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

########################################################################
# Lendo o Arquivo da Rede Neural
########################################################################

# O open(..., "rb") abre o arquivo para leitura ("r"), como dados puros ("b", de
# binário), porque ele não é um texto. Se o arquivo não existir, o programa
# avisa e termina.
try:
    with open(CaminhoModelo, "rb") as Arquivo:
        DadosModelo = Arquivo.read()
except FileNotFoundError:
    print ("Não Foi Localizado o Arquivo da Rede Neural : ", CaminhoModelo)
    print ("Veja no começo deste programa como baixar.")
    exit()

########################################################################
# Abrindo a WebCam e Checando o Acesso
########################################################################

CapturaVideo = cv.VideoCapture(WebCam)

# Se a câmera não existe ou está ocupada, o OpenCV não para o programa
# sozinho. Por isso perguntamos com o isOpened(), que responde True (abriu)
# ou False (não abriu).
# O not inverte a resposta: "if not ...isOpened()" quer dizer "se NÃO abriu".
if not CapturaVideo.isOpened():
    print ("########################################################################")
    print ("# A WebCam Não Está Disponível")
    print ("########################################################################")
    print ("# Câmera procurada: ", WebCam)
    print ("# - Confira se a câmera está ligada")
    print ("# - Feche outros programas que usam a câmera (Zoom, Meet, Teams)")
    print ("# - Troque o número da variável WebCam (0, 1, 2...)")
    print ("# - No WSL, use o Python do Windows (py.exe)")
    print ("########################################################################")
    exit()

########################################################################
# Definindo o Tamanho da Imagem Capturada pela Câmera
########################################################################

# É um pedido: se a câmera não tiver este tamanho, ela usa outro
CapturaVideo.set(cv.CAP_PROP_FRAME_WIDTH, CameraLargura)
CapturaVideo.set(cv.CAP_PROP_FRAME_HEIGHT, CameraAltura)

########################################################################
# Preparando o Detector de Mãos
########################################################################

# As confianças vão de 0 a 1 e dizem o quanto a rede precisa ter certeza:
#   0.7 = só aceita se tiver pelo menos 70% de certeza
#   Número maior = menos enganos, mas pode deixar de ver alguma mão
#
#   running_mode VIDEO            -> as imagens chegam em sequência, então ele
#                                    acompanha a mão de um frame para o outro
#   num_hands                     -> quantas mãos procurar, no máximo
#   min_hand_detection_confidence -> certeza para ENCONTRAR uma mão
#   min_tracking_confidence       -> certeza para CONTINUAR seguindo a mão
Opcoes = vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=DadosModelo),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.7,
    min_tracking_confidence=0.7)

DetectorMaos = vision.HandLandmarker.create_from_options(Opcoes)

########################################################################
# Definindo a Aparência do Desenho
########################################################################

# O DrawingSpec guarda como desenhar alguma coisa:
#   color         -> a cor
#   thickness     -> a grossura do traço
#   circle_radius -> o tamanho da bolinha (só vale para os pontos)
EstiloPontos = vision.drawing_utils.DrawingSpec(color=CorPontos, thickness=2, circle_radius=TamanhoPontos)
EstiloLinhas = vision.drawing_utils.DrawingSpec(color=CorLinhas, thickness=GrossuraLinhas)

########################################################################
# Processo de Captura de Gestos
########################################################################

# Cria a janela antes de começar. Assim o ESC e o X funcionam mesmo que o
# primeiro frame demore a chegar.
cv.namedWindow(NomeJanela)

# Conta quantos frames falharam seguidos
FalhasSeguidas = 0

# while (True) repete para sempre. Só um break, lá embaixo, faz ele parar.
while (True):

    # O read() pega a imagem que a câmera está vendo agora e devolve:
    #   Status     -> True se conseguiu, False se deu errado
    #   VideoFrame -> a imagem (uma matriz de pixels, igual à do cv.imread).
    #                 Se deu errado, vem None (nada)
    Status, VideoFrame = CapturaVideo.read()

    if Status == True:
        # Vira a imagem, para ficar como num espelho
        VideoFrame = cv.flip(VideoFrame, 1)

        # O OpenCV usa a ordem BGR, e o MediaPipe usa RGB. Por isso é preciso
        # trocar as cores e colocar a imagem no formato dele (mp.Image).
        imgRGB = cv.cvtColor(VideoFrame, cv.COLOR_BGR2RGB)
        imgMediaPipe = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)

        # Procura as mãos. O MediaPipe também precisa saber o momento de cada
        # frame, em milissegundos, para entender o movimento.
        TempoMiliSegundos = int(time.monotonic() * 1000)
        Resultado = DetectorMaos.detect_for_video(imgMediaPipe, TempoMiliSegundos)

        # Resultado.hand_landmarks é uma lista com as mãos encontradas. Se não
        # houver nenhuma, a lista está vazia, e o for não faz nada.
        for PontosMao in Resultado.hand_landmarks:

            # Desenha os 21 pontos e as linhas que ligam um ao outro.
            # HAND_CONNECTIONS diz quais pontos são ligados (ex.: 0 com 1).
            # A ordem importa: primeiro o estilo dos pontos, depois o das linhas.
            vision.drawing_utils.draw_landmarks(
                VideoFrame,
                PontosMao,
                vision.HandLandmarksConnections.HAND_CONNECTIONS,
                EstiloPontos,
                EstiloLinhas)

        # Mostra a imagem e zera a contagem de falhas
        cv.imshow(NomeJanela, VideoFrame)
        FalhasSeguidas = 0

    else:
        # O frame não chegou: não há o que mostrar, então só conta a falha.
        # Uma falha sozinha não é problema, porque o próximo frame vem logo.
        FalhasSeguidas = FalhasSeguidas + 1

        if FalhasSeguidas == LimiteFalhas:
            print ("########################################################################")
            print ("# A WebCam Parou de Enviar Imagens")
            print ("########################################################################")
            break

    # O waitKey fica FORA do if de propósito. Se ficasse dentro, o ESC não
    # funcionaria enquanto a câmera estivesse falhando.
    # O waitKey(1) espera 1 milissegundo e diz qual tecla foi apertada.
    # Sem ele, a janela não chega a mostrar a imagem.
    # A espera é curtinha porque quem dá o ritmo é a própria câmera: o read()
    # já espera a próxima imagem ficar pronta.
    # 27 é o número que representa a tecla ESC no computador.
    if cv.waitKey(1) == 27:
        break

    # Confere se a janela ainda está aberta, para o X também funcionar. Sem
    # isso, o imshow abriria a janela de novo na volta seguinte.
    #   - No Windows, com a janela fechada, o resultado é menor que 1
    #   - No Linux, o OpenCV pode dar um erro. O try/except serve para isso: se
    #     der erro no try, o programa não quebra e segue para o except
    try:
        JanelaAberta = cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) >= 1
    except cv.error:
        JanelaAberta = False

    if JanelaAberta == False:
        break

########################################################################
# Fechando o Detector, a Janela e a Câmera
########################################################################

DetectorMaos.close()

cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
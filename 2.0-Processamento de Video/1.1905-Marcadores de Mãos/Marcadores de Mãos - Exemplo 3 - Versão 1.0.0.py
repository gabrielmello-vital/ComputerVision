# MARCADORES DE MÃOS - EXEMPLO 3 (MÃO DIREITA OU ESQUERDA)
# O que este programa faz:
#   Liga a webcam, encontra até duas mãos na imagem e escreve na tela qual delas
#   está aparecendo: "Esquerda", "Direita" ou "Direita & Esquerda".
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# O que este exemplo tem de novo:
#   - Nos Exemplos 1 e 2, a gente usava os PONTOS da mão, para desenhar
#   - Aqui a gente usa outra resposta da rede neural: QUAL é a mão
#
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

NomeJanela = "Captura de Maos"
WebCam = 0

# Tamanho de imagem que vamos pedir para a câmera, em pixels
CameraLargura = 800
CameraAltura  = 600

# Arquivo com a rede neural já treinada
CaminhoModelo = "./Modelos/hand_landmarker.task"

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
# Processo de Captura das Mãos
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
        # O OpenCV usa a ordem BGR, e o MediaPipe usa RGB. Por isso é preciso
        # trocar as cores e colocar a imagem no formato dele (mp.Image).
        imgRGB = cv.cvtColor(VideoFrame, cv.COLOR_BGR2RGB)
        imgMediaPipe = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)

        # Procura as mãos. O MediaPipe também precisa saber o momento de cada
        # frame, em milissegundos, para entender o movimento.
        TempoMiliSegundos = int(time.monotonic() * 1000)
        Resultado = DetectorMaos.detect_for_video(imgMediaPipe, TempoMiliSegundos)

        # Só DEPOIS de procurar as mãos a gente vira a imagem, como num espelho.
        # A ordem importa: no espelho, a mão direita fica igual a uma mão
        # esquerda, e o MediaPipe trocaria uma pela outra.
        VideoFrame = cv.flip(VideoFrame, 1)

        # Resultado.handedness diz qual é cada mão encontrada. Para cada uma, a
        # resposta mais provável está na posição [0], e o category_name é o
        # nome em inglês: "Left" (esquerda) ou "Right" (direita).
        TemEsquerda = False
        TemDireita  = False
        for Mao in Resultado.handedness:
            if Mao[0].category_name == "Left":
                TemEsquerda = True
            else:
                TemDireita = True

        # Largura da imagem que a câmera enviou, para posicionar os textos
        LarguraFrame = VideoFrame.shape[1]

        # Escreve o texto do mesmo lado em que a mão costuma aparecer. O texto
        # vem depois do flip, senão as letras ficariam ao contrário.
        #   (20, 50)    -> onde o texto começa: (coluna, linha)
        #   0.9         -> tamanho da letra
        #   (0, 255, 0) -> cor, em BGR: verde
        #   2           -> grossura da letra
        if TemEsquerda and TemDireita:
            cv.putText(VideoFrame, "Direita & Esquerda", (LarguraFrame // 2 - 150, 50), cv.FONT_HERSHEY_COMPLEX, 0.9, (0, 255, 0), 2)
        elif TemEsquerda:
            cv.putText(VideoFrame, "Esquerda", (20, 50), cv.FONT_HERSHEY_COMPLEX, 0.9, (0, 255, 0), 2)
        elif TemDireita:
            cv.putText(VideoFrame, "Direita", (LarguraFrame - 150, 50), cv.FONT_HERSHEY_COMPLEX, 0.9, (0, 255, 0), 2)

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
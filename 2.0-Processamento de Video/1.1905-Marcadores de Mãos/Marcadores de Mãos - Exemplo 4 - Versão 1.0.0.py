# MARCADORES DE MÃOS - EXEMPLO 4 (UMA COR PARA CADA MÃO)
# O que este programa faz:
#   Liga a webcam, encontra até duas mãos na imagem, escreve na tela qual delas
#   está aparecendo e desenha o esqueleto de cada uma com uma cor diferente:
#     Mão esquerda -> pontos verdes e linhas vermelhas
#     Mão direita  -> pontos vermelhos e linhas verdes
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# O que este exemplo tem de novo:
#   Ele junta os dois anteriores: o desenho com as cores escolhidas (Exemplo 2)
#   e a resposta de qual é a mão (Exemplo 3)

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

CaminhoModelo = "./Modelos/hand_landmarker.task"

# Cores do desenho, em BGR (azul, verde, vermelho)
Verde    = (0, 255, 0)
Vermelho = (0, 0, 255)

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
# Definindo a Aparência do Desenho de Cada Mão
########################################################################

# O DrawingSpec guarda como desenhar alguma coisa:
#   color         -> a cor
#   thickness     -> a grossura do traço, em pixels
#   circle_radius -> o tamanho da bolinha (só vale para os pontos)
PontosEsquerda = vision.drawing_utils.DrawingSpec(color=Verde, thickness=2, circle_radius=4)
LinhasEsquerda = vision.drawing_utils.DrawingSpec(color=Vermelho, thickness=2)

PontosDireita = vision.drawing_utils.DrawingSpec(color=Vermelho, thickness=2, circle_radius=4)
LinhasDireita = vision.drawing_utils.DrawingSpec(color=Verde, thickness=2)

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

        # A resposta tem duas listas, na mesma ordem:
        #   Resultado.handedness     -> qual é cada mão
        #   Resultado.hand_landmarks -> os 21 pontos de cada mão
        # O zip anda pelas duas ao mesmo tempo: a 1ª mão com os pontos da 1ª
        # mão, a 2ª mão com os pontos da 2ª mão.
        TemEsquerda = False
        TemDireita  = False
        for Mao, PontosMao in zip(Resultado.handedness, Resultado.hand_landmarks):

            # O category_name é o nome em inglês: "Left" (esquerda) ou "Right"
            # (direita). Ele decide as cores do desenho.
            if Mao[0].category_name == "Left":
                TemEsquerda = True
                EstiloPontos = PontosEsquerda
                EstiloLinhas = LinhasEsquerda
            else:
                TemDireita = True
                EstiloPontos = PontosDireita
                EstiloLinhas = LinhasDireita

            # Desenha os pontos e as linhas que ligam um ao outro
            vision.drawing_utils.draw_landmarks(
                VideoFrame,
                PontosMao,
                vision.HandLandmarksConnections.HAND_CONNECTIONS,
                EstiloPontos,
                EstiloLinhas)

        # Só agora a gente vira a imagem, como num espelho. A ordem importa:
        #   - Virar ANTES de procurar as mãos faria o MediaPipe trocar a direita
        #     pela esquerda, porque no espelho uma fica igual à outra
        #   - Virar ANTES de desenhar deixaria o esqueleto no lado errado, porque
        #     os pontos foram encontrados na imagem sem virar
        VideoFrame = cv.flip(VideoFrame, 1)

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
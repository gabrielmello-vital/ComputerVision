# MARCADORES DE MÃOS - EXEMPLO 6 (TOCANDO NUM CÍRCULO COM O DEDO)
# O que este programa faz:
#   Liga a webcam e desenha um círculo no meio da imagem. O círculo muda de cor
#   conforme a posição da ponta do dedo indicador:
#     Preto    -> nenhuma mão na imagem
#     Vermelho -> tem mão, mas o indicador está fora do círculo
#     Verde    -> o indicador está dentro do círculo
#   Também grava tudo num vídeo: Videos/MarcadoresMaosExemplo6OUT.mp4
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# O que este exemplo tem de novo:
#   Aqui o dedo vira um "mouse": o círculo funciona como um botão que a gente
#   toca no ar. É a ideia por trás dos jogos e telas controlados por gestos.
#
# Referências:
#   https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/python
#   https://learnopencv.com/introduction-to-mediapipe/

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import math
import mediapipe as mp
import time
from mediapipe.tasks.python import vision

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Marcadores de Maos"
WebCam = 0

CameraLargura = 800
CameraAltura  = 600

# Arquivo com a rede neural já treinada
CaminhoModelo = "./Modelos/hand_landmarker.task"

# Vídeo que vai ser gravado
CaminhoVideoOut = "./Videos/MarcadoresMaosExemplo6OUT.mp4"

# Codec é o jeito de compactar o vídeo, para o arquivo não ficar enorme
Codec = cv.VideoWriter_fourcc('m', 'p', '4', 'v')

# Frames por segundo do vídeo gravado. Se a gravação ficar rápida demais,
# diminua este número. Se ficar lenta demais, aumente.
FramePorSegundo = 25

# Tamanho do círculo do meio (o raio, em pixels)
TamanhoCirculo = 40

# Número do ponto que fica na ponta do indicador, entre os 21 da mão
PontaIndicador = 8

# Cores, em BGR (azul, verde, vermelho)
Preto    = (0, 0, 0)
Azul     = (255, 0, 0)
Verde    = (0, 255, 0)
Vermelho = (0, 0, 255)

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

########################################################################
# Funções de Apoio
########################################################################

# Calcula a distância entre dois pontos da imagem, em pixels. É o teorema de
# Pitágoras: a distância é a hipotenusa de um triângulo.
#   Ex.: dedo em (430, 340) e centro em (400, 300)
#        30 na horizontal e 40 na vertical
#        raiz de (30 x 30 + 40 x 40) = raiz de 2500 = 50 pixels
def CalculaDistanciaEuclidiana (ptsDedo, ptsCirculo):
    DistanciaX = ptsDedo[0] - ptsCirculo[0]
    DistanciaY = ptsDedo[1] - ptsCirculo[1]
    return math.sqrt(DistanciaX ** 2 + DistanciaY ** 2)

########################################################################
# Lendo o Arquivo da Rede Neural
########################################################################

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

Opcoes = vision.HandLandmarkerOptions(
    base_options=mp.tasks.BaseOptions(model_asset_buffer=DadosModelo),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.7,
    min_tracking_confidence=0.7)

DetectorMaos = vision.HandLandmarker.create_from_options(Opcoes)

########################################################################
# Processo de Captura de Gestos
########################################################################

cv.namedWindow(NomeJanela)
VideoOut = None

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
        # Vira a imagem, como num espelho. Aqui pode ser antes de procurar as
        # mãos, porque não importa qual é a direita e qual é a esquerda.
        VideoFrame = cv.flip(VideoFrame, 1)

        # O OpenCV usa a ordem BGR, e o MediaPipe usa RGB. Por isso é preciso
        # trocar as cores e colocar a imagem no formato dele (mp.Image).
        imgRGB = cv.cvtColor(VideoFrame, cv.COLOR_BGR2RGB)
        imgMediaPipe = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)

        # Procura as mãos. O MediaPipe também precisa saber o momento de cada
        # frame, em milissegundos, para entender o movimento.
        TempoMiliSegundos = int(time.monotonic() * 1000)
        Resultado = DetectorMaos.detect_for_video(imgMediaPipe, TempoMiliSegundos)

        # O centro do círculo é o meio da imagem: metade da largura e metade da
        # altura. O // é a divisão que dá um número inteiro.
        Altura, Largura = VideoFrame.shape[:2]
        CentroCirculo = (Largura // 2, Altura // 2)

        # Descobre onde está a ponta do indicador de cada mão. O MediaPipe
        # responde com números de 0 a 1, e a gente transforma em pixels.
        #   Ex.: x = 0,25 numa imagem de 800 de largura -> 0,25 x 800 = 200
        lstDedos = []
        for PontosMao in Resultado.hand_landmarks:
            Ponta = PontosMao[PontaIndicador]
            lstDedos.append((int(Ponta.x * Largura), int(Ponta.y * Altura)))

        # Escolhe a cor do círculo
        CorCirculo = Preto
        if len(lstDedos) > 0:
            CorCirculo = Vermelho
        for ptsDedo in lstDedos:
            # Se a distância até o centro é menor que o raio, o dedo está dentro
            if CalculaDistanciaEuclidiana(ptsDedo, CentroCirculo) < TamanhoCirculo:
                CorCirculo = Verde

        # Desenha o círculo e, por cima dele, uma bolinha azul em cada dedo. O -1
        # quer dizer "pintado por dentro".
        cv.circle(VideoFrame, CentroCirculo, TamanhoCirculo, CorCirculo, -1)
        for ptsDedo in lstDedos:
            cv.circle(VideoFrame, ptsDedo, 6, Azul, -1)

        # No primeiro frame, cria o vídeo com o tamanho certo. Se o tamanho fosse
        # diferente do frame, o OpenCV não gravaria nada e nem avisaria.
        if VideoOut is None:
            VideoOut = cv.VideoWriter(CaminhoVideoOut, Codec, FramePorSegundo, (Largura, Altura))
            if not VideoOut.isOpened():
                print ("Não Foi Possível Criar o Vídeo : ", CaminhoVideoOut)

        # Grava o frame no fim do vídeo
        VideoOut.write(VideoFrame)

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

    if cv.waitKey(1) == 27:
        break

    try:
        JanelaAberta = cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) >= 1
    except cv.error:
        JanelaAberta = False

    if JanelaAberta == False:
        break

########################################################################
# Fechando o Detector, o Vídeo, a Janela e a Câmera
########################################################################

DetectorMaos.close()

# É o release() que termina o arquivo de vídeo. Sem ele, o vídeo pode não abrir.
if VideoOut is not None:
    VideoOut.release()
    print ("Vídeo Gravado : ", CaminhoVideoOut)

# O release() desliga a câmera e deixa ela livre para outros programas.
cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
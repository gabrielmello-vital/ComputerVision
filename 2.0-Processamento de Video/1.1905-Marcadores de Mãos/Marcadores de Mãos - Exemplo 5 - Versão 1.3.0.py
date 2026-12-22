# MARCADORES DE MÃOS - EXEMPLO 5 (CONTANDO OS DEDOS)
# O que este programa faz:
#   Liga a webcam, encontra até duas mãos na imagem e conta quantos dedos estão
#   levantados (de 0 a 10). O número aparece na tela, em vermelho.
#   Também grava tudo num vídeo: Videos/MarcadoresMaoesExemplo5OUT.mp4
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# Como mostrar a mão:
#   Com a PALMA virada para a câmera e os dedos para cima. De costas ou de
#   cabeça para baixo, a contagem sai errada, porque a regra usada é simples.
#
# O que este exemplo tem de novo:
#   Nos anteriores, os 21 pontos só serviam para desenhar. Aqui a gente compara
#   a POSIÇÃO deles para descobrir se cada dedo está levantado
#
# Os pontos usados na conta (a rede sempre usa os mesmos números):
#   Dedo      | Ponta | Junta
#   Polegar   |   4   |   3
#   Indicador |   8   |   6
#   Médio     |  12   |  10
#   Anelar    |  16   |  14
#   Mindinho  |  20   |  18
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

NomeJanela = "Contagem dos Dedos"
WebCam = 0

CameraLargura = 800
CameraAltura  = 600

# Arquivo com a rede neural já treinada
CaminhoModelo = "./Modelos/hand_landmarker.task"

# Vídeo que vai ser gravado
CaminhoVideoOut = "./Videos/MarcadoresMaoesExemplo5OUT.mp4"

# Codec é o jeito de compactar o vídeo, para o arquivo não ficar enorme
Codec = cv.VideoWriter_fourcc('m', 'p', '4', 'v')

# Frames por segundo do vídeo gravado. Se a gravação ficar rápida demais,
# diminua este número. Se ficar lenta demais, aumente.
FramePorSegundo = 25

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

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
    min_hand_detection_confidence=0.5,
    min_tracking_confidence=0.5)

DetectorMaos = vision.HandLandmarker.create_from_options(Opcoes)

########################################################################
# Processo de Captura das Mãos
########################################################################


cv.namedWindow(NomeJanela)
VideoOut = None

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

        # Recomeça a contagem a cada frame
        ContagemDedos = 0

        # A resposta tem duas listas, na mesma ordem: handedness diz qual é cada
        # mão, e hand_landmarks tem os 21 pontos dela. O zip anda pelas duas ao
        # mesmo tempo.
        for Mao, PontosMao in zip(Resultado.handedness, Resultado.hand_landmarks):

            # Cada ponto tem x (posição na horizontal) e y (na vertical), de 0 a
            # 1. O 0 fica na esquerda e no ALTO da imagem.

            # Polegar: ele abre para o LADO, então a gente compara o x da ponta
            # (4) com o x da junta (3). Cada mão abre para um lado, por isso é
            # preciso saber qual é a mão.
            #   Na imagem da câmera, ainda sem espelhar, com a palma para ela:
            #   - mão direita: polegar aberto aponta para a direita (x maior)
            #   - mão esquerda: polegar aberto aponta para a esquerda (x menor)
            if Mao[0].category_name == "Right" and PontosMao[4].x > PontosMao[3].x:
                ContagemDedos = ContagemDedos + 1
            elif Mao[0].category_name == "Left" and PontosMao[4].x < PontosMao[3].x:
                ContagemDedos = ContagemDedos + 1

            # Outros dedos: levantado quer dizer que a ponta está mais ALTA que a
            # junta. Como o y cresce para baixo, mais alto = y MENOR.
            #   Ex.: ponta y = 0,20 e junta y = 0,35 -> 0,20 < 0,35 -> levantado
            if PontosMao[8].y < PontosMao[6].y:         # indicador
                ContagemDedos = ContagemDedos + 1
            if PontosMao[12].y < PontosMao[10].y:       # médio
                ContagemDedos = ContagemDedos + 1
            if PontosMao[16].y < PontosMao[14].y:       # anelar
                ContagemDedos = ContagemDedos + 1
            if PontosMao[20].y < PontosMao[18].y:       # mindinho
                ContagemDedos = ContagemDedos + 1

            # Desenha os pontos e as linhas, com o estilo pronto do MediaPipe,
            # que usa uma cor para cada dedo
            vision.drawing_utils.draw_landmarks(
                VideoFrame,
                PontosMao,
                vision.HandLandmarksConnections.HAND_CONNECTIONS,
                vision.drawing_styles.get_default_hand_landmarks_style(),
                vision.drawing_styles.get_default_hand_connections_style())

        # Só agora a gente vira a imagem, como num espelho. Virar antes de
        # procurar as mãos faria o MediaPipe trocar a direita pela esquerda.
        VideoFrame = cv.flip(VideoFrame, 1)

        # Escreve o resultado. O texto vem depois do flip, senão o número ficaria
        # ao contrário.
        #   (50, Altura - 50) -> onde o texto começa: (coluna, linha)
        #   3                 -> tamanho da letra
        #   (0, 0, 255)       -> cor, em BGR: vermelho
        #   10                -> grossura da letra
        Altura, Largura = VideoFrame.shape[:2]
        cv.putText(VideoFrame, str(ContagemDedos), (50, Altura - 50), cv.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 10)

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
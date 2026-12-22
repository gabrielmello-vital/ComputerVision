# ACESSO REMOTO DE VÍDEO - RTSP (RECEBENDO UMA TRANSMISSÃO)
# O que este programa faz:
#   Recebe um vídeo que está sendo transmitido pela rede e mostra numa janela.
#   Para sair, clique na imagem e aperte a tecla ESC, ou feche a janela no X. O
#   ESC não funciona se o terminal estiver selecionado.
#
# O que é RTSP:
#   É um jeito de transmitir vídeo pela rede, muito usado em câmeras de
#   segurança. São sempre dois lados:
#   - Servidor: quem TRANSMITE (uma câmera, ou o programa VLC)
#   - Cliente: quem RECEBE e mostra (este programa)
#
# Diferença para o "Acesso Remoto de Vídeo - HTTP":
#   - HTTP: o programa pede uma foto de cada vez, como quem recarrega um site
#   - RTSP (este): o programa pede uma vez só, e o vídeo vem chegando sem parar,
#     como uma transmissão ao vivo
#
# Como rodar (são dois terminais, os dois na pasta ComputerVision):
#   1. Instale o VLC. No Linux ou no WSL: sudo apt install vlc
#   2. No terminal 1, comece a transmitir. O cvlc é o VLC sem janela:
#      cvlc "./Videos/EscritorioComposto.mp4" --loop --sout="#rtp{sdp=rtsp://:8090/stream}"
#   3. No terminal 2, rode este programa
#   4. Para parar a transmissão, aperte Ctrl + C no terminal 1
#
#   Quando o vídeo chega ao fim, a transmissão é cortada e o programa avisa. É
#   só rodar de novo.
#   Use este vídeo para testar: o Chaplin.mp4 não funciona em transmissão.
#
# Referências:
#   https://lindevs.com/capture-rtsp-stream-from-ip-camera-using-opencv
#   https://docs.videolan.me/vlc-user/3.0/en/advanced/streaming/rtsp_session.html
#   https://www.appsloveworld.com/opencv/100/46/rtsp-stream-doesnt-work-on-python-but-does-on-vlc-why

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import os

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Captura de Video"

# Endereço da transmissão:
#   127.0.0.1 -> quer dizer "este mesmo computador". Se o vídeo vier de outro
#                aparelho, troque pelo número dele na rede (ex.: 192.168.15.26)
#   8090      -> a "porta", igual à que foi usada no comando do VLC
#   stream    -> o nome da transmissão, também igual ao do comando
urlEndereco = "rtsp://127.0.0.1:8090/stream"

# Largura máxima da imagem na janela, em pixels
LarguraMaxima = 640

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

########################################################################
# Abrindo a Transmissão e Checando o Acesso
########################################################################

# Existem dois jeitos de os dados viajarem pela rede:
#   udp -> manda sem conferir se chegou. É rápido, mas pode perder pedaços, e a
#          imagem às vezes fica borrada
#   tcp -> confere se tudo chegou. Não perde nada, mas pode atrasar
# O VLC transmite em udp. Se a sua câmera não funcionar, tente trocar por tcp.
#
# O os.environ guarda uma configuração que o OpenCV lê quando abre o vídeo.
# Por isso esta linha precisa vir ANTES do cv.VideoCapture.
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"

# É o mesmo cv.VideoCapture dos outros programas:
#   com um número   -> abre a webcam
#   com um arquivo  -> abre um vídeo salvo
#   com um endereço -> abre uma transmissão
CapturaVideo = cv.VideoCapture(urlEndereco)

if not CapturaVideo.isOpened():
    print ("########################################################################")
    print ("# Não Foi Possível Abrir a Transmissão")
    print ("########################################################################")
    print ("# Endereço procurado: ", urlEndereco)
    print ("# - Confira se a transmissão já começou (terminal 1)")
    print ("# - Confira se o número, a porta e o nome estão certos")
    print ("# - Se vier de outro aparelho, confira se estão na mesma rede")
    print ("########################################################################")
    exit()

########################################################################
# Processo de Captura de Vídeo
########################################################################

# Cria a janela antes de começar. Assim o ESC e o X funcionam mesmo que o
# primeiro frame demore a chegar.
cv.namedWindow(NomeJanela)

# Conta quantos frames falharam seguidos
FalhasSeguidas = 0

# while (True) repete para sempre. Só um break, lá embaixo, faz ele parar.
while (True):

    # O read() pega o próximo frame da transmissão e devolve:
    #   Status     -> True se conseguiu, False se deu errado
    #   VideoFrame -> a imagem (uma matriz de pixels). Se deu errado, vem None
    Status, VideoFrame = CapturaVideo.read()

    if Status == True:
        # Se a imagem for grande demais, diminui. A altura é calculada a partir
        # da largura, para não deformar.
        #   shape[0] = altura | shape[1] = largura
        #   Ex.: 1920 x 1080 -> 640 x 1080 / 1920 = 360 -> 640 x 360
        if VideoFrame.shape[1] > LarguraMaxima:
            NovaAltura = round(LarguraMaxima * VideoFrame.shape[0] / VideoFrame.shape[1])
            VideoFrame = cv.resize(VideoFrame, (LarguraMaxima, NovaAltura), interpolation=cv.INTER_AREA)

        # Mostra a imagem e zera a contagem de falhas
        cv.imshow(NomeJanela, VideoFrame)
        FalhasSeguidas = 0

    else:
        # O frame não chegou. Uma falha sozinha não é problema, mas muitas
        # seguidas querem dizer que a transmissão acabou.
        FalhasSeguidas = FalhasSeguidas + 1

        if FalhasSeguidas == LimiteFalhas:
            print ("########################################################################")
            print ("# A Transmissão Acabou ou Parou de Enviar Imagens")
            print ("########################################################################")
            break

    # O waitKey fica FORA do if de propósito. Se ficasse dentro, o ESC não
    # funcionaria enquanto os frames estivessem falhando.
    # O waitKey(1) espera 1 milissegundo e diz qual tecla foi apertada.
    # Sem ele, a janela não chega a mostrar a imagem.
    # 27 é o número que representa a tecla ESC no computador.
    if cv.waitKey(1) == 27:
        break

    # Confere se a janela ainda está aberta, para o X também funcionar. Sem
    # isso, o imshow abriria a janela de novo na volta seguinte.
    #   - No Windows, com a janela fechada, o resultado é menor que 1
    #   - No Linux, o OpenCV pode dar um erro, e por isso o try/except
    try:
        JanelaAberta = cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) >= 1
    except cv.error:
        JanelaAberta = False

    if JanelaAberta == False:
        break

########################################################################
# Fechando a Janela e a Transmissão
########################################################################

cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
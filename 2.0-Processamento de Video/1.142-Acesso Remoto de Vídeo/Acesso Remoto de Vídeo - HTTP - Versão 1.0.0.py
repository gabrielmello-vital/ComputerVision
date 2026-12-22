# ACESSO REMOTO DE VÍDEO - HTTP (USANDO O CELULAR COMO CÂMERA)
# O que este programa faz:
#   Pega as imagens da câmera de um celular pelo Wi-Fi e mostra numa janela, ao
#   vivo. Para sair, clique na imagem e aperte a tecla ESC, ou feche a janela
#   no X. O ESC não funciona se o terminal estiver selecionado.
#
# Como funciona:
#   Um aplicativo no celular (ex.: IP Webcam, para Android) cria um endereço na
#   rede. Cada vez que alguém abre esse endereço, ele devolve UMA foto do que a
#   câmera está vendo. O programa pede uma foto atrás da outra, sem parar, e a
#   troca rápida das fotos parece um vídeo.
#
# Diferença para o "Acesso WebCam":
#   - Acesso WebCam: a câmera está ligada no computador, e o OpenCV lê direto
#   - Acesso Remoto (este): a câmera está em outro aparelho, e as fotos chegam
#     pela rede
#
# Antes de rodar:
#   1. Instale a biblioteca que acessa a rede: pip install requests
#   2. Conecte o celular e o computador no MESMO Wi-Fi
#   3. Abra o aplicativo no celular e inicie o servidor
#   4. Copie o endereço que ele mostrar para a variável urlEndereco, logo
#      abaixo, com /shot.jpg no final
#
# Cuidado: com o aplicativo ligado, outras pessoas no mesmo Wi-Fi podem
# conseguir ver a câmera. Desligue quando terminar.
#
# Referência:
#   https://www.geeksforgeeks.org/connect-your-android-phone-camera-to-opencv-python/

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np
import requests

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Imagem HTTP"

# Endereço da câmera do celular. TROQUE pelo que aparecer no aplicativo.
#   192.168.15.4 -> o número do celular na rede (cada celular tem o seu)
#   8080         -> a "porta" que o aplicativo usa
#   shot.jpg     -> a foto do momento
urlEndereco = "http://192.168.15.4:8080/shot.jpg"

# Quantos segundos esperar pela resposta do celular antes de desistir
TempoLimite = 5

# Largura da imagem na janela, em pixels. A altura é calculada depois.
NovaLargura = 640

########################################################################
# Processo de Captura de Vídeo
########################################################################

# while (True) repete para sempre. Só um break, lá embaixo, faz ele parar.
while (True):

    # O requests.get pede a foto ao celular, igual ao navegador quando abre um
    # site. O try/except serve para o caso de dar errado: se der erro no try
    # (ex.: celular desligado), o programa não quebra e segue para o except.
    #   raise_for_status() -> dá erro também se o celular responder, mas
    #                         recusar o pedido (ex.: endereço errado)
    try:
        urlResposta = requests.get(urlEndereco, timeout=TempoLimite)
        urlResposta.raise_for_status()
    except requests.exceptions.RequestException:
        print ("########################################################################")
        print ("# Não Foi Possível Pegar a Imagem do Celular")
        print ("########################################################################")
        print ("# Endereço procurado: ", urlEndereco)
        print ("# - Confira se o aplicativo está aberto, com o servidor iniciado")
        print ("# - Confira se o celular e o computador estão no mesmo Wi-Fi")
        print ("# - Confira se o endereço é igual ao que aparece no aplicativo")
        print ("########################################################################")
        break

    # A foto chega como um arquivo .jpg, que é uma sequência de números de 0 a
    # 255. O np.frombuffer coloca esses números numa lista do NumPy.
    imgArray = np.frombuffer(urlResposta.content, dtype=np.uint8)

    # Ainda não é uma imagem, porque o .jpg guarda os dados compactados. O
    # cv.imdecode desfaz isso e monta a matriz de pixels. É igual ao cv.imread,
    # só que para um arquivo que veio da rede, e não do computador.
    imgServidor = None
    if imgArray.size > 0:
        imgServidor = cv.imdecode(imgArray, cv.IMREAD_COLOR)

    # Se o que chegou não era uma foto, o resultado é None (nada)
    if imgServidor is None:
        print ("O endereço respondeu, mas não enviou uma foto : ", urlEndereco)
        break

    # Diminui a imagem, porque a do celular costuma ser grande. A altura é
    # calculada a partir da largura, para a imagem não ficar deformada.
    #   shape[0] = altura | shape[1] = largura
    #   Ex.: foto de 1920 x 1080 -> 640 x 1080 / 1920 = 360 -> 640 x 360
    NovaAltura = round(NovaLargura * imgServidor.shape[0] / imgServidor.shape[1])
    imgServidor = cv.resize(imgServidor, (NovaLargura, NovaAltura), interpolation=cv.INTER_AREA)

    cv.imshow(NomeJanela, imgServidor)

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
# Fechando a Janela
########################################################################

cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
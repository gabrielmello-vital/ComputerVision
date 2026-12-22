# ACESSO À WEBCAM - EXEMPLO 2 (CONFERINDO SE A CÂMERA ABRIU)
# O que este programa faz:
#   Liga a webcam e mostra a imagem dela numa janela, ao vivo. Se a webcam não
#   for encontrada, mostra uma mensagem explicando e termina.
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X. O ESC não funciona se o terminal estiver selecionado.
#
# O que este exemplo tem de novo:
#   - No Exemplo 1, sem câmera, o programa quebrava com um erro difícil de
#     entender. Aqui ele confere antes e avisa o que aconteceu
#   - O número da câmera fica guardado numa variável, no começo do programa,
#     e assim é fácil de achar e de trocar
#
# Os exemplos desta pasta vão melhorando o programa, um passo de cada vez:
#   - Exemplo 1: só o básico, sem conferir se deu certo
#   - Exemplo 2 (este): confere se a webcam foi encontrada

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Captura de Video"

# O número diz qual câmera usar. A contagem começa no 0:
#   0 = primeira câmera (no notebook, quase sempre a que já vem nele)
#   1 = segunda câmera, 2 = terceira...
# Se não abrir a câmera certa, troque o 0 por 1 ou 2.
WebCam = 0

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
# Processo de Captura de Vídeo
########################################################################

# while (True) repete para sempre. Só um break, lá embaixo, faz ele parar.
while (True):

    # O read() pega a imagem que a câmera está vendo agora e devolve:
    #   Status     -> True se conseguiu, False se deu errado
    #   VideoFrame -> a imagem (uma matriz de pixels, igual à do cv.imread)
    # Neste exemplo o Status não é usado. Ele aparece no Exemplo 3.
    Status, VideoFrame = CapturaVideo.read()

    # A imagem não é espelhada: se você levanta a mão direita, ela aparece do
    # lado esquerdo da tela, como numa foto. O Exemplo 5 mostra como virar.

    # Mostra a imagem. Cada uma aparece no lugar da anterior, e é essa troca
    # rápida que dá a impressão de movimento.
    cv.imshow(NomeJanela, VideoFrame)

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
# Fechando a Janela e a Câmera
########################################################################

# O release() desliga a câmera e deixa ela livre para outros programas.
cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
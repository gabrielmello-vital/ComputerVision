# ACESSO À WEBCAM - EXEMPLO 1 (O MAIS SIMPLES)
# O que este programa faz:
#   Liga a webcam e mostra a imagem dela numa janela, ao vivo.
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X. O ESC não funciona se o terminal estiver selecionado.
#
# Diferença entre ler um vídeo salvo e ler a webcam:
#   - Vídeo salvo: cv.VideoCapture("nome do arquivo"), e uma hora ele acaba
#   - Webcam: cv.VideoCapture(número da câmera), e ela não acaba nunca. O
#     programa só para quando alguém manda parar
#
# Os exemplos desta pasta vão melhorando o programa, um passo de cada vez:
#   - Exemplo 1 (este): só o básico, sem conferir se deu certo

# Se aparecer um erro com "size.width>0 && size.height>0":
#   A webcam não entregou nenhuma imagem. Confira se ela está ligada, se
#   outro programa não está usando (Zoom, Meet, Teams) e se o número da
#   câmera está certo.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Captura de Video"

########################################################################
# Abrindo a WebCam
########################################################################

# O número diz qual câmera usar. A contagem começa no 0:
#   0 = primeira câmera (no notebook, quase sempre a que já vem nele)
#   1 = segunda câmera, 2 = terceira...
# Se não abrir a câmera certa, troque o 0 por 1 ou 2.
CapturaVideo = cv.VideoCapture(0)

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

    # Confere se a janela ainda está aberta. Se alguém clicou no X, o
    # resultado é menor que 1, e o programa para. Sem isso, o imshow abriria
    # a janela de novo na volta seguinte, e o X pareceria não funcionar.
    if cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) < 1:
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
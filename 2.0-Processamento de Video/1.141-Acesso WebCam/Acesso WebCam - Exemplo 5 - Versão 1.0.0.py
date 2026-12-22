# ACESSO À WEBCAM - EXEMPLO 5 (CONFERINDO O TAMANHO E ESPELHANDO A IMAGEM)
# O que este programa faz:
#   Liga a webcam, pede um tamanho de imagem e mostra no terminal o tamanho que
#   a câmera usou de verdade. Depois mostra a imagem ao vivo, virada como num
#   espelho.
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X. O ESC não funciona se o terminal estiver selecionado.
#
# O que este exemplo tem de novo:
#   - No Exemplo 4, a gente pedia um tamanho, mas não sabia se a câmera tinha
#     aceitado. Aqui a gente pergunta para ela, com o get(...)
#   - A imagem é virada com o cv.flip, para ficar como num espelho
#
# Os exemplos desta pasta vão melhorando o programa, um passo de cada vez:
#   - Exemplo 1: só o básico, sem conferir se deu certo
#   - Exemplo 2: confere se a webcam foi encontrada
#   - Exemplo 3: confere também se cada frame foi lido
#   - Exemplo 4: escolhe o tamanho da imagem e os frames por segundo
#   - Exemplo 5 (este): mostra o tamanho usado e vira a imagem, como um espelho
#
# Referência (lista de tamanhos de imagem mais comuns):
#   https://en.wikipedia.org/wiki/List_of_common_resolutions

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Captura de Video"

WebCam = 0

# O que vamos pedir para a câmera. Mude os números e rode de novo.
#   Tamanhos comuns: 640 x 480, 1280 x 720 (HD) e 1920 x 1080 (Full HD)
Largura = 1280     # em pixels
Altura  = 720      # em pixels
FPS     = 30       # frames por segundo: quantas imagens a câmera envia

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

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
# Especificando as Propriedades Desejadas
########################################################################

# O set(...) muda uma configuração da câmera. É o contrário do get(...), que
# só consulta. Ele recebe o nome da configuração e o valor desejado.
#
# Atenção: isto é um PEDIDO, e não uma ordem! Cada câmera só aceita alguns
# tamanhos. Se ela não tiver o que pedimos, usa outro, e o programa NÃO avisa.
#   Ex.: pedir 5000 x 5000 não faz a câmera ter mais qualidade
# Por isso, logo abaixo, a gente confere qual tamanho ela usou de verdade.
CapturaVideo.set(cv.CAP_PROP_FRAME_WIDTH, Largura)
CapturaVideo.set(cv.CAP_PROP_FRAME_HEIGHT, Altura)
CapturaVideo.set(cv.CAP_PROP_FPS, FPS)

########################################################################
# Recuperando o Valor das Propriedades
########################################################################

# O set(...) pede, e o get(...) pergunta como ficou.
# A resposta vem como número com vírgula (1280.0), e o int deixa só a parte
# inteira (1280).
LarguraUsada = int(CapturaVideo.get(cv.CAP_PROP_FRAME_WIDTH))
AlturaUsada  = int(CapturaVideo.get(cv.CAP_PROP_FRAME_HEIGHT))

# Se os dois tamanhos forem diferentes, a câmera não aceitou o pedido
print ("########################################################################")
print ("# Tamanho Pedido .........: ", Largura, "x", Altura)
print ("# Tamanho Usado ..........: ", LarguraUsada, "x", AlturaUsada)
print ("########################################################################")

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

    # O read() pega a imagem que a câmera está vendo agora e devolve:
    #   Status     -> True se conseguiu, False se deu errado
    #   VideoFrame -> a imagem (uma matriz de pixels, igual à do cv.imread).
    #                 Se deu errado, vem None (nada)
    Status, VideoFrame = CapturaVideo.read()

    if Status == True:
        # A câmera mostra você como outra pessoa te vê: se você levanta a mão
        # direita, ela aparece do lado ESQUERDO da tela. O cv.flip vira a
        # imagem, e a mão passa a aparecer do lado direito, como num espelho.
        #    1 -> troca a esquerda com a direita (espelho)
        #    0 -> vira de cabeça para baixo
        #   -1 -> faz os dois
        #   Ex.: uma linha com os pixels 10, 20, 30 vira 30, 20, 10
        # Repare que, no espelho, as letras de um papel ficam ao contrário.
        VideoFrame = cv.flip(VideoFrame, 1)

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
# Fechando a Janela e a Câmera
########################################################################

# O release() desliga a câmera e deixa ela livre para outros programas.
cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
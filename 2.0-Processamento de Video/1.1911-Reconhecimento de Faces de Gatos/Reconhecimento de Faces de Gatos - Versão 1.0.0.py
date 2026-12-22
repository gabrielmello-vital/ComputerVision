# RECONHECIMENTO DE FACES DE GATOS
# O que este programa faz:
#   Liga a webcam, procura caras de gato na imagem e desenha um retângulo em
#   volta de cada uma.
#   Para sair, clique na imagem da câmera e aperte a tecla ESC, ou feche a
#   janela no X.
#
# Como testar sem ter um gato:
#   Mostre para a câmera uma foto de gato no celular. O gato precisa estar
#   olhando de FRENTE. De lado, o programa não reconhece.
#
# Como o computador reconhece um gato:
#   Ele usa um "padrão" pronto (Haar Cascade), criado a partir de muitas fotos
#   de gatos. O padrão tem várias perguntas simples sobre claro e escuro, como
#   "esta parte é mais escura que a de baixo?". Cada pedaço da imagem passa por
#   essas perguntas, e só quem passa por TODAS é considerado um gato.
#   É um jeito mais antigo e mais simples do que uma rede neural: é rápido, mas
#   se engana mais.
#
# Por que o programa também procura rostos de pessoas:
#   Olhos, nariz e boca de gente têm um desenho de claro e escuro parecido com o
#   de um gato, e o padrão às vezes confunde os dois. Por isso, se no mesmo
#   lugar também houver um rosto de pessoa, o programa descarta o resultado.
#   Isso diminui muito os erros, mas não acaba com todos.
#
# Antes de rodar:
#   1. Instale a versão completa do OpenCV: pip install opencv-contrib-python
#      A versão comum (opencv-python) não tem mais o CascadeClassifier
#   2. No WSL, use o Python do Windows (py.exe), por causa da webcam

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Reconhecimento de Faces de Gatos"

# O número diz qual câmera usar. A contagem começa no 0:
#   0 = primeira câmera (no notebook, quase sempre a que já vem nele)
#   1 = segunda câmera, 2 = terceira...
# Se não abrir a câmera certa, troque o 0 por 1 ou 2.
WebCam = 0

# Arquivo com o padrão da cara de gato
NomePadraoGato = "haarcascade_frontalcatface.xml"

# Arquivo com o padrão do rosto de pessoas
NomePadraoPessoa = "haarcascade_frontalface_alt2.xml"

# Quantos frames podem falhar seguidos antes de o programa desistir
LimiteFalhas = 30

########################################################################
# Funções de Apoio
########################################################################

# Responde True se o centro da cara do gato está dentro do rosto da pessoa, ou
# seja, se os dois foram encontrados no mesmo lugar.
def MesmoLugar (Gato, Pessoa):
    x, y, w, h = Gato
    CentroX = x + w / 2
    CentroY = y + h / 2

    px, py, pw, ph = Pessoa
    return px < CentroX < px + pw and py < CentroY < py + ph

########################################################################
# Lendo os Padrões de Reconhecimento
########################################################################

# Confere se o OpenCV instalado tem o CascadeClassifier
if not hasattr(cv, "CascadeClassifier"):
    print ("Este OpenCV não tem o CascadeClassifier.")
    print ("Instale a versão completa : pip install opencv-contrib-python")
    exit()

# Os padrões vêm junto com o OpenCV. O cv.data.haarcascades é o caminho da
# pasta onde eles foram instalados.
PadraoGato   = cv.CascadeClassifier(cv.data.haarcascades + NomePadraoGato)
PadraoPessoa = cv.CascadeClassifier(cv.data.haarcascades + NomePadraoPessoa)

# O empty() responde True se o padrão não foi carregado
if PadraoGato.empty() or PadraoPessoa.empty():
    print ("Não Foram Localizados os Padrões na Pasta : ", cv.data.haarcascades)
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
# Procurando Caras de Gato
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
        # Vira a imagem, para ficar como num espelho: se você move o celular para
        # a direita, ele vai para a direita na tela. O 1 troca a esquerda com a
        # direita. Isto vem antes de tudo, para os retângulos ficarem no lugar.
        VideoFrame = cv.flip(VideoFrame, 1)

        # O padrão só compara claro e escuro, então não precisa das cores
        FrameCinza = cv.cvtColor(VideoFrame, cv.COLOR_BGR2GRAY)

        # Procura as caras de gato na imagem inteira, em vários tamanhos.
        #   scaleFactor=1.3 -> quanto muda o tamanho procurado a cada passada:
        #                      1.3 = 30%. Número menor (ex.: 1.1) acha mais
        #                      gatos, mas também se engana mais
        #   minNeighbors=5  -> quantas vezes a mesma cara precisa ser achada
        #                      para valer. Número maior = menos enganos, mas
        #                      pode deixar de ver algum gato
        Gatos = PadraoGato.detectMultiScale(FrameCinza, scaleFactor=1.3, minNeighbors=5)

        # Procura também os rostos de pessoas. Aqui os números são menos
        # exigentes, para não deixar escapar nenhuma.
        Pessoas = PadraoPessoa.detectMultiScale(FrameCinza, scaleFactor=1.1, minNeighbors=2)

        # Cada cara encontrada vem com 4 números:
        #   x, y -> o canto de cima à esquerda (coluna, linha)
        #   w, h -> a largura (width) e a altura (height)
        # O canto oposto do retângulo é (x + w, y + h).
        #   Ex.: x=100, y=50, w=80, h=80 -> de (100, 50) até (180, 130)
        for (x, y, w, h) in Gatos:

            # Se tem uma pessoa no mesmo lugar, não é um gato
            EhPessoa = False
            for Pessoa in Pessoas:
                if MesmoLugar((x, y, w, h), Pessoa):
                    EhPessoa = True

            if EhPessoa == False:
                cv.rectangle(VideoFrame, (x, y), (x + w, y + h), (255, 255, 0), 2)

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

cv.destroyAllWindows()
CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
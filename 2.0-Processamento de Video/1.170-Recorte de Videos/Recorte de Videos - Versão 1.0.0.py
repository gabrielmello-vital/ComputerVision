# RECORTE DE VÍDEO
# O que este programa faz:
#   Passa um vídeo em duas janelas ao mesmo tempo: uma com o vídeo inteiro, e um
#   retângulo verde marcando uma região, e outra só com essa região recortada.
#   O arquivo do vídeo NÃO muda: o recorte acontece só na hora de mostrar.
#   Para sair antes do fim, clique numa das janelas e aperte a tecla q.
#   Se uma janela abrir em cima da outra, arraste para o lado.
#
# O que é recortar:
#   Cada frame do vídeo é uma matriz de números. Recortar é pegar só algumas
#   linhas e algumas colunas dessa matriz.
#
# Diferença entre recortar e reduzir (pasta Resize de Video):
#   - Reduzir: a imagem inteira aparece, só que menor
#   - Recortar (este): aparece só um pedaço da imagem, sem mudar o tamanho dele
#
# Para que serve:
#   Para olhar só o que interessa. Aqui, o recorte mostra só as vagas do
#   estacionamento, e o carro aparece nele quando chega para estacionar.
#
# Como rodar:
#   Rode a partir da pasta principal do repositório (ComputerVision), porque
#   o caminho "./Videos/" é procurado a partir da pasta aberta no terminal.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanelaOriginal = "Video Original"
NomeJanelaRecorte  = "Video Recortado"
NomeVideo = "Estacionamento.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

# Região que vai ser recortada, em pixels. Mude os números e rode de novo.
#   - A contagem começa no 0, no canto de cima à esquerda da imagem
#   - Linha maior = mais para baixo | Coluna maior = mais para a direita
#   - A imagem mostrada tem 360 linhas e 640 colunas
LinhaInicial  = 20
LinhaFinal    = 200
ColunaInicial = 200
ColunaFinal   = 460

########################################################################
# Lendo o Vídeo
########################################################################

# O cv.VideoCapture só ABRE o arquivo. As imagens ainda não foram lidas:
# isso acontece mais embaixo, uma por vez, com o Video.read().
Video = cv.VideoCapture(CaminhoVideo)

# Se o arquivo não existe, o OpenCV não para o programa sozinho. Por isso
# perguntamos com o isOpened(), que responde True (abriu) ou False (não abriu).
if (Video.isOpened() == False):
    print ("########################################################################")
    print ("# Vídeo Não Encontrado : ", CaminhoVideo)
    print ("########################################################################")
    exit()

########################################################################
# Recortando e Apresentando o Vídeo
########################################################################

# Quantos milissegundos esperar entre um frame e outro, para o vídeo passar
# perto da velocidade normal.
#   Ex.: 25 FPS -> 1000 / 25 = 40 milissegundos para cada frame
FramePorSegundo = Video.get(cv.CAP_PROP_FPS)
EsperaFrame = int(1000 / FramePorSegundo)

while (Video.isOpened()):

    # O Video.read() lê o PRÓXIMO frame e devolve duas coisas:
    #   Status     -> True se conseguiu ler, False se não há mais frames
    #   VideoFrame -> a imagem lida (uma matriz de pixels)
    Status, VideoFrame = Video.read()

    if Status == True:
        # Diminui o frame pela metade, só para as duas janelas caberem na tela
        #   Ex.: 1280 x 720 -> 640 x 360
        VideoFrame = cv.resize(VideoFrame, (0, 0), fx=0.5, fy=0.5, interpolation=cv.INTER_AREA)

        # Recorta a região. A ordem é [linhas, colunas], ou seja, primeiro a
        # altura e depois a largura.
        #   Ex.: [20:200, 200:460] -> linhas 20 a 199 e colunas 200 a 459
        #        O número final não entra, então o recorte tem
        #        200 - 20 = 180 linhas e 460 - 200 = 260 colunas
        #
        # O .copy() cria uma imagem separada. Sem ele, o recorte continuaria
        # ligado ao original, e o retângulo desenhado logo abaixo apareceria
        # também no recorte.
        FrameRecortado = VideoFrame[LinhaInicial:LinhaFinal, ColunaInicial:ColunaFinal].copy()

        # Desenha o retângulo no vídeo original, para mostrar de onde saiu o
        # recorte.
        #   Atenção: aqui a ordem é ao contrário do recorte! Os cantos são
        #   (coluna, linha)
        #   (0, 255, 0) -> a cor, em BGR (azul, verde, vermelho): verde
        #   2           -> a grossura da linha, em pixels
        cv.rectangle(VideoFrame, (ColunaInicial, LinhaInicial), (ColunaFinal, LinhaFinal), (0, 255, 0), 2)

        cv.imshow(NomeJanelaOriginal, VideoFrame)
        cv.imshow(NomeJanelaRecorte, FrameRecortado)

        # O waitKey espera um pouquinho e diz qual tecla foi apertada.
        # Sem ele, as janelas não chegam a mostrar a imagem.
        # O ord('q') é o número que representa a letra q no computador (113), e
        # o & 0xFF aproveita só a parte do resultado que guarda a tecla.
        if cv.waitKey(EsperaFrame) & 0xFF == ord('q'):
            break

    else:
        # Não há mais frames: o vídeo acabou
        break

########################################################################
# Fechando o Vídeo e as Janelas
########################################################################

Video.release()
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
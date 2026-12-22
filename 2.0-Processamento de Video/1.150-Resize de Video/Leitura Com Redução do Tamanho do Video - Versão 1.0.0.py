# LEITURA COM REDUÇÃO DO TAMANHO DO VÍDEO
# O que este programa faz:
#   Abre um vídeo e passa ele em duas janelas ao mesmo tempo: uma com o
#   tamanho original e outra com a metade do tamanho, para comparar.
#   O arquivo do vídeo NÃO muda: a redução acontece só na hora de mostrar.
#   Para sair antes do fim, clique numa das janelas e aperte a tecla q.
#   Se uma janela abrir em cima da outra, arraste para o lado.
#
# Por que diminuir um vídeo:
#   - Para caber na tela
#   - Para o computador trabalhar menos: com metade da largura e metade da
#     altura, cada frame fica com só 1/4 dos pixels
#       Ex.: 640 x 360 = 230400 pixels
#            320 x 180 =  57600 pixels (4 vezes menos)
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
NomeJanelaReduzida = "Video Reduzido"
NomeVideo = "Chaplin.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

# Tamanho do vídeo reduzido, em porcentagem do original.
#   100 = tamanho original | 50 = metade | 25 = um quarto
# Mude este número e rode de novo para ver a diferença.
EscalaPercentual = 50

########################################################################
# Lendo o Vídeo
########################################################################

# O cv.VideoCapture só ABRE o arquivo. As imagens ainda não foram lidas:
# isso acontece mais embaixo, uma por vez, com o Video.read().
Video = cv.VideoCapture(CaminhoVideo)

########################################################################
# Checando se o Vídeo Foi Aberto com Sucesso
########################################################################

# Se o arquivo não existe, o OpenCV não para o programa sozinho. Por isso
# perguntamos com o isOpened(), que responde True (abriu) ou False (não abriu).
if (Video.isOpened() == False):
    print ("########################################################################")
    print ("# Vídeo Não Encontrado : ", CaminhoVideo)
    print ("########################################################################")
    exit()

########################################################################
# Recuperando o Tamanho do Frame
########################################################################

# O Video.get(...) consulta uma informação do vídeo. A resposta vem como
# número com vírgula (640.0), e o int deixa só a parte inteira (640).
LarguraFrame = int(Video.get(cv.CAP_PROP_FRAME_WIDTH))
AlturaFrame  = int(Video.get(cv.CAP_PROP_FRAME_HEIGHT))

########################################################################
# Calculando o Novo Tamanho
########################################################################

# Usamos a mesma porcentagem na largura e na altura. Se fossem diferentes,
# a imagem ficaria esticada ou achatada.
#   Ex.: largura 640 -> 640 x 50 / 100 = 320
#        altura  360 -> 360 x 50 / 100 = 180
# O int é necessário porque não existe meio pixel.
LarguraAlterada = int(LarguraFrame * EscalaPercentual / 100)
AlturaAlterada  = int(AlturaFrame * EscalaPercentual / 100)

# Atenção à ordem: o cv.resize pede (largura, altura). É o contrário do
# shape da matriz, que mostra (linhas, colunas), ou seja, (altura, largura).
NovoTamanho = (LarguraAlterada, AlturaAlterada)

print ("########################################################################")
print ("# Tamanho Original .......: ", LarguraFrame, "x", AlturaFrame)
print ("# Tamanho Reduzido .......: ", LarguraAlterada, "x", AlturaAlterada)
print ("########################################################################")

########################################################################
# Preparando as Duas Janelas
########################################################################

# O cv.moveWindow escolhe onde a janela fica na tela: (distância da esquerda,
# distância do alto), em pixels. A segunda janela começa depois da largura da
# primeira, com 20 pixels de folga, para uma não cobrir a outra.
#   Ex.: 640 + 20 = 660
cv.namedWindow(NomeJanelaOriginal)
cv.namedWindow(NomeJanelaReduzida)
cv.moveWindow(NomeJanelaOriginal, 0, 0)
cv.moveWindow(NomeJanelaReduzida, LarguraFrame + 20, 0)

########################################################################
# Apresentando o Vídeo Original e o Reduzido
########################################################################

# Quantos milissegundos esperar entre um frame e outro, para o vídeo passar
# perto da velocidade normal.
#   Ex.: 25 FPS -> 1000 / 25 = 40 milissegundos para cada frame
FramePorSegundo = Video.get(cv.CAP_PROP_FPS)
EsperaFrame = int(1000 / FramePorSegundo)

while (Video.isOpened()):

    # O Video.read() lê o PRÓXIMO frame e devolve duas coisas:
    #   Status     -> True se conseguiu ler, False se não há mais frames
    #   VideoFrame -> a imagem lida, no tamanho original
    Status, VideoFrame = Video.read()

    if Status == True:
        # O cv.resize cria uma cópia do frame com o novo tamanho.
        #   interpolation -> o jeito de calcular os pixels da imagem nova.
        #   O cv.INTER_AREA é o mais indicado para DIMINUIR: cada pixel novo é
        #   a média dos pixels antigos que ficavam naquele lugar.
        #     Ex.: reduzindo pela metade, 4 pixels viram 1:
        #          10, 20, 30 e 40 -> (10 + 20 + 30 + 40) / 4 = 25
        FrameReduzido = cv.resize(VideoFrame, NovoTamanho, interpolation=cv.INTER_AREA)

        # Mostra o MESMO frame nas duas janelas. O VideoFrame não mudou, porque
        # o cv.resize criou uma cópia: por isso ainda temos o original.
        cv.imshow(NomeJanelaOriginal, VideoFrame)
        cv.imshow(NomeJanelaReduzida, FrameReduzido)

        # O waitKey espera um pouquinho e diz qual tecla foi apertada.
        # Sem ele, as janelas não chegam a mostrar a imagem.
        # Um waitKey só serve para as duas janelas.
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
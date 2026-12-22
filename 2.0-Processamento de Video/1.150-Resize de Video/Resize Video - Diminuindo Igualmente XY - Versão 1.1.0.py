# LEITURA COM REDUÇÃO IGUAL DO VÍDEO (MESMA ESCALA NA LARGURA E NA ALTURA)
# O que este programa faz:
#   Abre um vídeo e passa ele em duas janelas ao mesmo tempo: uma com o
#   tamanho original e outra reduzida, para comparar. A largura e a altura
#   diminuem na mesma proporção, e por isso o vídeo fica menor SEM deformar.
#   O arquivo do vídeo NÃO muda: a redução acontece só na hora de mostrar.
#   Para sair antes do fim, clique numa das janelas e aperte a tecla q.
#   Se uma janela abrir em cima da outra, arraste para o lado.
#
# Diferença para os outros programas desta pasta:
#   - Leitura Com Redução do Tamanho: também não deforma, mas nele a gente
#     faz a conta do novo tamanho. Aqui, quem faz a conta é o cv.resize
#   - Leitura Com Redução Desigual: uma escala para cada lado, e deforma
#   - Leitura Com Tamanho Escolhido: em vez da escala, escolhe os pixels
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

# Quanto sobra da largura E da altura: 1 = tamanho original, 0.5 = metade
# Mude este número e rode de novo para ver a diferença.
# É um número só, usado nos dois lados. É isso que evita a deformação.
Escala = 0.5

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
# Mostrando os Tamanhos
########################################################################

# Esta conta é só para mostrar no terminal. Na hora de reduzir, o cv.resize
# faz a mesma conta sozinho.
#   Ex.: largura 640 x 0,5 = 320
#        altura  360 x 0,5 = 180
print ("########################################################################")
print ("# Tamanho Original .......: ", LarguraFrame, "x", AlturaFrame)
print ("# Tamanho Reduzido .......: ", round(LarguraFrame * Escala), "x", round(AlturaFrame * Escala))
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
        # O cv.resize cria uma cópia do frame com outro tamanho.
        #   (0, 0) -> aqui iria o tamanho final em pixels. Com zeros, o OpenCV
        #             calcula o tamanho sozinho, usando o fx e o fy
        #   fx     -> quanto sobra da largura (x = horizontal)
        #   fy     -> quanto sobra da altura  (y = vertical)
        #
        #   interpolation -> o jeito de calcular os pixels da imagem nova.
        #   O cv.INTER_AREA é o mais indicado para DIMINUIR: cada pixel novo é
        #   a média dos pixels antigos que ficavam naquele lugar.
        #     Ex.: reduzindo pela metade, 4 pixels viram 1:
        #          10, 20, 30 e 40 -> (10 + 20 + 30 + 40) / 4 = 25
        FrameReduzido = cv.resize(VideoFrame, (0, 0), fx=Escala, fy=Escala, interpolation=cv.INTER_AREA)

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
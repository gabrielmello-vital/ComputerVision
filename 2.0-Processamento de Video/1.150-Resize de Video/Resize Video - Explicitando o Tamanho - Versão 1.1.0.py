# LEITURA COM TAMANHO ESCOLHIDO DO VÍDEO (EXPLICITANDO O TAMANHO)
# O que este programa faz:
#   Abre um vídeo e passa ele em duas janelas ao mesmo tempo: uma com o
#   tamanho original e outra com o tamanho que a gente escolher, em pixels.
#   O arquivo do vídeo NÃO muda: a redução acontece só na hora de mostrar.
#   Para sair antes do fim, clique numa das janelas e aperte a tecla q.
#   Se uma janela abrir em cima da outra, arraste para o lado.
#
# Diferença para os outros programas desta pasta:
#   - Leitura Com Redução Igual e Leitura Com Redução Desigual: a gente diz
#     QUANTO SOBRA (ex.: metade), e o tamanho final depende do vídeo
#   - Leitura Com Tamanho Escolhido (este): a gente diz o TAMANHO FINAL (ex.:
#     450 x 300), e ele é sempre o mesmo, qualquer que seja o vídeo
#
# Quando isso é útil:
#   Quando o tamanho precisa ser exato. Uma rede neural, por exemplo, costuma
#   receber todas as imagens do mesmo tamanho.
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
NomeJanelaReduzida = "Video Tamanho Escolhido"
NomeVideo = "Chaplin.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

# Tamanho final do vídeo, em pixels. Mude os números e rode de novo.
NovaLargura = 450
NovaAltura  = 300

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
# Definindo o Novo Tamanho
########################################################################

# Atenção à ordem: o cv.resize pede (largura, altura). É o contrário do
# shape da matriz, que mostra (linhas, colunas), ou seja, (altura, largura).
NovoTamanho = (NovaLargura, NovaAltura)

# Escolher os pixels na mão pode DEFORMAR o vídeo. Para saber se vai deformar,
# compare quanto sobrou de cada lado:
#   largura: 450 / 640 = 0,70 -> sobrou 70%
#   altura:  300 / 360 = 0,83 -> sobrou 83%
# Os números são diferentes, então o vídeo fica um pouco espremido.
#
# Para NÃO deformar, escolha a largura e calcule a altura:
#   nova altura = nova largura x altura original / largura original
#   Ex.: 450 x 360 / 640 = 253 -> use 450 e 253
print ("########################################################################")
print ("# Tamanho Original .......: ", LarguraFrame, "x", AlturaFrame)
print ("# Tamanho Escolhido ......: ", NovaLargura, "x", NovaAltura)
print ("# Sobrou da Largura (%) ..: ", round(100 * NovaLargura / LarguraFrame))
print ("# Sobrou da Altura (%) ...: ", round(100 * NovaAltura / AlturaFrame))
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
# Apresentando o Vídeo Original e o de Tamanho Escolhido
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
        # O cv.resize cria uma cópia do frame com o tamanho escolhido.
        #   interpolation -> o jeito de calcular os pixels da imagem nova.
        #   O cv.INTER_AREA é o mais indicado para DIMINUIR: cada pixel novo é
        #   a média dos pixels antigos que ficavam naquele lugar.
        #     Ex.: se 4 pixels viram 1:
        #          10, 20, 30 e 40 -> (10 + 20 + 30 + 40) / 4 = 25
        #   Para AUMENTAR o vídeo, o mais indicado é o cv.INTER_LINEAR.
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
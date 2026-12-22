# DADOS DO VÍDEO
# O que este programa faz:
#   Abre um vídeo e mostra no terminal os dados dele: largura, altura, frames
#   por segundo, quantidade de frames e duração. Depois, passa o vídeo numa
#   janela e escreve no terminal, a cada segundo, quanto tempo já passou.
#   Para sair antes do fim, clique na janela do vídeo e aperte a tecla q.
#
# O que é um vídeo:
#   Um vídeo é uma sequência de imagens mostradas bem rápido, uma depois da
#   outra. Cada uma dessas imagens se chama FRAME (ou quadro).
#   FPS (frames por segundo) é quantas imagens aparecem em cada segundo.
#     Ex.: um vídeo de 25 FPS mostra 25 imagens por segundo
#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Dados do Vídeo"
NomeVideo  = "EscritorioComposto.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

########################################################################
# Funções de Uso Geral
########################################################################

# Recebe um tempo em milissegundos e escreve no formato horas:minutos:segundos.
#   1 segundo = 1000 milissegundos
#   1 minuto  = 1000 x 60 milissegundos
#   1 hora    = 1000 x 60 x 60 milissegundos
#
# O % dá o RESTO da divisão. Ele tira os segundos que já viraram minutos e
# os minutos que já viraram horas.
#   Ex.: 75000 milissegundos
#     segundos: 75000 / 1000  = 75   -> 75 % 60 = 15
#     minutos:  75000 / 60000 = 1,25 -> o int fica só com a parte inteira: 1
#     horas:    menos de 1 hora      -> 0
#     Aparece no terminal: 00:01:15
def TempoExibicao (TempoMiliSegundos):
    TempoMiliSegundos = int(TempoMiliSegundos)
    seconds = int((TempoMiliSegundos / 1000) % 60)
    minutes = int((TempoMiliSegundos / (1000 * 60)) % 60)
    hours   = int((TempoMiliSegundos / (1000 * 60 * 60)) % 24)

    # %02d escreve o número sempre com 2 algarismos (5 aparece como 05)
    print ("%02d:%02d:%02d" % (hours, minutes, seconds))

########################################################################
# Lendo o Vídeo
########################################################################

# O cv.VideoCapture só ABRE o arquivo. As imagens ainda não foram lidas:
# isso acontece mais embaixo, uma por vez, com o Video.read().
Video = cv.VideoCapture (CaminhoVideo)

########################################################################
# Checando se o Vídeo Foi Aberto com Sucesso
########################################################################

# Se o arquivo não existe, o OpenCV não para o programa sozinho. Por isso
# perguntamos com o isOpened(), que responde True (abriu) ou False (não abriu).
if (Video.isOpened() == False):
    print ("########################################################################")
    print ("# Mensagem de Erro ")
    print ("########################################################################")
    print ("# Vídeo Não Encontrado : ", CaminhoVideo)
    print ("########################################################################")
    exit()

########################################################################
# Recuperando os Dados do Vídeo
########################################################################

# O Video.get(...) consulta uma informação do vídeo. O nome entre parênteses
# diz qual informação queremos. A resposta vem sempre como número com
# vírgula, por isso a largura aparece como 400.0 e não 400.
LarguraFrame = Video.get(cv.CAP_PROP_FRAME_WIDTH)       # em pixels
AlturaFrame  = Video.get(cv.CAP_PROP_FRAME_HEIGHT)      # em pixels
FramePorSegundo  = Video.get(cv.CAP_PROP_FPS)
QuantidadeFrames = Video.get(cv.CAP_PROP_FRAME_COUNT)

# Duração em segundos = total de imagens / imagens por segundo
#   Ex.: 521 frames / 25 FPS = 20,84 segundos
PlaybackTime = QuantidadeFrames / FramePorSegundo

print ("########################################################################")
print ("# Propriedades do Vídeo ")
print ("########################################################################")
print ("# Largura do Frame .......: ", LarguraFrame)
print ("# Altura do Frame ........: ", AlturaFrame)
print ("# Frame por Segundo ......: ", FramePorSegundo)
print ("# Quantidade de Frames ...: ", QuantidadeFrames)
print ("# Tempo de Exibição (s) ..: ", PlaybackTime)
print ("########################################################################")

########################################################################
# Exibindo o Vídeo e o Tempo que Já Passou
########################################################################

# Quantos milissegundos esperar entre um frame e outro, para o vídeo passar
# perto da velocidade normal.
#   Ex.: 25 FPS -> 1000 / 25 = 40 milissegundos para cada frame
EsperaFrame = int(1000 / FramePorSegundo)

# O FPS pode ser quebrado (ex.: 29,97), mas só dá para contar frames inteiros.
# Por isso arredondamos: 29,97 vira 30.
FramesEmUmSegundo = round(FramePorSegundo)

# Conta os frames, para sabermos quando passou 1 segundo de vídeo
iFrame = 0

while (Video.isOpened()):

    # O Video.read() lê o PRÓXIMO frame e devolve duas coisas:
    #   ret   -> True se conseguiu ler, False se não há mais frames
    #   frame -> a imagem lida (uma matriz de pixels, igual à do cv.imread)
    ret, frame = Video.read()

    if ret == True:
        # Cada frame novo aparece no lugar do anterior, na mesma janela.
        # É essa troca rápida que dá a impressão de movimento.
        # "JanelaBase" é o nome que o programa usa para achar a janela, e
        # NomeJanela é o título que aparece em cima dela.
        cv.imshow ("JanelaBase", frame)
        cv.setWindowTitle ("JanelaBase", NomeJanela)

        # O waitKey espera um pouquinho e diz qual tecla foi apertada.
        # Sem ele, a janela não chega a mostrar a imagem.
        # O ord('q') é o número que representa a letra q no computador (113), e
        # o & 0xFF aproveita só a parte do resultado que guarda a tecla.
        if cv.waitKey(EsperaFrame) & 0xFF == ord('q'):
            break

        # Passou 1 segundo de vídeo: escreve o tempo e recomeça a contagem.
        # CAP_PROP_POS_MSEC é a posição atual do vídeo, em milissegundos,
        # ou seja, o tempo que JÁ PASSOU (e não o que falta).
        if (iFrame == FramesEmUmSegundo):
            TempoExibicao (Video.get(cv.CAP_PROP_POS_MSEC))
            iFrame = 0

        iFrame = iFrame + 1

    else:
        # Não há mais frames: o vídeo acabou
        break

# Fecha o arquivo do vídeo e a janela
Video.release()
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
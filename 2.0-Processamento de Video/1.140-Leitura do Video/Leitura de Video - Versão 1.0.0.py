# LEITURA DE VÍDEO
# O que este programa faz:
#   Abre um vídeo que está salvo no computador e passa ele numa janela, do
#   começo ao fim. É o programa mais simples de vídeo, e a base dos outros:
#   abrir, ler um frame de cada vez, mostrar e fechar.
#   Para sair antes do fim, clique na janela do vídeo e aperte a tecla q.
#
# Diferença entre ler uma imagem e ler um vídeo:
#   - Imagem: o cv.imread lê tudo de uma vez, porque é uma imagem só
#   - Vídeo: são muitas imagens (os frames). Por isso abrimos o arquivo uma
#     vez e lemos um frame de cada vez, dentro de uma repetição (while)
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

NomeJanela = "Leitura de Vídeo"
NomeVideo = "EscritorioComposto.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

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
# Apresentando o Vídeo
########################################################################

# FPS (frames por segundo) é quantas imagens aparecem em cada segundo.
# Com ele, calculamos quantos milissegundos esperar entre um frame e outro,
# para o vídeo passar perto da velocidade normal.
#   Ex.: 25 FPS -> 1000 / 25 = 40 milissegundos para cada frame
FramePorSegundo = Video.get(cv.CAP_PROP_FPS)
EsperaFrame = int(1000 / FramePorSegundo)

# Cada volta do while mostra um frame
while (Video.isOpened()):

    # O Video.read() lê o PRÓXIMO frame e devolve duas coisas:
    #   Status     -> True se conseguiu ler, False se não há mais frames
    #   VideoFrame -> a imagem lida (uma matriz de pixels, igual à do cv.imread)
    Status, VideoFrame = Video.read()

    if Status == True:
        # Cada frame novo aparece no lugar do anterior, na mesma janela.
        # É essa troca rápida que dá a impressão de movimento.
        # "JanelaBase" é o nome que o programa usa para achar a janela, e
        # NomeJanela é o título que aparece em cima dela.
        cv.imshow("JanelaBase", VideoFrame)
        cv.setWindowTitle("JanelaBase", NomeJanela)

        # O waitKey espera um pouquinho e diz qual tecla foi apertada.
        # Sem ele, a janela não chega a mostrar a imagem.
        # O ord('q') é o número que representa a letra q no computador (113), e
        # o & 0xFF aproveita só a parte do resultado que guarda a tecla.
        if cv.waitKey(EsperaFrame) & 0xFF == ord('q'):
            break

    else:
        # Não há mais frames: o vídeo acabou
        break

# Fecha o arquivo do vídeo e a janela
Video.release()
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
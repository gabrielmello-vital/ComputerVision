# SALVANDO AS IMAGENS DE UM VÍDEO
# O que este programa faz:
#   Lê um vídeo e salva uma imagem dele a cada segundo, como se tirasse uma
#   foto por segundo. As imagens ficam na pasta Videos/Slides, com os nomes
#   Slide-1.jpg, Slide-2.jpg, Slide-3.jpg...
#   Este programa NÃO abre janela. Ele só mostra no terminal o que salvou.
#
# Para que serve:
#   - Ver o resumo de um vídeo sem precisar assistir inteiro
#   - Juntar imagens para treinar uma rede neural
#
# Por que não salvar todos os frames:
#   Seriam imagens demais, e quase iguais.
#     Ex.: um vídeo de 20 segundos com 25 frames por segundo tem 500 imagens.
#          Salvando uma por segundo, são só 20
#
# Como rodar:
#   Rode a partir da pasta principal do repositório (ComputerVision), porque
#   o caminho "./Videos/" é procurado a partir da pasta aberta no terminal.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import os

########################################################################
# Definições Gerais
########################################################################

NomeVideo = "EscritorioComposto.mp4"
CaminhoVideo = "./Videos/" + NomeVideo

# Pasta onde as imagens vão ser salvas
CaminhoSaida = "./2.0-Processamento de Video/1.172-Salvando as Imagens de um Vídeo/Output/"

########################################################################
# Lendo o Vídeo
########################################################################

# O cv.VideoCapture só ABRE o arquivo. As imagens são lidas mais embaixo,
# uma por vez, com o CapturaVideo.read().
CapturaVideo = cv.VideoCapture(CaminhoVideo)

# Se o arquivo não existe, o OpenCV não para o programa sozinho. Por isso
# perguntamos com o isOpened(), que responde True (abriu) ou False (não abriu).
if (CapturaVideo.isOpened() == False):
    print ("Não Foi Localizado o Vídeo : ", CaminhoVideo)
    exit()

########################################################################
# Criando a Pasta de Saída
########################################################################

# O cv.imwrite não cria pastas: se a pasta não existir, ele não salva nada e
# nem avisa. O os.makedirs cria a pasta antes.
#   exist_ok=True -> se a pasta já existir, tudo bem, não dá erro
os.makedirs(CaminhoSaida, exist_ok=True)

########################################################################
# Recuperando as Propriedades do Vídeo
########################################################################

# FPS (frames por segundo) é quantas imagens aparecem em cada segundo. Se o
# vídeo tem 25 FPS, a cada 25 frames passou 1 segundo.
FramePorSegundo = CapturaVideo.get(cv.CAP_PROP_FPS)

# O FPS pode ser quebrado (ex.: 29,97), mas só dá para contar frames inteiros.
# Por isso arredondamos: 29,97 vira 30.
FramesEmUmSegundo = round(FramePorSegundo)

########################################################################
# Salvando Uma Imagem a Cada Segundo
########################################################################

# Conta os frames, para sabermos quando passou 1 segundo de vídeo
iFrame = 0

# Conta as imagens salvas. É o número que vai no nome do arquivo.
iSlide = 0

while (CapturaVideo.isOpened()):

    # O read() lê o PRÓXIMO frame e devolve duas coisas:
    #   Status     -> True se conseguiu ler, False se não há mais frames
    #   VideoFrame -> a imagem lida (uma matriz de pixels)
    Status, VideoFrame = CapturaVideo.read()

    if Status == True:

        # Passou 1 segundo de vídeo: salva este frame e recomeça a contagem
        if (iFrame == FramesEmUmSegundo):
            iSlide = iSlide + 1

            # O str transforma o número em texto, para juntar com o nome
            #   Ex.: "Slide-" + "3" + ".jpg" -> Slide-3.jpg
            NomeImagem = "Slide-" + str(iSlide) + ".jpg"

            # O cv.imwrite salva a matriz como arquivo de imagem. Ele responde
            # True se salvou e False se não conseguiu.
            # Se já existir um arquivo com esse nome, ele é substituído.
            Salvou = cv.imwrite(CaminhoSaida + NomeImagem, VideoFrame)
            if Salvou == False:
                print ("Não Foi Possível Salvar : ", CaminhoSaida + NomeImagem)
                break

            print ("Imagem Salva : ", CaminhoSaida + NomeImagem)
            iFrame = 0

        iFrame = iFrame + 1

    else:
        # Não há mais frames: o vídeo acabou
        break

print ("########################################################################")
print ("# Quantidade de Imagens Salvas : ", iSlide)
print ("########################################################################")

########################################################################
# Fechando o Arquivo de Vídeo
########################################################################

CapturaVideo.release()

########################################################################
# FIM DO PROGRAMA
########################################################################
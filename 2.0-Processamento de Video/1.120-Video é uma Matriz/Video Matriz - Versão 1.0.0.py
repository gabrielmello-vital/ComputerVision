# VÍDEO É UMA MATRIZ (MONTAGEM PASSO A PASSO)
# O que este programa faz:
#   Começa com uma imagem preta de 256 x 256 e vai pintando uma parte de cada
#   vez, até formar três molduras (vermelha, laranja e amarela) e um quadrado
#   verde-limão no centro. Cada etapa é guardada como um FRAME, e no fim os
#   frames passam em sequência numa janela, como um vídeo.
#   Para sair antes do fim, clique na janela e aperte a tecla q.
#   Quando a montagem terminar, aperte qualquer tecla para fechar.
#
# O que é um vídeo:
#   Um vídeo é uma sequência de imagens (os frames) mostradas uma depois da
#   outra. Cada imagem é uma matriz de números, então o vídeo inteiro também
#   é uma matriz: várias imagens empilhadas, como as folhas de um bloquinho.
#
# Diferença para a versão 1.0.0:
#   - Versão 1.0.0: mostra só a imagem pronta, parada
#   - Versão 1.1.0 (esta): mostra a imagem sendo montada, como um vídeo

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Video Matriz"

# Quantos frames aparecem por segundo. Um vídeo comum usa 24, 25 ou 30.
# Aqui são só 2, para dar tempo de ver cada parte sendo pintada.
FramePorSegundo = 2

########################################################################
# Construindo os Frames
########################################################################

# Cada cor é formada por três números, de 0 (nada) a 255 (máximo).
# No OpenCV a ordem é BGR: azul (Blue), verde (Green) e vermelho (Red).
#   (0,   0,   0)   -> preto        (nenhuma das três cores)
#   (0,   0, 255)   -> vermelho     (só vermelho)
#   (0, 128, 255)   -> laranja      (vermelho com metade do verde)
#   (0, 255, 255)   -> amarelo      (vermelho com verde)
#   (0, 255, 128)   -> verde-limão  (verde com metade do vermelho)
CorPreta = (0, 0, 0)

# np.full cria uma matriz já preenchida com um valor. Aqui, tudo preto.
#   (256, 256, 3)  -> 256 linhas, 256 colunas e 3 números por pixel
#   dtype=np.uint8 -> números inteiros de 0 a 255
ImagemMatriz = np.full((256, 256, 3), CorPreta, dtype=np.uint8)

# Como escolher um pedaço da imagem:
#   ImagemMatriz[linhas, colunas, canais] = cor
#
#   - A contagem começa no 0, e a linha 0 fica no ALTO da imagem
#   - O número final NÃO entra: 0:32 pega da linha 0 até a 31 (32 linhas)
#   - Só os dois pontos (:) quer dizer "todas"
#   - :32 é o mesmo que 0:32, e 224: vai da 224 até a última (255)
#   - O :3 no fim pega os três canais (azul, verde e vermelho)
#
#   Ex.: ImagemMatriz[0:32, :, :3] = (0, 0, 255)
#        linhas 0 a 31, todas as colunas, ficam vermelhas

# Lista onde vamos guardar os frames, na ordem em que devem aparecer.
#   Frames.append(...) coloca mais um frame no fim da lista.
#   O .copy() tira uma "foto" da imagem naquele momento. Sem ele, todos os
#   frames seriam a mesma imagem, e o vídeo mostraria só o desenho pronto.
Frames = []
Frames.append(ImagemMatriz.copy())                 # 1º frame: tudo preto

# Moldura 1 - vermelha
#   Fica encostada na borda da imagem.
ImagemMatriz[0:32, :, :3] = (0, 0, 255)            # linha superior
Frames.append(ImagemMatriz.copy())

ImagemMatriz[:, :32, :3] = (0, 0, 255)             # coluna esquerda
Frames.append(ImagemMatriz.copy())

ImagemMatriz[:, 224:256, :3] = (0, 0, 255)         # coluna direita
Frames.append(ImagemMatriz.copy())

ImagemMatriz[224:, :, :3] = (0, 0, 255)            # linha inferior
Frames.append(ImagemMatriz.copy())

# Moldura 2 - laranja
#   Fica dentro da primeira. Começa em 32, onde a primeira termina.
ImagemMatriz[32:64, 32:224, :3] = (0, 128, 255)    # linha superior
Frames.append(ImagemMatriz.copy())

ImagemMatriz[64:224, 32:64, :3] = (0, 128, 255)    # coluna esquerda
Frames.append(ImagemMatriz.copy())

ImagemMatriz[64:224, 192:224, :3] = (0, 128, 255)  # coluna direita
Frames.append(ImagemMatriz.copy())

ImagemMatriz[192:224, 32:224, :3] = (0, 128, 255)  # linha inferior
Frames.append(ImagemMatriz.copy())

# Moldura 3 - amarela
#   Fica dentro da segunda. Começa em 64, onde a segunda termina.
ImagemMatriz[64:96, 64:192, :3] = (0, 255, 255)    # linha superior
Frames.append(ImagemMatriz.copy())

ImagemMatriz[96:192, 64:96, :3] = (0, 255, 255)    # coluna esquerda
Frames.append(ImagemMatriz.copy())

ImagemMatriz[96:192, 160:192, :3] = (0, 255, 255)  # coluna direita
Frames.append(ImagemMatriz.copy())

ImagemMatriz[160:192, 64:192, :3] = (0, 255, 255)  # linha inferior
Frames.append(ImagemMatriz.copy())

# Centro - verde-limão
#   Linhas 96 a 159 e colunas 96 a 159: um quadrado de 64 x 64 pixels.
ImagemMatriz[96:160, 96:160, :3] = (0, 255, 128)
Frames.append(ImagemMatriz.copy())

########################################################################
# Juntando os Frames em um Vídeo
########################################################################

# O np.array junta todas as imagens da lista em uma matriz só: o vídeo.
# O shape diz o tamanho dela, com 4 números:
#   (14, 256, 256, 3) -> 14 frames, 256 linhas, 256 colunas e 3 cores
#   Ex.: Video[0] é o primeiro frame, e Video[13] é o último
Video = np.array(Frames)
QuantidadeFrames = Video.shape[0]

print ("########################################################################")
print ("# O Vídeo é uma Matriz ")
print ("########################################################################")
print ("# Tamanho da Matriz ......: ", Video.shape)
print ("# Quantidade de Frames ...: ", QuantidadeFrames)
print ("# Tempo de Exibição (s) ..: ", QuantidadeFrames / FramePorSegundo)
print ("########################################################################")

########################################################################
# Exibindo o Vídeo
########################################################################

# A imagem é pequena (256 x 256). O WINDOW_NORMAL deixa mudar o tamanho da
# janela, e o resizeWindow aumenta para 512 x 512, só na hora de mostrar.
cv.namedWindow(NomeJanela, cv.WINDOW_NORMAL)
cv.resizeWindow(NomeJanela, 512, 512)

# Quantos milissegundos cada frame fica na tela
#   Ex.: 2 FPS -> 1000 / 2 = 500 milissegundos (meio segundo)
EsperaFrame = int(1000 / FramePorSegundo)

# O for pega um frame de cada vez. Cada frame aparece no lugar do anterior,
# na mesma janela, e é isso que faz a montagem parecer um vídeo.
# Não precisa trocar BGR por RGB, porque o cv.imshow também usa BGR.
ApertouQ = False
for frame in Video:
    cv.imshow(NomeJanela, frame)

    # Espera o tempo do frame. Se a tecla q for apertada, sai do for.
    if cv.waitKey(EsperaFrame) & 0xFF == ord('q'):
        ApertouQ = True
        break

# No fim, o último frame continua na tela até alguma tecla ser apertada.
# Se a pessoa já saiu com o q, não precisa esperar.
if ApertouQ == False:
    cv.waitKey(0)

cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
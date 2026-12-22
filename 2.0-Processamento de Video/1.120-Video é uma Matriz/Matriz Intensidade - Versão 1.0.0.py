# MATRIZ DE INTENSIDADE
# O que este programa faz:
#   Cria uma matriz de 256 x 256 só com zeros e vai trocando os números de
#   algumas partes, até formar três molduras (uma dentro da outra) e um
#   quadrado no centro. A cada parte pintada ele guarda uma cópia, e no fim
#   mostra essas cópias em 4 janelas, como um passo a passo do desenho.
#   Feche uma janela para a próxima aparecer.
#
# O que isso tem a ver com vídeo:
#   Um vídeo é uma sequência de imagens (os frames), e cada imagem é uma
#   matriz de números. Mudar os números da matriz é mudar a imagem.
#   Aqui montamos UMA imagem na mão, para ver isso acontecendo.
#
# Diferença para o "Video Matriz" (nesta mesma pasta):
#   - Matriz Intensidade (este): cada pixel é UM número, a intensidade
#   - Video Matriz: cada pixel são TRÊS números (azul, verde e vermelho)
#
# Referência:
#   https://medium.com/codex/image-processing-color-conversions-7090b98d583

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import numpy as np
import matplotlib.pyplot as plt

########################################################################
# Construindo a Matriz
########################################################################

# np.zeros cria uma matriz cheia de zeros, com 256 linhas e 256 colunas.
# dtype=np.uint8 diz que cada número é inteiro e vai de 0 a 255, que é o
# jeito mais comum de guardar os pixels de uma imagem.
Matriz = np.zeros([256, 256], dtype=np.uint8)

# Como escolher um pedaço da matriz:
#   Matriz[linha inicial:linha final, coluna inicial:coluna final] = valor
#
#   - A contagem começa no 0, e a linha 0 fica no ALTO da imagem
#   - O número final NÃO entra: 0:32 pega da linha 0 até a 31 (32 linhas)
#   - Só os dois pontos (:) quer dizer "todas"
#   - :32 é o mesmo que 0:32, e 224: vai da 224 até a última (255)
#
#   Ex.: Matriz[0:32, :] = 40 -> linhas 0 a 31, todas as colunas, viram 40
#
# Por que usar o .copy()?
#   Ele tira uma "foto" de como a matriz está naquele momento. Sem ele, todos
#   os nomes apontariam para a mesma matriz, e todas as figuras mostrariam
#   o desenho final.

# Moldura 1 - intensidade 40
#   Fica encostada na borda da imagem.
Matriz[0:32, :] = 40             # linha superior
MatrizLinhaSuperior1 = Matriz.copy()

Matriz[:, :32] = 40              # coluna esquerda
MatrizColunaEsquerda1 = Matriz.copy()

Matriz[:, 224:256] = 40          # coluna direita
MatrizColunaDireita1 = Matriz.copy()

Matriz[224:, :] = 40             # linha inferior
MatrizLinhaInferior1 = Matriz.copy()

# Moldura 2 - intensidade 80
#   Fica dentro da primeira. Começa em 32, onde a primeira termina.
Matriz[32:64, 32:224] = 80       # linha superior
MatrizLinhaSuperior2 = Matriz.copy()

Matriz[64:224, 32:64] = 80       # coluna esquerda
MatrizColunaEsquerda2 = Matriz.copy()

Matriz[64:224, 192:224] = 80     # coluna direita
MatrizColunaDireita2 = Matriz.copy()

Matriz[192:224, 32:224] = 80     # linha inferior
MatrizLinhaInferior2 = Matriz.copy()

# Moldura 3 - intensidade 160
#   Fica dentro da segunda. Começa em 64, onde a segunda termina.
Matriz[64:96, 64:192] = 160      # linha superior
MatrizLinhaSuperior3 = Matriz.copy()

Matriz[96:192, 64:96] = 160      # coluna esquerda
MatrizColunaEsquerda3 = Matriz.copy()

Matriz[96:192, 160:192] = 160    # coluna direita
MatrizColunaDireita3 = Matriz.copy()

Matriz[160:192, 64:192] = 160    # linha inferior
MatrizLinhaInferior3 = Matriz.copy()

# Centro - intensidade 220
#   Linhas 96 a 159 e colunas 96 a 159: um quadrado de 64 x 64 pixels.
Matriz[96:160, 96:160] = 220
MatrizCentro = Matriz.copy()

########################################################################
# Apresentação dos Resultados
########################################################################

# Como cada figura é montada:
#   plt.figure(figsize=(14, 5)) -> cria a janela (largura e altura em polegadas)
#   plt.suptitle(...)           -> título geral, no alto da janela
#   add_subplot(1, 4, 2)        -> divide a janela em 1 linha e 4 colunas, e
#                                  usa o 2º espaço
#   plt.imshow(...)             -> desenha a matriz como imagem
#   plt.title(...)              -> título só daquele espaço
#   plt.show()                  -> mostra a janela e espera você fechar
#
# As cores NÃO estão na matriz! Ela só tem números. Quem escolhe as cores é
# o Matplotlib, com uma tabela que liga cada número a uma cor:
#   cmap='viridis'   -> números baixos ficam roxos, e números altos ficam
#                       amarelos
#   vmin=0, vmax=255 -> a tabela vai sempre de 0 a 255. Assim, a mesma
#                       intensidade tem a MESMA cor em todas as figuras.
#                       Sem isso, o maior número de cada figura ficaria
#                       sempre amarelo: o 40, o 80 e o 160 pareceriam iguais.

# Moldura 1
Grafico = plt.figure(figsize=(14, 5))
plt.suptitle("Transição das Imagens (Primeira Mudança)", fontsize=20, weight='bold')

Grafico.add_subplot(1, 4, 1)
plt.imshow(MatrizLinhaSuperior1, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Superior\nMatriz[0:32, :]")

Grafico.add_subplot(1, 4, 2)
plt.imshow(MatrizColunaEsquerda1, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Esquerda\nMatriz[:, :32]")

Grafico.add_subplot(1, 4, 3)
plt.imshow(MatrizColunaDireita1, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Direita\nMatriz[:, 224:256]")

Grafico.add_subplot(1, 4, 4)
plt.imshow(MatrizLinhaInferior1, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Inferior\nMatriz[224:, :]")

plt.tight_layout()     # ajusta os espaços para os títulos não se encostarem
plt.show()

# Moldura 2
Grafico = plt.figure(figsize=(14, 5))
plt.suptitle("Transição das Imagens (Segunda Mudança)", fontsize=20, weight='bold')

Grafico.add_subplot(1, 4, 1)
plt.imshow(MatrizLinhaSuperior2, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Superior\nMatriz[32:64, 32:224]")

Grafico.add_subplot(1, 4, 2)
plt.imshow(MatrizColunaEsquerda2, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Esquerda\nMatriz[64:224, 32:64]")

Grafico.add_subplot(1, 4, 3)
plt.imshow(MatrizColunaDireita2, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Direita\nMatriz[64:224, 192:224]")

Grafico.add_subplot(1, 4, 4)
plt.imshow(MatrizLinhaInferior2, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Inferior\nMatriz[192:224, 32:224]")

plt.tight_layout()
plt.show()

# Moldura 3
Grafico = plt.figure(figsize=(14, 5))
plt.suptitle("Transição das Imagens (Terceira Mudança)", fontsize=20, weight='bold')

Grafico.add_subplot(1, 4, 1)
plt.imshow(MatrizLinhaSuperior3, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Superior\nMatriz[64:96, 64:192]")

Grafico.add_subplot(1, 4, 2)
plt.imshow(MatrizColunaEsquerda3, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Esquerda\nMatriz[96:192, 64:96]")

Grafico.add_subplot(1, 4, 3)
plt.imshow(MatrizColunaDireita3, cmap='viridis', vmin=0, vmax=255)
plt.title("Coluna Direita\nMatriz[96:192, 160:192]")

Grafico.add_subplot(1, 4, 4)
plt.imshow(MatrizLinhaInferior3, cmap='viridis', vmin=0, vmax=255)
plt.title("Linha Inferior\nMatriz[160:192, 64:192]")

plt.tight_layout()
plt.show()

# Centro (desenho completo)
Grafico = plt.figure(figsize=(8, 6))
plt.suptitle("Transição das Imagens (Quarta Mudança)", fontsize=20, weight='bold')

Grafico.add_subplot(1, 1, 1)
plt.imshow(MatrizCentro, cmap='viridis', vmin=0, vmax=255)
plt.title("Centro\nMatriz[96:160, 96:160]")

plt.tight_layout()
plt.show()

########################################################################
# FIM DO PROGRAMA
########################################################################
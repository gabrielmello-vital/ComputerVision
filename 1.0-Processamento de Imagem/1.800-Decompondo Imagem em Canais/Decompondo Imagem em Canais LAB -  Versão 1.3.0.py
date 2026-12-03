# O LAB é outra forma de descrever uma cor com 3 números, criada para ficar parecida
# com o jeito que o olho humano percebe as cores.
# O RGB diz QUANTO de vermelho, verde e azul existe na cor.
# O LAB separa a CLAREZA da cor e descreve a cor com dois eixos de cores OPOSTAS:
#   L - Luminosidade (Lightness): o quanto a cor é CLARA. 0 = preto, 255 = branco.
#   A - eixo verde <-> vermelho:  abaixo de 128 puxa para o VERDE,
#                                 acima de 128 puxa para o VERMELHO.
#   B - eixo azul <-> amarelo:    abaixo de 128 puxa para o AZUL,
#                                 acima de 128 puxa para o AMARELO.
# No OpenCV, o A e o B vão de 0 a 255, e o 128 é o meio: A = 128 e B = 128 quer dizer
# "nem verde nem vermelho, nem azul nem amarelo", ou seja, um tom de CINZA.
#
# Diferença para o HSV:
#   - No HSV, a cor é um ÂNGULO (o H) numa roda de cores: só olhando o H já se sabe
#     qual é a cor, e o cone é montado girando em volta do centro.
#   - No LAB não existe ângulo: a cor sai da COMBINAÇÃO do A com o B, como as
#     coordenadas x e y de um mapa. Exemplo: laranja = A alto (puxa para o vermelho)
#     + B alto (puxa para o amarelo).
#   - No LAB, cores que ficam perto no gráfico também PARECEM parecidas para o olho
#     humano. Por isso ele é muito usado para comparar cores.
# Exemplos no OpenCV:  vermelho puro -> L = 136, A = 208, B = 195
#                      verde puro    -> L = 224, A =  42, B = 211
#                      cinza médio   -> L = 137, A = 128, B = 128
#
# Neste exemplo, cada pixel da foto vira um PONTO no espaço LAB:
#   - o A decide a posição na direção verde <-> vermelho;
#   - o B decide a posição na direção azul <-> amarelo;
#   - o L decide a altura (embaixo = escuro, em cima = claro).
# Cada ponto é pintado com a cor original do pixel. Na janela do Matplotlib dá para
# GIRAR o gráfico com o mouse. Olhando de CIMA, aparece o "mapa de cores" A x B.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

#
########################################################################
# Funções de Apoio
########################################################################
#
def DesenhaEixosLAB ( Eixo ):
    # Os eixos A e B são desenhados no "chão" (L = 0), já centralizados:
    # o 128 do OpenCV vira o 0 do gráfico, que é o ponto dos cinzas.

    # Eixo A: metade verde (valores baixos) e metade vermelha (valores altos)
    Eixo.plot([-110, 0], [0, 0], [0, 0], color="green", linewidth=3)
    Eixo.plot([0, 110], [0, 0], [0, 0], color="red", linewidth=3)

    # Eixo B: metade azul (valores baixos) e metade amarela (valores altos)
    Eixo.plot([0, 0], [-110, 0], [0, 0], color="blue", linewidth=3)
    Eixo.plot([0, 0], [0, 110], [0, 0], color="gold", linewidth=3)

    # Eixo L: os cinzas, do preto (embaixo) ao branco (em cima)
    Eixo.plot([0, 0], [0, 0], [0, 255], color="black", linewidth=1, linestyle="--")

    Eixo.text(-135, 0, 0, "verde\n(A baixo)", ha="center", fontsize=7)
    Eixo.text(135, 0, 0, "vermelho\n(A alto)", ha="center", fontsize=7)
    Eixo.text(0, -135, 0, "azul\n(B baixo)", ha="center", fontsize=7)
    Eixo.text(0, 135, 0, "amarelo\n(B alto)", ha="center", fontsize=7)
    Eixo.text(0, 0, 270, "branco (L alto)", ha="center", fontsize=7)
    Eixo.text(0, 0, -25, "preto (L baixo)", ha="center", fontsize=7)

    Eixo.set_xlim(-110, 110)   # as cores de uma foto comum ficam dentro dessa faixa
    Eixo.set_ylim(-110, 110)
    Eixo.set_zlim(0, 255)
    Eixo.set_box_aspect((1, 1, 0.85), zoom=1.35)   # zoom deixa o gráfico maior no quadro
    Eixo.view_init(elev=22, azim=-55)
    Eixo.set_axis_off()
    return ()

def PixelsNoLAB ( Eixo, imgLAB, imgRGB, QtdPontos ):
    # Uma foto tem centenas de milhares de pixels. Desenhar todos deixaria a janela
    # muito lenta, então pegamos só 1 pixel a cada "Passo" linhas e colunas.
    Altura, Largura = imgLAB.shape[:2]
    Passo = max(1, int(np.sqrt(Altura * Largura / QtdPontos)))

    # reshape(-1, 3) transforma a matriz de pixels numa lista: uma linha por pixel
    AmostraLAB = imgLAB[::Passo, ::Passo].reshape(-1, 3).astype(float)
    AmostraRGB = imgRGB[::Passo, ::Passo].reshape(-1, 3)

    # Tirando 128 do A e do B, o cinza fica no centro (0) do gráfico
    X = AmostraLAB[:, 1] - 128      # A
    Y = AmostraLAB[:, 2] - 128      # B
    Z = AmostraLAB[:, 0]            # L

    # Cada ponto recebe a cor original do pixel (o Matplotlib usa cores de 0 a 1)
    Eixo.scatter(X, Y, Z, c=AmostraRGB / 255.0, s=6, depthshade=False)
    return ()

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Lapis.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
QtdPontos = 5000          # quantos pixels (aproximadamente) aparecem no gráfico

#
########################################################################
# Lendo a Imagem
########################################################################
#
ImagemColorida = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

#
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if ImagemColorida is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem)
    exit ()

#
########################################################################
# Transformando para o Padrão LAB
########################################################################
#
imgRGB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgLAB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2LAB)

#
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
# O cv.split separa a imagem LAB em 3 matrizes do tamanho da imagem, uma para cada
# canal: L recebe todos os L, A todos os A e B todos os B.
L, A, B = cv.split(imgLAB)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
# A figura é dividida numa grade de 2 linhas x 6 colunas:
#   - em cima, a foto ocupa 3 colunas e o gráfico LAB ocupa as outras 3;
#   - embaixo, cada canal ocupa 2 colunas.
Grafico = plt.figure(figsize=(13, 8))
Grade = Grafico.add_gridspec(2, 6, height_ratios=[1.3, 1])

Grafico.add_subplot(Grade[0, 0:3])
plt.imshow(imgRGB)
plt.title("Original")
plt.axis("off")

EixoLAB = Grafico.add_subplot(Grade[0, 3:6], projection="3d")
DesenhaEixosLAB(EixoLAB)
PixelsNoLAB(EixoLAB, imgLAB, imgRGB, QtdPontos)
EixoLAB.set_title("Pixels da imagem no espaço LAB (gire com o mouse)", pad=20)

# Cada canal tem 1 número por pixel, por isso é mostrado em tons de cinza.
# Nos canais A e B, o cinza médio (128) é "neutro"; mais claro ou mais escuro
# mostra para qual lado do eixo a cor puxa.
Grafico.add_subplot(Grade[1, 0:2])
plt.imshow(L, cmap="gray", vmin=0, vmax=255)
plt.title("Canal L (Luminosidade)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 2:4])
plt.imshow(A, cmap="gray", vmin=0, vmax=255)
plt.title("Canal A (verde <-> vermelho)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 4:6])
plt.imshow(B, cmap="gray", vmin=0, vmax=255)
plt.title("Canal B (azul <-> amarelo)")
plt.axis("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
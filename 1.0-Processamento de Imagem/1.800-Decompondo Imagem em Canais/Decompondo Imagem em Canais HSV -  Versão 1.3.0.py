# O HSV (Hue, Saturation, Value) é outra forma de descrever uma cor com 3 números.
# O RGB diz QUANTO de vermelho, verde e azul existe na cor (como misturar 3 lâmpadas).
# O HSV descreve a cor do jeito que falamos no dia a dia:
#   H - Matiz (Hue):            QUAL é a cor (vermelho, amarelo, verde, azul...).
#                               É um ângulo na roda de cores; no OpenCV vai de 0 a 179.
#   S - Saturação (Saturation): o quanto a cor é VIVA. 0 = cinza, 255 = cor pura.
#   V - Valor (Value):          o quanto a cor é CLARA. 0 = preto, 255 = brilho máximo.
# Neste exemplo, cada pixel da foto vira um PONTO dentro do cone HSV:
#   - o H decide em que direção (ângulo) o ponto fica, dando a volta no cone;
#   - o S decide o quanto ele se afasta do centro (centro = cinza, borda = cor pura);
#   - o V decide a altura (embaixo = escuro, em cima = claro).
# Cada ponto é pintado com a cor original do pixel. Na janela do Matplotlib dá para
# GIRAR o cone com o mouse e ver onde ficam as cores de cada lápis.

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
def DesenhaContornoCone ( Eixo ):
    # Desenha só as "bordas" do cone, para servir de referência para os pontos.
    Angulos = np.linspace(0, 2 * np.pi, 100)

    # Círculo do topo (V máximo)
    Eixo.plot(np.cos(Angulos), np.sin(Angulos), np.ones_like(Angulos),
              color="gray", linewidth=1)

    # Linhas da ponta (V = 0, preto) até o círculo do topo
    for Graus in range(0, 360, 60):
        Angulo = np.radians(Graus)
        Eixo.plot([0, np.cos(Angulo)], [0, np.sin(Angulo)], [0, 1],
                  color="gray", linewidth=0.6)

    # Eixo central: os cinzas (S = 0), do preto (embaixo) ao branco (em cima)
    Eixo.plot([0, 0], [0, 0], [0, 1], color="black", linewidth=1, linestyle="--")

    # Valores de H como o OpenCV mostra (graus divididos por 2)
    for Graus, Nome in [(0, "vermelho"), (60, "amarelo"), (120, "verde"),
                        (180, "ciano"), (240, "azul"), (300, "magenta")]:
        Angulo = np.radians(Graus)
        Eixo.text(1.25 * np.cos(Angulo), 1.25 * np.sin(Angulo), 1.0,
                  f"H={Graus // 2}\n{Nome}", ha="center", fontsize=7)

    Eixo.text(0, 0, -0.08, "preto", ha="center", fontsize=7)
    Eixo.text(0, 0, 1.08, "branco", ha="center", fontsize=7)

    Eixo.set_box_aspect((1, 1, 0.9), zoom=1.2)   # zoom deixa o cone maior no quadro
    Eixo.view_init(elev=28, azim=-60)
    Eixo.set_axis_off()
    return ()

def PixelsNoCone ( Eixo, imgHSV, imgRGB, QtdPontos ):
    # Uma foto tem centenas de milhares de pixels. Desenhar todos deixaria a janela
    # muito lenta, então pegamos só 1 pixel a cada "Passo" linhas e colunas.
    Altura, Largura = imgHSV.shape[:2]
    Passo = max(1, int(np.sqrt(Altura * Largura / QtdPontos)))

    # reshape(-1, 3) transforma a matriz de pixels numa lista: uma linha por pixel
    AmostraHSV = imgHSV[::Passo, ::Passo].reshape(-1, 3)
    AmostraRGB = imgRGB[::Passo, ::Passo].reshape(-1, 3)

    # Convertendo para a escala do cone
    Angulo = np.radians(AmostraHSV[:, 0] * 2.0)   # H do OpenCV (0-179) -> graus (0-358)
    S = AmostraHSV[:, 1] / 255.0                 # 0 a 1
    V = AmostraHSV[:, 2] / 255.0                 # 0 a 1

    # No cone, o raio máximo depende da altura: perto da ponta (escuro) o cone é estreito.
    Raio = S * V
    X = Raio * np.cos(Angulo)
    Y = Raio * np.sin(Angulo)
    Z = V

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
QtdPontos = 5000          # quantos pixels (aproximadamente) aparecem no cone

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
# Transformando para o Padrão HSV
########################################################################
#
imgRGB = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgHSV = cv.cvtColor(imgRGB, cv.COLOR_RGB2HSV)

#
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
# O cv.split separa a imagem HSV em 3 matrizes do tamanho da imagem, uma para cada
# canal: Matiz recebe todos os H, Saturacao todos os S e Valor todos os V.
Matiz, Saturacao, Valor = cv.split(imgHSV)

#
########################################################################
# Apresentação dos Resultados
########################################################################
#
# A figura é dividida numa grade de 2 linhas x 6 colunas:
#   - em cima, a foto ocupa 3 colunas e o cone com os pixels ocupa as outras 3;
#   - embaixo, cada canal ocupa 2 colunas.
Grafico = plt.figure(figsize=(13, 8))
Grade = Grafico.add_gridspec(2, 6, height_ratios=[1.3, 1])

Grafico.add_subplot(Grade[0, 0:3])
plt.imshow(imgRGB)
plt.title("Original")
plt.axis("off")

EixoCone = Grafico.add_subplot(Grade[0, 3:6], projection="3d")
DesenhaContornoCone(EixoCone)
PixelsNoCone(EixoCone, imgHSV, imgRGB, QtdPontos)
EixoCone.set_title("Pixels da imagem no cone HSV (gire com o mouse)", pad=20)

# Cada canal tem 1 número por pixel, por isso é mostrado em tons de cinza.
# O H vai só até 179 no OpenCV; o vmin e o vmax fixam a escala de cada canal.
Grafico.add_subplot(Grade[1, 0:2])
plt.imshow(Matiz, cmap="gray", vmin=0, vmax=179)
plt.title("Canal Matiz (H)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 2:4])
plt.imshow(Saturacao, cmap="gray", vmin=0, vmax=255)
plt.title("Canal Saturação (S)")
plt.axis("off")

Grafico.add_subplot(Grade[1, 4:6])
plt.imshow(Valor, cmap="gray", vmin=0, vmax=255)
plt.title("Canal Valor (V)")
plt.axis("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
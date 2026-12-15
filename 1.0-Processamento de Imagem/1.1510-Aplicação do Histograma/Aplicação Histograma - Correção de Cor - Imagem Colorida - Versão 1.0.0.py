# EQUALIZAÇÃO DE CADA CANAL PELA CDF (distribuição acumulada)
# Fotos escuras, lavadas ou com pouco contraste usam só uma PARTE da faixa de 0 a 255:
# por exemplo, quase todos os pixels entre 60 e 150. A equalização "espalha" esses
# valores para que a imagem use a faixa inteira, o que aumenta o contraste.
#
# A CDF (função de distribuição acumulada) responde, para cada valor v:
#   "que fração dos pixels tem valor MENOR OU IGUAL a v?"
# Exemplo: se a CDF do valor 100 é 0.30, então 30% dos pixels valem 100 ou menos.
# Numa imagem "ideal", com todos os valores usados por igual, a CDF seria uma RETA
# subindo de 0 (no valor 0) até 1 (no valor 255). Essa reta é a CDF "objetivo".
#
# Como o programa faz, para cada canal (R, G e B) separadamente:
#   1) calcula a CDF atual do canal (linha azul no gráfico);
#   2) para cada valor, troca pelo valor que teria a MESMA fração na reta objetivo
#      (linha vermelha). Na prática: novo valor = CDF do valor x 255.
# Exemplo: 30% dos pixels valem 100 ou menos -> o 100 vira 0.30 x 255 = 76.
#          90% dos pixels valem 150 ou menos -> o 150 vira 0.90 x 255 = 229.
# Assim, a faixa de 100 a 150 (estreita) passa a ocupar de 76 a 229 (larga).
# ATENÇÃO: como cada canal é ajustado sozinho, as cores podem mudar um pouco
# (o equilíbrio entre R, G e B muda), além do contraste.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import numpy as np
import matplotlib.pyplot as plt
from skimage.io import imread
from skimage import img_as_ubyte
from skimage.exposure import cumulative_distribution

#
########################################################################
# Funções de Apoio
########################################################################
#
def MostraCdfLinear ( imgRGB, Canal, Nome, Eixo ):
    ValoresCanal = img_as_ubyte(imgRGB[:, :, Canal])
    # Frequencia[i] = fração dos pixels com valor <= Valores[i]
    Frequencia, Valores = cumulative_distribution(ValoresCanal)
    ValoresObjetivo = np.arange(256)                          # 0, 1, 2, ..., 255
    FrequenciaObjetivo = np.linspace(0, 1, len(ValoresObjetivo))   # a reta de 0 a 1
    Eixo.step(Valores, Frequencia, color="b", label="CDF atual")
    Eixo.plot(ValoresObjetivo, FrequenciaObjetivo, color="r", label="CDF objetivo")
    Eixo.legend(fontsize=8)
    Eixo.set_xlim(0, 255)
    Eixo.set_title(f"CDF atual x objetivo - Canal {Nome}", fontweight="bold", fontsize=9)
    return ()

def DistribuicaoLinear ( imgRGB, Canal ):
    ValoresCanal = img_as_ubyte(imgRGB[:, :, Canal])
    Frequencia, Valores = cumulative_distribution(ValoresCanal)
    ValoresObjetivo = np.arange(256)
    FrequenciaObjetivo = np.linspace(0, 1, len(ValoresObjetivo))

    # Para cada fração da CDF atual, acha o valor que tem essa MESMA fração na reta
    # objetivo (o np.interp faz essa "leitura" no gráfico).
    NovosValores = np.interp(Frequencia, FrequenciaObjetivo, ValoresObjetivo)

    # Tabela de troca: posição v da tabela = novo valor para o pixel que valia v.
    # A CDF só traz os valores que aparecem na imagem (de Valores[0] até Valores[-1]),
    # então completamos a tabela inteira de 0 a 255.
    Tabela = np.zeros(256)
    Tabela[Valores] = NovosValores
    Tabela[Valores[-1]:] = NovosValores[-1]
    return Tabela[ValoresCanal].astype(np.uint8)

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Jantar.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

#
########################################################################
# Lendo a Imagem
########################################################################
#
# O imread do scikit-image já lê na ordem R, G, B (não precisa de cvtColor).
# Diferente do OpenCV, ele não devolve None: se não achar o arquivo, dá erro.
try:
   imgJantar = imread(dirCaminhoImagem)
except FileNotFoundError:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

#
########################################################################
# Equalizando Cada Canal
########################################################################
#
CanalVermelho = DistribuicaoLinear(imgJantar, 0)
CanalVerde    = DistribuicaoLinear(imgJantar, 1)
CanalAzul     = DistribuicaoLinear(imgJantar, 2)

# O np.dstack empilha os 3 canais de volta numa imagem colorida (como o cv.merge)
imgEqualizada = np.dstack([CanalVermelho, CanalVerde, CanalAzul])

#
########################################################################
# Apresentação dos Resultados nos Diferentes Canais
########################################################################
#
# À esquerda, a CDF de cada canal; à direita, o canal já corrigido, em tons de cinza
# (claro = valor alto, escuro = valor baixo).
Grafico, Eixos = plt.subplots(3, 2, figsize=(11, 10))

for Linha, (Canal, Nome) in enumerate([(CanalVermelho, "Vermelho"),
                                       (CanalVerde, "Verde"),
                                       (CanalAzul, "Azul")]):
    MostraCdfLinear(imgJantar, Linha, Nome, Eixos[Linha, 0])
    Eixos[Linha, 1].imshow(Canal, cmap="gray", vmin=0, vmax=255)
    Eixos[Linha, 1].set_title(f"Canal {Nome} corrigido", fontweight="bold", fontsize=9)
    Eixos[Linha, 1].axis("off")

plt.tight_layout()
plt.show ()

#
########################################################################
# Apresentação dos Resultados de Ajuste
########################################################################
#
Grafico, Eixos = plt.subplots(1, 2, figsize=(12, 5))

Eixos[0].imshow(imgJantar)
Eixos[0].set_title("Imagem Original", fontweight="bold")
Eixos[0].axis("off")

Eixos[1].imshow(imgEqualizada)
Eixos[1].set_title("Imagem Equalizada", fontweight="bold")
Eixos[1].axis("off")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
# NORMALIZAÇÃO (ESTICAR O CONTRASTE) com cv.normalize
# Uma imagem com pouco contraste usa só uma PARTE da faixa de 0 a 255: por exemplo,
# o pixel mais escuro vale 50 e o mais claro vale 200. A normalização "estica" essa
# faixa para ocupar de 0 a 255, com uma regra de três simples:
#   novo valor = (valor - menor) / (maior - menor) x 255
# Exemplo: menor = 50 e maior = 200.
#   50  -> 0          (o mais escuro vira preto)
#   200 -> 255        (o mais claro vira branco)
#   125 -> (125 - 50) / (200 - 50) x 255 = 127.5   (o meio continua no meio)
#
# Diferença para a EQUALIZAÇÃO (exemplos anteriores):
#   - A normalização é uma régua esticada: o histograma muda de LUGAR e de LARGURA,
#     mas mantém o mesmo FORMATO (os picos continuam picos).
#   - A equalização muda o formato do histograma, para usar todos os valores por igual.
#
# ATENÇÃO: o menor e o maior valor são procurados na imagem INTEIRA, nos 3 canais
# juntos. Se a foto já tiver algum pixel 0 e algum 255 (o que é comum em fotos
# coloridas), a regra de três não muda nada e a imagem fica igual. O print mostra
# o menor e o maior valor, para conferir.
# Os histogramas são desenhados pelo OpenCV: uma linha por canal (B, G, R), do valor
# 0 (esquerda) ao 255 (direita).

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
def HistogramaCurva ( tmpImgBase ):
    # "Folha" branca de 300 de altura por 256 de largura (uma coluna para cada valor)
    CorBranca = (255, 255, 255)
    imgGrafico = np.full((300, 256, 3), CorBranca, dtype=np.uint8)
    Valores = np.arange(256).reshape(256, 1)      # posições x: 0, 1, 2, ..., 255

    # Cor da linha de cada canal (na ordem B, G, R do OpenCV).
    # Para imagem em cinza (1 canal só), a linha é PRETA, para aparecer no fundo branco.
    if len(tmpImgBase.shape) == 2:
        CoresLinha = [(0, 0, 0)]
    else:
        CoresLinha = [(255, 0, 0), (0, 255, 0), (0, 0, 255)]

    for Canal, CorLinha in enumerate(CoresLinha):
        # calcHist conta quantos pixels têm cada valor (256 posições)
        Histograma = cv.calcHist([tmpImgBase], [Canal], None, [256], [0, 256])
        # normalize ajusta as contagens para caber entre 0 e 255 de altura
        cv.normalize(Histograma, Histograma, 0, 255, cv.NORM_MINMAX)
        Alturas = np.int32(np.around(Histograma))
        Pontos = np.int32(np.column_stack((Valores, Alturas)))   # pares (x, altura)
        cv.polylines(imgGrafico, [Pontos], False, CorLinha)

    # No OpenCV, a linha 0 fica EM CIMA. O flipud vira o gráfico de cabeça para
    # baixo, para a altura crescer para cima, como num gráfico normal.
    imgResultado = np.flipud(imgGrafico)
    return (imgResultado)

# 
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Baloes.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem
EscalaPercentual = 0.3          # a imagem é reduzida para 30% do tamanho

# 
########################################################################
# Lendo a Imagem
########################################################################
#
ImagemBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

# 
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if ImagemBase is None:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

# 
########################################################################
# Reduzindo a Imagem Base
########################################################################
#
imgReduzida = cv.resize ( ImagemBase,
                          (0, 0),
                          fx = EscalaPercentual,
                          fy = EscalaPercentual,
                          interpolation = cv.INTER_AREA )

# 
########################################################################
# Normalizando (Esticando o Contraste)
########################################################################
#
print("Menor e maior valor ANTES :", imgReduzida.min(), imgReduzida.max())

# alpha = valor que o MENOR pixel vai ter, beta = valor que o MAIOR pixel vai ter.
# O None diz para o OpenCV criar uma imagem nova para o resultado.
imgNormalizada = cv.normalize ( imgReduzida,
                                None,
                                alpha = 0,
                                beta = 255,
                                norm_type = cv.NORM_MINMAX )

print("Menor e maior valor DEPOIS:", imgNormalizada.min(), imgNormalizada.max())

# 
########################################################################
# Calculando os Histogramas
########################################################################
#
imgHistogramaOriginal = HistogramaCurva (imgReduzida)
imgHistogramaNormalizado = HistogramaCurva (imgNormalizada)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgReduzida = cv.cvtColor(imgReduzida, cv.COLOR_BGR2RGB)
imgHistogramaOriginal = cv.cvtColor(imgHistogramaOriginal, cv.COLOR_BGR2RGB)
imgNormalizada = cv.cvtColor(imgNormalizada, cv.COLOR_BGR2RGB)
imgHistogramaNormalizado = cv.cvtColor(imgHistogramaNormalizado, cv.COLOR_BGR2RGB)

# 
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure(figsize=(11, 8))

Grafico.add_subplot(2, 2, 1)
plt.imshow(imgReduzida)
plt.title("Imagem Original", fontsize=11, weight='bold')
plt.axis("off")

Grafico.add_subplot(2, 2, 2)
plt.imshow(imgHistogramaOriginal)
plt.title("Histograma Original", fontsize=11, weight='bold')
plt.xlabel("Valor do pixel (0 a 255)")
plt.yticks([])

Grafico.add_subplot(2, 2, 3)
plt.imshow(imgNormalizada)
plt.title("Imagem Normalizada", fontsize=11, weight='bold')
plt.axis("off")

Grafico.add_subplot(2, 2, 4)
plt.imshow(imgHistogramaNormalizado)
plt.title("Histograma Normalizado", fontsize=11, weight='bold')
plt.xlabel("Valor do pixel (0 a 255)")
plt.yticks([])

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################
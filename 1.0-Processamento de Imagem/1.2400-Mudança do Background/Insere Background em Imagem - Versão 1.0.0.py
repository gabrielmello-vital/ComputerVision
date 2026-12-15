# TROCANDO O FUNDO DE UMA FOTO (segmentação de pessoas com o MediaPipe)
# É o que os aplicativos de videochamada fazem quando trocam o fundo da sua sala.
#
# Como o programa faz:
#   1) lê a foto da pessoa (frente) e a foto do novo fundo, e deixa as duas do
#      mesmo tamanho;
#   2) usa um modelo de Inteligência Artificial já treinado (o "selfie segmenter"
#      do MediaPipe), que olha a foto e diz, para CADA pixel, a chance de ele ser
#      parte de uma pessoa: um número de 0 (com certeza é fundo) até 1 (com certeza
#      é pessoa). Essa imagem de chances se chama MÁSCARA;
#   3) com um limiar (0.6), a máscara vira Sim/Não: chance maior que 0.6 = pessoa;
#   4) monta o resultado pixel a pixel: onde é pessoa, pega o pixel da foto da
#      frente; onde não é, pega o pixel do novo fundo.
# Exemplo: um pixel do cabelo com chance 0.92 -> é pessoa -> fica o pixel da foto.
#          um pixel da parede com chance 0.05 -> é fundo  -> entra o pixel do fundo.
#          um pixel da borda com chance 0.55 -> fica abaixo de 0.6 -> vira fundo.
# Limiar mais ALTO deixa a pessoa mais "recortada"; mais BAIXO deixa passar um
# pouco do fundo antigo em volta dela.
#
# O modelo é um arquivo (.tflite) que precisa estar na pasta Modelos do repositório.
#
# ------------------------------------------------------------------------
# O QUE MUDOU NA VERSÃO 2.0.0 (em relação à versão anterior)
# ------------------------------------------------------------------------
# - O "mp.solutions" foi REMOVIDO das versões novas do MediaPipe (0.10.30 em
#   diante e 1.x), e a versão antiga não existe para o Python 3.14. Por isso, a
#   segmentação passou a usar a API nova, o "MediaPipe Tasks":
#       antes:  mp.solutions.selfie_segmentation.SelfieSegmentation(model_selection = 1)
#       agora:  vision.ImageSegmenter, com o arquivo selfie_segmenter_landscape.tflite
#               (o model_selection = 1 era justamente o modelo "landscape")
#       antes:  .process(imagem)  e  .segmentation_mask
#       agora:  .segment(mp.Image(...))  e  .confidence_masks[-1].numpy_view()
# - O modelo agora é um arquivo separado, na pasta Modelos. Se ele não estiver lá,
#   o programa avisa em vez de dar erro.
# - Nomes mais claros: o que se chamava imgSegmentada, imgSegmento e imgResultado
#   não eram imagens (eram o módulo, o modelo e o resultado). Agora são
#   Segmentador e Resultado.
# - O tamanho (640 x 480) e o Limiar (0.6) foram para as Definições Gerais.
# - Nova imagem "Máscara", que mostra a chance de cada pixel ser pessoa.
# - As imagens aparecem em DUPLAS, lado a lado na mesma janela (Matplotlib):
#   primeiro a frente e o fundo; depois de fechar essa janela, a máscara e o
#   resultado final.
# - Comentários explicando cada etapa.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions

#
# 
########################################################################
# Funções de Apoio
########################################################################
#
def MostraImagem ( Imagem, Titulo ):
    # Imagem colorida (3 canais): o OpenCV guarda em B, G, R e o Matplotlib espera
    # R, G, B, então converte. Imagem em cinza (1 canal): mostra com cmap "gray".
    if Imagem.ndim == 3:
        plt.imshow ( cv.cvtColor ( Imagem, cv.COLOR_BGR2RGB ) )
    else:
        plt.imshow ( Imagem, cmap = "gray", vmin = 0, vmax = 255 )
    plt.title ( Titulo, fontsize = 11, weight = "bold" )
    plt.axis ( "off" )
    return ()

def MostraEmDupla ( Titulo1, Imagem1, Titulo2, Imagem2 ):
    # Mostra as duas imagens lado a lado, na MESMA janela (1 linha, 2 colunas).
    # O plt.show() faz o programa ESPERAR até a janela ser fechada; só depois
    # disso ele continua e mostra a próxima dupla.
    Grafico = plt.figure ( figsize = (12, 5) )
    Grafico.add_subplot ( 1, 2, 1 )
    MostraImagem ( Imagem1, Titulo1 )
    Grafico.add_subplot ( 1, 2, 2 )
    MostraImagem ( Imagem2, Titulo2 )
    plt.tight_layout ()
    plt.show ()
    return ()

########################################################################
# Definições Gerais
########################################################################
#
NomeImagemFront = "Mulher.jpg"
NomeImagemBackground = "Cena.jpg"
NomeModelo = "selfie_segmenter_landscape.tflite"
dirCaminhoFront = "./Imagens/" + NomeImagemFront
dirCaminhoBackground = "./Imagens/" + NomeImagemBackground
dirCaminhoModelo = "./Modelos/" + NomeModelo
Largura, Altura = 640, 480       # tamanho de trabalho das duas imagens
Limiar = 0.6                     # chance mínima para o pixel ser considerado "pessoa"

#
########################################################################
# Lendo as Imagens
########################################################################
#
imgFrente = cv.imread ( dirCaminhoFront, cv.IMREAD_COLOR)
if imgFrente is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagemFront)
    exit ()

imgFundo = cv.imread ( dirCaminhoBackground, cv.IMREAD_COLOR)
if imgFundo is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagemBackground)
    exit ()

#
########################################################################
# Compatibilizando o Tamanho das Imagens
########################################################################
#
# Para trocar pixel por pixel, as duas imagens precisam ter o MESMO tamanho.
# Atenção: se a foto não tiver a proporção 4 x 3, ela fica um pouco esticada.
imgFrente = cv.resize ( imgFrente, (Largura, Altura) )
imgFundo  = cv.resize ( imgFundo,  (Largura, Altura) )

#
########################################################################
# Apresentando o Resultado Parcial
########################################################################
#
MostraEmDupla ( "Imagem Frente", imgFrente, "Imagem Fundo", imgFundo )

#
########################################################################
# Preparando o Segmentador (o modelo de IA)
########################################################################
#
Opcoes = vision.ImageSegmenterOptions (
             base_options = BaseOptions ( model_asset_path = dirCaminhoModelo ),
             output_confidence_masks = True )     # queremos a máscara de CHANCES (0 a 1)

try:
    Segmentador = vision.ImageSegmenter.create_from_options ( Opcoes )
except FileNotFoundError:
    print( "Não Foi Localizado o Modelo : ", dirCaminhoModelo )
    exit ()

#
########################################################################
# Criando a Máscara
########################################################################
#
# O MediaPipe espera a imagem em R, G, B, no formato de imagem dele (mp.Image)
imgFrenteRGB = cv.cvtColor ( imgFrente, cv.COLOR_BGR2RGB )
imgMediaPipe = mp.Image ( image_format = mp.ImageFormat.SRGB, data = imgFrenteRGB )

Resultado = Segmentador.segment ( imgMediaPipe )
Segmentador.close ()

# O modelo devolve uma máscara por categoria (0 = fundo, 1 = pessoa).
# A última ([-1]) é a da PESSOA. O numpy_view() transforma num array do NumPy.
imgMascara = np.squeeze ( Resultado.confidence_masks[-1].numpy_view() )

#
########################################################################
# Executando a União das Imagens
########################################################################
#
# Máscara de Sim/Não: True onde a chance de ser pessoa passa do limiar
imgMascaraBinaria = imgMascara > Limiar

# A máscara tem 1 número por pixel, e as fotos têm 3 (B, G, R).
# O dstack repete a máscara 3 vezes, uma para cada canal.
imgMascara3d = np.dstack ( (imgMascaraBinaria, imgMascaraBinaria, imgMascaraBinaria) )

# np.where(condição, A, B): onde a condição é True pega de A, senão pega de B
imgResultadoFinal = np.where ( imgMascara3d, imgFrente, imgFundo )

#
########################################################################
# Apresentando o Resultado Final
########################################################################
#
# A máscara é mostrada em cinza: branco = pessoa com certeza, preto = fundo
imgMascaraCinza = ( imgMascara * 255 ).astype ( np.uint8 )
MostraEmDupla ( "Máscara (chance de ser pessoa)", imgMascaraCinza,
                "Resultado Final", imgResultadoFinal )

########################################################################
# FIM DO PROGRAMA
########################################################################
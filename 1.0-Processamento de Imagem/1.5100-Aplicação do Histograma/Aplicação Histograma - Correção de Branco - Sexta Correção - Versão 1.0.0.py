# BALANÇO DE BRANCO POR UMA REGIÃO DE REFERÊNCIA
# Nos outros métodos, o programa "adivinha" qual parte da foto deveria ser branca
# (o pixel mais claro, o percentil, a média). Aqui, quem escolhe é a PESSOA: marcamos
# um retângulo numa região que sabemos que é BRANCA de verdade (um guardanapo, um prato,
# uma parede branca).
#   1) recorta essa região da imagem;
#   2) acha o MAIOR valor de cada canal (R, G, B) DENTRO da região;
#   3) divide a imagem inteira por esses 3 valores e trava o resultado entre 0 e 1.
# Assim, a região escolhida vira branca, e o resto da foto é corrigido junto.
# Exemplo: o guardanapo saiu amarelado, com maiores valores (230, 210, 150).
#   Um pixel (115, 105, 75) da foto vira (0.5, 0.5, 0.5) = cinza neutro.
# O retângulo vermelho na imagem original mostra a região usada.
# Este exemplo faz a MESMA coisa que o anterior, mas com OUTRA região da foto.
# Compare os dois resultados: a cor final depende de qual região foi escolhida.
# Se a região escolhida não for branca de verdade (ou tiver um reflexo estourado),
# a foto inteira fica com as cores erradas.
# Dica: na janela do Matplotlib, passando o mouse sobre a imagem, aparecem as
# coordenadas x (coluna) e y (linha). Use isso para escolher outra região.

#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import numpy as np
import matplotlib.pyplot as plt
import cv2 as cv
from matplotlib.patches import Rectangle

#
########################################################################
# Funções de Apoio
########################################################################
#
def BalanceandoBrancoRegiao ( imgRGB, Linha, Coluna, Altura, Largura ):
    # Recorta a região: as linhas vão de Linha até Linha+Altura,
    # e as colunas vão de Coluna até Coluna+Largura
    imgRegiao = imgRGB[Linha:Linha + Altura, Coluna:Coluna + Largura]

    # Se a região cair fora da imagem, o recorte fica vazio
    if imgRegiao.size == 0:
        print("A região está fora da imagem. Tamanho da imagem:", imgRGB.shape[:2])
        return ()

    MaximoRegiao = imgRegiao.max(axis=(0, 1))      # três números: maior R, G e B da região
    print("Maior valor de cada canal na região (R, G, B):", MaximoRegiao)

    # Divide a imagem INTEIRA pelos valores da região; o clip trava entre 0 e 1
    imgBalanceada = (imgRGB * 1.0 / MaximoRegiao).clip(0, 1)

    Grafico, Eixos = plt.subplots(1, 2, figsize=(12, 5))

    Eixos[0].imshow(imgRGB)
    # O Rectangle recebe (x, y) do canto de cima à esquerda, depois a largura e a altura.
    # Atenção: x é a COLUNA e y é a LINHA (ordem contrária à do NumPy).
    Eixos[0].add_patch(Rectangle((Coluna, Linha), Largura, Altura,
                                 linewidth=3, edgecolor='r', facecolor='none'))
    Eixos[0].set_title("Imagem Original (região em vermelho)", fontsize=11, weight='bold')

    Eixos[1].imshow(imgBalanceada)
    Eixos[1].set_title("Balanceada pela Região", fontsize=11, weight='bold')

    plt.tight_layout()
    plt.show ()
    return ()

#
########################################################################
# Definições Gerais
########################################################################
#
NomeImagem = "Jantar.jpg"
dirCaminhoImagem = "./Imagens/" + NomeImagem

# Região que deve ser branca: canto de cima à esquerda (linha, coluna) e tamanho
RegiaoLinha   = 600
RegiaoColuna  = 1200
RegiaoAltura  = 150
RegiaoLargura = 150

#
########################################################################
# Lendo a Imagem
########################################################################
#
imgBase = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)

#
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if imgBase is None:
   print( "Não Foi Localizada a Imagem : ", NomeImagem)
   exit ()

#
########################################################################
# Convertendo para Matplotlib
########################################################################
#
imgJantar = cv.cvtColor ( imgBase, cv.COLOR_BGR2RGB )

#
########################################################################
# Acertando o Branco por uma Região de Referência
########################################################################
#
BalanceandoBrancoRegiao(imgJantar, RegiaoLinha, RegiaoColuna, RegiaoAltura, RegiaoLargura)

########################################################################
# FIM DO PROGRAMA
########################################################################
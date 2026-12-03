# O RGB guarda cada cor como 3 números, de 0 a 255, que dizem QUANTO de cada luz existe
# no pixel, como 3 lâmpadas misturadas: R (vermelho), G (verde) e B (azul).
# 0 quer dizer "lâmpada apagada" e 255 quer dizer "lâmpada no máximo".
#
# Neste exemplo, o cv.split separa a imagem em 3 matrizes, uma por canal.
# ATENÇÃO: o OpenCV guarda na ordem B, G, R, então a primeira matriz é a do AZUL.
# Cada matriz tem só 1 número por pixel, por isso cada canal é mostrado em TONS DE
# CINZA: claro = aquela lâmpada está forte no pixel, escuro = está fraca ou apagada.
# Exemplo com o lápis amarelo (vermelho + verde, sem azul):
#   Canal Vermelho -> claro    Canal Verde -> claro    Canal Azul -> escuro

# 
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################
#
import cv2 as cv
import matplotlib.pyplot as plt

# 
########################################################################
# Definições Gerais
########################################################################
#

NomeImagem = "Lapis.jpg"
NomeDiagrama = "DiagramaRGB.png"
dirAula = "1.0-Processamento de Imagem/1.800-Decompondo Imagem em Canais"
dirCaminhoImagem = f"./Imagens/{NomeImagem}"
dirCaminhoDiagrama = f"./Imagens/{NomeDiagrama}"

# 
########################################################################
# Lendo a Imagem
########################################################################
#
ImagemColorida = cv.imread ( dirCaminhoImagem, cv.IMREAD_COLOR)
ImgDiagrama = cv.imread ( dirCaminhoDiagrama, cv.IMREAD_COLOR)

# 
########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
#
if ImagemColorida is None:
    print( "Não Foi Localizada a Imagem : ", NomeImagem)
    exit ()

if ImgDiagrama is None:
    print( "Não Foi Localizada a Imagem : ", NomeDiagrama)
    exit ()

# 
########################################################################
# Decompondo a Imagem nos Diferentes Canais
########################################################################
#
Azul, Verde, Vermelho = cv.split(ImagemColorida)

# 
########################################################################
# Convertendo para Matplotlib
########################################################################
#
ImagemColorida = cv.cvtColor(ImagemColorida, cv.COLOR_BGR2RGB)
imgAzul = cv.cvtColor(Azul, cv.COLOR_BGR2RGB)
imgVerde = cv.cvtColor(Verde, cv.COLOR_BGR2RGB)
imgVermelho = cv.cvtColor(Vermelho, cv.COLOR_BGR2RGB)
ImgDiagrama = cv.cvtColor(ImgDiagrama,cv.COLOR_BGR2RGB)

# 
########################################################################
# Apresentação dos Resultados
########################################################################
#
Grafico = plt.figure()

Grafico.add_subplot(2,3,1)
plt.imshow(ImagemColorida )
plt.title("Original")

Grafico.add_subplot(2,3,2)
plt.imshow(ImgDiagrama )
plt.axis ( "off")
plt.title("Diagrama RGB")

Grafico.add_subplot(2,3,4)
plt.imshow(imgAzul )
plt.title("Canal Azul")

Grafico.add_subplot(2,3,5)
plt.imshow(imgVerde )
plt.title("Canal Verde")

Grafico.add_subplot(2,3,6)
plt.imshow(imgVermelho )
plt.title("Canal Vermelho")

plt.tight_layout()
plt.show ()

########################################################################
# FIM DO PROGRAMA
########################################################################


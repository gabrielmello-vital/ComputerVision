""" Para esta lista, crie sua própria pasta e siga os mesmos procedimentos descritos no Aviso.txt (pasta 0020),
ou crie uma pasta dentro de cada módulo e faça ali os seus arquivos para responder aos exercícios.

Antes de começar, instale as bibliotecas como explicado no COMO_RODAR.txt (pasta 0021).

Lembre: rode os programas sempre a partir da pasta ComputerVision (por causa do caminho ./Imagens/).

###############################################################################

Exercício 1 — Lendo outra imagem
Na aula, a imagem lida foi o Girassol.png. Agora escolha outra imagem da pasta Imagens
(por exemplo, Farol.jpg ou Bicicleta.jpg) e mostre na janela do OpenCV.

import cv2 as cv

NomeImagem = "Girassol.png"   # TODO 1: troque pelo nome de outra imagem da pasta Imagens
NomeJanela = "Minha Imagem"

imgBase = cv.imread("./Imagens/" + NomeImagem, cv.IMREAD_COLOR)

if imgBase is None:
   print("Não Foi Localizada a Imagem : ", NomeImagem)
   exit()

# TODO 2: imprima o tamanho da imagem (altura, largura e número de canais)

cv.imshow(NomeJanela, imgBase)
cv.waitKey(0)
cv.destroyAllWindows()

Dica: imgBase.shape devolve (altura, largura, canais). Lembre que, para fechar a janela,
é preciso apertar uma tecla com ela selecionada. """
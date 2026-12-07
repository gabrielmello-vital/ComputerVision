#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: python -m pip install opencv-python

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################
# QRCode.png é a imagem criada pelo programa "Criando QRCode".
NomeImagem = "QRCode.png"
dirCaminhoImagem = "./Imagens/" + NomeImagem

########################################################################
# Lendo a Imagem
########################################################################

imgQRCode = cv.imread(dirCaminhoImagem, cv.IMREAD_COLOR)

########################################################################
# Checando se a Imagem Foi Lida com Sucesso
########################################################################
if imgQRCode is None:
   print("Não Foi Localizada a Imagem : ", dirCaminhoImagem)
   exit()

########################################################################
# Detectando e Decodificando o QRCode
########################################################################
# O QRCodeDetector é a "câmera de ler QR Code" do OpenCV.
# detectAndDecode faz duas coisas e devolve três resultados:
#   qrDados : o texto guardado no QR Code ("" se não conseguiu ler)
#   qrBox   : os 4 cantos do QR Code na imagem (None se não achou)
#   _       : uma cópia "endireitada" do QR Code (não usada aqui)
qrCodeDetector = cv.QRCodeDetector()
qrDados, qrBox, _ = qrCodeDetector.detectAndDecode(imgQRCode)

########################################################################
# Mostrando o Resultado
########################################################################
# São 3 situações possíveis:
#   1) achou os cantos E leu o texto            -> deu tudo certo
#   2) achou os cantos, mas NÃO leu o texto     -> QR Code danificado ou borrado
#   3) não achou os cantos                      -> não tem QR Code na imagem
if qrDados:
    print("Dados Decodificados : ", qrDados)
elif qrBox is not None:
    print("QR Code encontrado, mas não foi possível ler os dados")
else:
    print("Não foi detectado nenhum QR Code na imagem")

# Se achou os cantos, desenha um contorno verde em volta do QR Code.
# qrBox vem com números decimais; o polylines precisa de números inteiros.
# (0, 255, 0) é verde em B, G, R e 3 é a espessura da linha em pixels.
if qrBox is not None:
    Cantos = qrBox.astype(np.int32)
    cv.polylines(imgQRCode, Cantos, isClosed=True, color=(0, 255, 0), thickness=3)

########################################################################
# Apresentando a Imagem
########################################################################

cv.imshow("QRCode Capturado", imgQRCode)
cv.waitKey(0)
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
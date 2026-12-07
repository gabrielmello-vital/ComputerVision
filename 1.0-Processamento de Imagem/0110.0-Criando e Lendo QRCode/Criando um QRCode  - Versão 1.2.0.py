#
########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

# Para rodar: python -m pip install "qrcode[pil]"
# (o [pil] instala junto o Pillow, que o qrcode usa para criar a imagem)

import qrcode

########################################################################
# Definições Gerais
########################################################################
NomeImagem = "QRCode.png"
dirCaminhoOutput = "./Imagens/" + NomeImagem

qrData = "https://opencv.org"   # o texto que vai ficar guardado dentro do QR Code  # o texto que vai ficar guardado dentro do QR Code

########################################################################
# Gerando o QRCode
########################################################################
# qrcode.make transforma o texto num desenho de quadradinhos pretos e
# brancos. Cada quadradinho é um "bit" (preto = 1, branco = 0), e os três
# quadrados grandes nos cantos servem para a câmera achar e alinhar o código.
imgQRCode = qrcode.make(qrData)

########################################################################
# Salvando a Imagem do QRCode
########################################################################
# O formato é escolhido pela extensão do nome do arquivo (.png).
# Se a pasta Imagens não for encontrada (programa rodado fora da pasta
# ComputerVision), o save dá FileNotFoundError; aqui mostramos um aviso claro.
try:
    imgQRCode.save(dirCaminhoOutput)
except FileNotFoundError:
    print("Não Foi Localizada a Pasta : ./Imagens/ (rode a partir da pasta ComputerVision)")
    exit()

print("QR Code salvo em:", dirCaminhoOutput)

########################################################################
# FIM DO PROGRAMA
########################################################################
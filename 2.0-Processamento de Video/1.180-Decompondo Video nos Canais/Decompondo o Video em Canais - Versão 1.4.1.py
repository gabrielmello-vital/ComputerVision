# DECOMPONDO UM VÍDEO EM CANAIS (AZUL, VERDE E VERMELHO)
# O que este programa faz:
#   Separa um vídeo colorido nas três cores que formam ele (azul, verde e
#   vermelho) e salva um vídeo para cada cor, na pasta Videos:
#   EscritorioAzul.mp4, EscritorioVerde.mp4 e EscritorioVermelho.mp4.
#   Enquanto salva, mostra o original e os três canais juntos numa janela.
#   Se você apertar a tecla esc ou clicar no X antes do fim, os vídeos salvos ficam cortados.
#
# O que é um canal:
#   Cada pixel de um vídeo colorido são três números, de 0 a 255: quanto tem de
#   azul, de verde e de vermelho. Um canal é a imagem feita com só UM desses
#   números.
#
# Por que os canais aparecem em cinza, e não coloridos:
#   Cada canal tem um número só por pixel, e um número só não forma cor. Ele
#   mostra a QUANTIDADE daquela cor: claro = tem muito, escuro = tem pouco.
#     Ex.: o quadro branco aparece claro nos três canais, porque o branco tem
#          muito das três cores. Já a blusa vinho da moça é escura nos três,
#          mas um pouco mais clara no canal vermelho
#
# Próximo passo:
#   O módulo "Juntando os Canais para Compor um Video" usa os três vídeos
#   salvos aqui para montar o vídeo colorido de novo.
#
# Como rodar:
#   Rode a partir da pasta principal do repositório (ComputerVision), porque
#   o caminho "./Videos/" é procurado a partir da pasta aberta no terminal.

########################################################################
# Importação das Bibliotecas Necessárias
########################################################################

import cv2 as cv
import numpy as np

########################################################################
# Definições Gerais
########################################################################

NomeJanela = "Canais do Video"
NomeVideo = "EscritorioComposto.mp4"
CaminhoVideo = "./Videos/"

# Tamanho dos vídeos salvos, em pixels: (largura, altura)
Tamanho = (400, 250)

# Codec é o jeito de compactar o vídeo, para o arquivo não ficar enorme.
# O 'mp4v' é um dos que funcionam com arquivos .mp4.
Codec = cv.VideoWriter_fourcc('m', 'p', '4', 'v')

########################################################################
# Checando se o Vídeo Está Disponível
########################################################################

# Isto vem ANTES de criar os arquivos de saída de propósito: criar um arquivo
# apaga o que já existia com o mesmo nome. Assim, se o vídeo não for
# encontrado, os arquivos antigos continuam inteiros.
Video = cv.VideoCapture(CaminhoVideo + NomeVideo)
if not Video.isOpened():
    print ("Não Foi Localizado o Vídeo : ", CaminhoVideo + NomeVideo)
    exit()

# FPS (frames por segundo) é quantas imagens aparecem em cada segundo. Os
# vídeos salvos usam o mesmo FPS do original, para terem a mesma duração.
FramePorSegundo = Video.get(cv.CAP_PROP_FPS)

########################################################################
# Criando os Arquivos de Vídeo
########################################################################

# O cv.VideoWriter cria um arquivo de vídeo vazio, onde vamos gravar os frames.
# Ele recebe: nome do arquivo, codec, FPS e tamanho.
# Atenção: o frame gravado precisa ter EXATAMENTE esse tamanho. Se for
# diferente, ele não é gravado, e o programa não avisa.
VideoAzul     = cv.VideoWriter(CaminhoVideo + "EscritorioAzul.mp4", Codec, FramePorSegundo, Tamanho)
VideoVerde    = cv.VideoWriter(CaminhoVideo + "EscritorioVerde.mp4", Codec, FramePorSegundo, Tamanho)
VideoVermelho = cv.VideoWriter(CaminhoVideo + "EscritorioVermelho.mp4", Codec, FramePorSegundo, Tamanho)

########################################################################
# Separando, Salvando e Apresentando os Canais
########################################################################

# Conta os frames gravados
iFrame = 0

while (Video.isOpened()):

    # O Video.read() lê o PRÓXIMO frame e devolve duas coisas:
    #   Status     -> True se conseguiu ler, False se não há mais frames
    #   VideoFrame -> a imagem lida (uma matriz de pixels)
    Status, VideoFrame = Video.read()

    if Status == True:
        # Deixa o frame no tamanho dos vídeos que vamos salvar
        VideoFrame = cv.resize(VideoFrame, Tamanho, interpolation=cv.INTER_AREA)

        # O cv.split separa os três canais. A ordem é BGR: azul (Blue), verde
        # (Green) e vermelho (Red).
        #   Ex.: o pixel (10, 50, 200) vira 10 no Azul, 50 no Verde e 200 no
        #        Vermelho
        Azul, Verde, Vermelho = cv.split(VideoFrame)

        # O arquivo de vídeo espera três números por pixel, e cada canal tem um
        # só. O GRAY2BGR repete o mesmo número três vezes.
        #   Ex.: 200 vira (200, 200, 200), que é um cinza claro
        imgAzul     = cv.cvtColor(Azul, cv.COLOR_GRAY2BGR)
        imgVerde    = cv.cvtColor(Verde, cv.COLOR_GRAY2BGR)
        imgVermelho = cv.cvtColor(Vermelho, cv.COLOR_GRAY2BGR)

        # Grava o frame no fim de cada arquivo
        VideoAzul.write(imgAzul)
        VideoVerde.write(imgVerde)
        VideoVermelho.write(imgVermelho)
        iFrame = iFrame + 1

        # Escreve o nome em cada imagem. Isto vem DEPOIS de gravar, para o
        # texto aparecer só na janela, e não nos vídeos salvos.
        #   (10, 25)      -> onde o texto começa: (coluna, linha)
        #   0.7           -> tamanho da letra
        #   (0, 255, 255) -> cor, em BGR: amarelo
        #   2             -> grossura da letra
        cv.putText(VideoFrame, "Original", (10, 25), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv.putText(imgAzul, "Canal Azul", (10, 25), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv.putText(imgVerde, "Canal Verde", (10, 25), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv.putText(imgVermelho, "Canal Vermelho", (10, 25), cv.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

        # Junta as quatro imagens numa só, para caber numa janela
        #   np.hstack -> coloca uma do lado da outra
        #   np.vstack -> coloca uma embaixo da outra
        LinhaDeCima  = np.hstack((VideoFrame, imgAzul))
        LinhaDeBaixo = np.hstack((imgVerde, imgVermelho))
        cv.imshow(NomeJanela, np.vstack((LinhaDeCima, LinhaDeBaixo)))

        # O waitKey espera um pouquinho e diz qual tecla foi apertada.
        # Sem ele, a janela não chega a mostrar a imagem.
        # 27 é o número que representa a tecla ESC no computador, e o & 0xFF
        # aproveita só a parte do resultado que guarda a tecla.
        if cv.waitKey(int(1000 / FramePorSegundo)) & 0xFF == 27:
            break

        # Confere se a janela ainda está aberta, para o X também funcionar. Sem
        # isso, o imshow abriria a janela de novo na volta seguinte.
        #   - No Windows, com a janela fechada, o resultado é menor que 1
        #   - No Linux, o OpenCV pode dar um erro, e por isso o try/except
        try:
            JanelaAberta = cv.getWindowProperty(NomeJanela, cv.WND_PROP_VISIBLE) >= 1
        except cv.error:
            JanelaAberta = False

        if JanelaAberta == False:
            break

    else:
        # Não há mais frames: o vídeo acabou
        break

print ("Frames Gravados em Cada Vídeo : ", iFrame)

########################################################################
# Fechando os Vídeos e a Janela
########################################################################

# Fechar os vídeos salvos é obrigatório: é o release() que termina o arquivo.
# Sem ele, o vídeo pode não abrir depois.
VideoAzul.release()
VideoVerde.release()
VideoVermelho.release()
Video.release()
cv.destroyAllWindows()

########################################################################
# FIM DO PROGRAMA
########################################################################
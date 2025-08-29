import turtle
import random

# Define a lista de palavras e escolhe uma palavra aleatoriamente
palavras = ["abacaxi", "banana", "caju", "laranja", "manga", "melancia", "morango", "uva"]
palavra = random.choice(palavras)

# Cria a janela e define as configurações da caneta
janela = turtle.Screen()
caneta = turtle.Turtle()
caneta.speed(0)
caneta.penup()
caneta.setpos(-150, 0)

# Define as variáveis de controle do jogo
vidas = 6
letras_certas = set()
letras_erradas = set()

# Desenha a forca
caneta.pendown()
caneta.right(90)
caneta.forward(200)
caneta.left(90)
caneta.forward(100)
caneta.left(90)
caneta.forward(50)

def desenhar_boneco():
    if vidas == 5:
        # Desenha a cabeça
        caneta.right(90)
        caneta.circle(25)
    elif vidas == 4:
        # Desenha o tronco
        caneta.left(90)
        caneta.forward(75)
    elif vidas == 3:
        # Desenha o braço esquerdo
        caneta.backward(30)
        caneta.right(45)
        caneta.forward(30)
    elif vidas == 2:
        # Desenha o braço direito
        caneta.backward(30)
        caneta.left(90)
        caneta.forward(30)
    elif vidas == 1:
        # Desenha a perna esquerda
        caneta.backward(30)
        caneta.right(45)
        caneta.forward(50)
    else:
        # Desenha a perna direita e a mensagem de derrota
        caneta.backward(50)
        caneta.left(90)
        caneta.forward(30)
        caneta.write("Você perdeu!", align="center", font=("Arial", 16, "normal"))

# Define a função para atualizar o desenho da forca
def atualizar_boneco():
    caneta.clear()
    desenhar_boneco()
    # Desenha as letras acertadas
    for i, letra in enumerate(palavra):
        if letra in letras_certas:
            caneta.penup()
            caneta.setpos(-150 + i * 30, -100)
            caneta.write(letra, align="center", font=("Arial", 16, "normal"))

# Define a função para verificar a letra escolhida pelo jogador
def verificar_letra(letra):
    global vidas
    if letra in palavra:
        letras_certas.add(letra)
    else:
        letras_erradas.add(letra)
        vidas -= 1

# Inicializa o jogo
atualizar_boneco()
while vidas > 0:
    letra = janela.textinput("Jogo da Forca", "Digite uma letra: ")
    if letra in letras_certas or letra in letras_erradas:
        continue
    verificar_letra(letra)
    atualizar_boneco()
    if letras_certas == set(palavra):
        caneta.penup()
        caneta.setpos(0, 50)
        caneta.write("Você ganhou!", align="center", font=("Arial", 16, "normal"))
        break
      
janela.mainloop()
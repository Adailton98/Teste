python
import random
numero_secreto = random.randint(1, 100)
tentativas = 0
print("Bem-vindo ao jogo de adivinhação!")
while True:
    chute = int(input("Chute um número entre 1 e 100: "))
    tentativas += 1
    if chute == numero_secreto:
        print(f"Parabéns! Você acertou em {tentativas} tentativas.")
        break
    elif chute < numero_secreto:
        print("O número secreto é maior!")
    else:
        print("O número secreto é menor!")

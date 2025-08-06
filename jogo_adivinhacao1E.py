#########################################

print("Davi Carlos Bertoldo")
print("prova de introdução a programção")

#########################################

import random

import os

erros = 0
sorteado=random.randrange(0, 10)
jogador=int(input("digite seu numero:  "))
while(sorteado!=jogador):
    os.system('cls')
    if(sorteado>jogador):
        print("erro, o numero é maior")
    elif(sorteado<jogador):
        print("erro, o numero é menor")
    erros+=1
    jogador=int(input("digite seu numero"))
    print("Número" + str(jogador) + " , você acertou em: " + str(erros+1) + "  tentativas")
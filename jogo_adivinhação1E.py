print("Matheus Valera Poli")
import random

import os

erros=0
sorteado=random.randrange(0, 10)
jogador=int(input("digite seu numero!:   "))
while(sorteado!=jogador):
    os.system('cls')
    if(sorteado>jogador):
        print("ERRO! o numero é maior")
    elif(sorteado<jogador):
        print("ERRO! o numero é menor")
    erros+=1
    jogador=int(input("digite seu numero:   "))
print("Número" + str(jogador) +  ", você acortou em: " + str(erros+1) + "Tentativas")
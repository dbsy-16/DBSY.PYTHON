#importou funções especificas no pithon pra usar aqui no codigo

import random 
import time

#for: looping para interação limitada, no caso quando sei quantas
#vezes eu quero repetir o looping.


#criação de função, definindo. 
#o parenteses na função serve para quando vc quer usar alguma coisa,
#valor que está fora dessa função.

#hiperação: repetição


def fase1_treino():
    print("\nFase 1: TREINO")
    pontos_experiencia = 0
#range é a quantidade de reptição, aqui no caso são 5.
    for sessao in range(1,6):
        pontos_obtidos = random.randint(6,20)
        pontos_experiencia = pontos_experiencia + pontos_obtidos
        print(f"Sessão {sessao}: Seu pokemon ganhou {pontos_obtidos} pontos")
        time.sleep(0.3)
    #intervalo entre cada ação

    print(f"\nTotal de treino: {pontos_experiencia} pontos.")
    return pontos_experiencia

def fase2_lider_ginasio(pontos_experiencia):
    print("\nFASE 2: LÍDER DE GINÁSIO")

    lider_hp = 100
    pokemon_hp = 70
    turno = 1

    bonus_ataque = pontos_experiencia/20

    print(f"O Pokemón do líder do ginásio aparece com {lider_hp} pontos de vida!")
    print(f"Seu bônus de ataque é: {bonus_ataque}\n")
#LOOPING WHILE CONDICIONAL, LÊ PRIMEIRO E DEPOIS EXECUTA:
    while lider_hp > 0 and pokemon_hp > 0:
        print(f"Turno: {turno}")

        #ataque do seu pokemon
        dano_jogador = random.randint(8,15) + bonus_ataque
        lider_hp = lider_hp - dano_jogador
        lider_hp = max(lider_hp, 0)
        print(f"Seu Pokemón atacou, causando {dano_jogador} de dano!")
        print(f"HP atual do Líder: {lider_hp}")

        if lider_hp <= 0:
            print("\nO pokemon do líder foi derrotado! Você venceu o desafio!")
            break
        #ataque do líder do ginásio
        dano_lider = random.randint(10,15)
        pokemon_hp = pokemon_hp - dano_lider
        pokemon_hp = max(pokemon_hp, 0)
        print(f"Seu Pokemón sofreu dano, causando {dano_lider} de dano!")
        print(f"HP atual do seu Pokemon: {pokemon_hp}")

        if pokemon_hp <= 0:
            print("\nO seu pokemon foi derrotado! Você perdeu o desafio!")
            
        turno = turno + 1 
        time.sleep(0.3)
    
    return pokemon_hp > 0

#diferença: EXECUTO O LOOPING, DEPOIS VEJO A CONDIÇÃO PARA SABER SE REPETE.

def fase3_reiniciar_desafio():
    while True:
        print("INÍCIO DO DESAFIO: GINÁSIO POKEMÓN")

        pontos_experiencia = fase1_treino()
        venceu = fase2_lider_ginasio(pontos_experiencia)

        print("\nFIM DO DESAFIO")

        if venceu:
            print("Parabéns, você conquistou insígnia do Ginásio!")
        else:
            print("Seu pokemón foi derrotado. Tente novamente!")

        resposta = input("\nDeseja reiniciar o desafio? (s/n):  ").strip().lower()
        if resposta != "s":
            print("\nObrigada por jogar!")
            break

#isso diz por qual função o computador deve começar a ler, no caso a função main.
if __name__ == "__main__":
    fase3_reiniciar_desafio()
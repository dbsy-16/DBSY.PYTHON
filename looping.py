import random 
import time
#import é uma opção do python pr trazer pacotes de ações especificos para o codigo.
#random é para quando queremos que o computador escolha numeros aleatorios.
#time é para quando queremos que o computador espere um tempo especifico para executar uma ação.
def fase1_caca_tesouro():
    print("\nFASE1: caça ao tesouro")
    moedas = 0
#looping for é para repetir uma coisa em especifico para a quantidade que você quiser.
    for escavar in range(1, 6):
        moedas_encontradas = random.randint(5, 20)
        moedas = moedas + moedas_encontradas
        print(f"Escavação {escavar}: você encontrou {moedas_encontradas} moedas.")
        time.sleep(0.3)
    
    print(f"\nTotal encontrado: {moedas} moedas de ouro.")
    return moedas
#a professora ama piratas do caribe;)
def fase2_kraken(moedas):
    print(f"\nFASE2: KRAKEN")
    kraken_hp = 100
    navio_hp = 60
    turno = 1

    bonus_canhao = moedas/2

    print(f"O Kraken emergiu das profundezas com {kraken_hp} pontos de vida !")
    print(f"Seu bonus de canhão é de {bonus_canhao} .\n")
#aqui diz que enquanto os coiso tiver vida a batalha continua, praticamente deu uma condição pro looping
    while kraken_hp > 0 and navio_hp > 0:
        print(f"Turno {turno}:")

        #ataque do navio
        dano_navio = random.randint(8,15) + bonus_canhao
        kraken_hp = kraken_hp - dano_navio
        kraken_hp = max(kraken_hp, 0)
        print(f"HP atual do kraken: {kraken_hp}")

        if kraken_hp <= 0:
            print("\nO Kraken foi derrotado!")
            break 
            #break para o looping while

        #ataque do kraken
        dano_kraken = random.randint(5, 12) 
        navio_hp = navio_hp - dano_kraken
        navio_hp = max(navio_hp, 0)
        print(f"O Kraken golpeia  navio causando {dano_kraken} de dano.")
        print(f"HP atual do navio: {navio_hp}")

        if navio_hp <= 0:
            print("\nSeu navio afundou. O Kraken venceu...")

        turno = turno + 1
        time.sleep(0.3)

    return navio_hp > 0

def fase3_reboot_viagem():
    while True: #o while so vai considerar o if quando fazer todas essas ações primeiro, diferente do while que primeiro considera.
        print("\nINÍCIO DA VAIGEM")

        moedas = fase1_caca_tesouro()
        venceu = fase2_kraken(moedas)

        print("\nFIM DA VIAGEM")

        if venceu:
            print("Parabéns! Você derrotou o kraken e garantiu seu tesouro!")
        else:
            print("Seu navio afundou. Tente novamente")

        resposta = input("\nDeseja reiniciar a viagem? (s/n): ").lower()
        if resposta != 's':
            print("Obrigado por jogar! Até a próxima!")
            break

if __name__ == "__main__":
    fase3_reboot_viagem()

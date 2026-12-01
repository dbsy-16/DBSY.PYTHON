# JOGO DE INVESTIGAÇÃO CRIMINAL

print(= * 20)
print("Bem-vindo ao Impérito Final!")
investigador = input("Digite o seu nome: ").strip().title()
print(f"\nBem-vindo, investigador {investigador.upper()}!")

try:
    opcao = int(input("Digite 1 para iniciar o jogo ou 2 para ver as regras: "))
except ValueError:
    opcao = 0


def iniciar_jogo():
    print("Jogo iniciado. Investigue o crime e descubra o culpado.")


def mostrar_regras():
    print(
        "Regras do jogo: Você deve investigar o crime e descobrir o culpado, "
        "interrogando suspeitos, coletando pistas e analisando evidências."
    )


# MENU INICIAL
if opcao == 1:
    iniciar_jogo()
elif opcao == 2:
    mostrar_regras()
    iniciar_jogo()
else:
    print("Opção inválida! Encerrando o jogo.")
    opcao = 0

# ESTRUTURAS DE DADOS (VETORES E MATRIZES)
casos = [
    [
        "Roubo",
        "O famoso quadro Mona Lisa foi roubado do Museu do Louvre no centro de Paris.",
        "Vincenzo Peruggia",
        ["Pegadas de tinta branca", "Uniforme no armário", "Passagem para a Itália"],
    ],
    [
        "Assassinato",
        "Em São Paulo, uma mala cai no Porto de Santos revelando um corpo.",
        "Giuseppe Pistone",
        ["Etiqueta com iniciais G.P.", "Recibo de cordas", "Homem de chapéu no cais"],
    ],
    [
        "Sequestro",
        "Em São Paulo, a jovem Eloá Pimentel foi feita de refém por 100 horas.",
        "Lindemberg Alves",
        ["Carta de ameaça", "Relato de discussão", "Arma registrada"],
    ],
]

# MATRIZ DE SUSPEITOS
suspeitos = [
    ["Vincenzo Peruggia", "Pablo Picasso", "Guillaume Apollinaire"],
    ["Giuseppe Pistone", "Carlos Alberto", "Marcos Rocha"],
    ["Lindemberg Alves", "Nayara Silva", "Victor Campos"],
]

# MATRIZ DE DEPOIMENTOS (alinhada com a matriz de suspeitos)
depoimentos = [
    [
        "Estava reformando salas perto do museu e disse que só queria devolver a obra à Itália.",
        "Afirma que passou o dia no ateliê discutindo arte com amigos.",
        "Diz que estava em casa escrevendo poemas e não entrou no Louvre.",
    ],
    [
        "Alega que não esteve no cais naquele horário e desconhece a mala.",
        "Diz que comprou cordas para o barco, mas perdeu o recibo.",
        "Afirma que estava em outro terminal portuário esperando carga.",
    ],
    [
        "Admite discussão no apartamento, mas nega ter planejado o ocorrido.",
        "Relata os momentos de tensão e diz que tentou ajudar a negociar.",
        "Diz que a arma estava guardada e não sabe como foi parar lá.",
    ],
]

# VETOR PARA GUARDAR AS PISTAS
pistas_coletadas = []

# MATCH CASE - MENU DE INVESTIGAÇÃO
if opcao != 0:
    print("\n=== CASOS MISTERIOSOS ===")
    print("\nEscolha qual caso você deseja investigar:")
    print("1 - Roubo")
    print("2 - Assassinato")
    print("3 - Sequestro")

    try:
        escolha = int(input("\nEscolha um caso: "))
    except ValueError:
        escolha = 0

    match escolha:
        case 1:
            crime = casos[0][0]
            culpado = casos[0][2]
            pistas_do_caso = casos[0][3]
            suspeitos_do_caso = suspeitos[0]
            depoimentos_do_caso = depoimentos[0]
        case 2:
            crime = casos[1][0]
            culpado = casos[1][2]
            pistas_do_caso = casos[1][3]
            suspeitos_do_caso = suspeitos[1]
            depoimentos_do_caso = depoimentos[1]
        case 3:
            crime = casos[2][0]
            culpado = casos[2][2]
            pistas_do_caso = casos[2][3]
            suspeitos_do_caso = suspeitos[2]
            depoimentos_do_caso


# os dados do jogo (vetores e matrizes) >>
def carregar_dados():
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

    suspeitos = [
        ["Vincenzo Peruggia", "Pablo Picasso", "Guillaume Apollinaire"],
        ["Giuseppe Pistone", "Carlos Alberto", "Marcos Rocha"],
        ["Lindemberg Alves", "Nayara Silva", "Victor Campos"],
    ]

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

    return casos, suspeitos, depoimentos

# procedimentos (sem return) >>

def exibir_cabecalho():
    print("=" * 32)
    print("  Bem-vindo ao Inquérito Final!")
    print("=" * 32)


def iniciar_jogo():
    print("Jogo iniciado. Investigue o crime e descubra o culpado.")


def mostrar_regras():
    print(
        "Regras do jogo: Você deve investigar o crime e descobrir o culpado, "
        "interrogando suspeitos, coletando pistas e analisando evidências."
    )


def analisar_cena_crime(crime, descricao):
    print(f"\nVocê escolheu investigar um {crime.upper()}!")
    print(descricao)
    print("Siga as pistas e descubra o verdadeiro culpado.")

    print("\n=== ANÁLISE DA CENA DO CRIME ===")

    palavras = descricao.split()
    print("\nQuantidade de palavras na descrição:", len(palavras))

    palavra_chave = crime.lower()
    if palavra_chave in descricao.lower():
        print(f"A palavra '{palavra_chave}' foi encontrada na descrição.")
    else:
        print("Palavra-chave não encontrada.")

    descricao_modificada = descricao.replace("São Paulo", "Capital Paulista")
    if descricao_modificada != descricao:
        print("\nRelatório atualizado:")
        print(descricao_modificada)


def interrogar_suspeitos(suspeitos_do_caso, depoimentos_do_caso):
    print("\n=== INTERROGATÓRIO DOS SUSPEITOS ===")
    print("Suspeitos do caso:")
    for i, suspeito in enumerate(suspeitos_do_caso, start=1):
        print(f"{i} - {suspeito.title()}")
    print("4 - Interrogar todos os suspeitos")

    while True:
        escolha_suspeito = input(
            "\nEscolha um suspeito (1 a 3), 4 para todos ou 0 para encerrar o interrogatório: "
        ).strip()

        if escolha_suspeito in ["1", "2", "3"]:
            idx = int(escolha_suspeito) - 1
            nome_suspeito = suspeitos_do_caso[idx].title()
            fala = depoimentos_do_caso[idx]

            print(f"\nInterrogando {nome_suspeito}...")
            print(f'Depoimento de {nome_suspeito}: "{fala}"')
            print("Palavras no depoimento:", len(fala.split()))

            if any(termo in fala.lower() for termo in ["nega", "desconhece", "perdeu"]):
                print("Análise: declaração apresenta ponto de atenção para checar com as pistas.")

        elif escolha_suspeito == "4":
            for i, suspeito in enumerate(suspeitos_do_caso):
                nome_suspeito = suspeito.title()
                fala = depoimentos_do_caso[i]
                print(f"\nInterrogando {nome_suspeito}...")
                print(f'Depoimento de {nome_suspeito}: "{fala}"')

        elif escolha_suspeito == "0":
            print("\nInterrogatório concluído.")
            break

        else:
            print("\nOpção inválida! Escolha entre 0 e 4.")


def analisar_pista(pista):
    palavras_pista = pista.split()
    print("Quantidade de palavras na pista:", len(palavras_pista))

    if "uniforme" in pista.lower():
        print("Análise: possível evidência de disfarce.")
    elif "passagem" in pista.lower():
        print("Análise: possível tentativa de fuga.")
    elif "arma" in pista.lower():
        print("Análise: evidência relacionada ao crime.")
    elif "carta" in pista.lower():
        print("Análise: possível ameaça registrada.")
    else:
        print("Análise: pista adicionada ao relatório.")


def pesquisar_palavra_nas_pistas(pistas_coletadas):
    palavra = input("\nDigite uma palavra para pesquisar nas pistas: ").strip().lower()
    if palavra == "":
        print("Digite uma palavra válida!")
        return

    quantidade = 0
    print("\n=== RESULTADO DA PESQUISA ===")
    for pista in pistas_coletadas:
        if pista.lower().find(palavra) != -1:
            print("Pista encontrada:", pista)
            quantidade += 1

    print("\nA palavra apareceu em", quantidade, "pista(s).")
    if quantidade == 0:
        print("Nenhuma pista contém essa palavra.")


def menu_investigador(pistas_coletadas, suspeitos_do_caso, culpado):
    while True:
        print("\n=== MENU DO INVESTIGADOR ===")
        print("1 - Ver pistas encontradas")
        print("2 - Ver suspeitos do caso")
        print("3 - Acusar um suspeito")
        print("4 - Pesquisar palavra nas pistas")
        print("5 - Sair")

        menu = input("\nEscolha uma opção: ").strip()

        if menu == "1":
            print("\n=== PISTAS ENCONTRADAS ===")
            for pista in pistas_coletadas:
                print("-", pista)

        elif menu == "2":
            print("\n=== SUSPEITOS DO CASO ===")
            for i, suspeito in enumerate(suspeitos_do_caso, start=1):
                print(f"{i} - {suspeito.title()}")

        elif menu == "3":
            if realizar_acusacao(suspeitos_do_caso, culpado):
                break

        elif menu == "4":
            pesquisar_palavra_nas_pistas(pistas_coletadas)

        elif menu == "5":
            print("\nInvestigação encerrada!")
            break

        else:
            print("\nOpção inválida! Tente novamente.")

# funções (processam e retornam os dados. Parte principal, essencial para o jogo andar) >>

def cadastrar_investigador():
    investigador = input("Digite o seu nome: ").strip().title()
    print(f"\nBem-vindo, investigador {investigador.upper()}!")
    return investigador


def menu_inicial():
    try:
        opcao = int(input("Digite 1 para iniciar o jogo ou 2 para ver as regras: "))
    except ValueError:
        opcao = 0

    if opcao == 1:
        iniciar_jogo()
        return True
    elif opcao == 2:
        mostrar_regras()
        iniciar_jogo()
        return True
    else:
        print("Opção inválida! Encerrando o jogo.")
        return False


def selecionar_caso(casos, suspeitos, depoimentos):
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
            descricao = casos[0][1]
            culpado = casos[0][2]
            pistas_do_caso = casos[0][3]
            suspeitos_do_caso = suspeitos[0]
            depoimentos_do_caso = depoimentos[0]

        case 2:
            crime = casos[1][0]
            descricao = casos[1][1]
            culpado = casos[1][2]
            pistas_do_caso = casos[1][3]
            suspeitos_do_caso = suspeitos[1]
            depoimentos_do_caso = depoimentos[1]

        case 3:
            crime = casos[2][0]
            descricao = casos[2][1]
            culpado = casos[2][2]
            pistas_do_caso = casos[2][3]
            suspeitos_do_caso = suspeitos[2]
            depoimentos_do_caso = depoimentos[2]

        case _:
            print("\nOpção inválida!")
            return None

    return crime, descricao, culpado, pistas_do_caso, suspeitos_do_caso, depoimentos_do_caso


def coletar_pistas(pistas_do_caso):
    pistas_coletadas = []
    print("\n=== PROCURA DE PISTAS ===")

    while len(pistas_coletadas) < 3:
        print("\nPistas disponíveis:")
        for i, pista in enumerate(pistas_do_caso):
            if pista not in pistas_coletadas:
                print(f"{i + 1} - {pista}")

        escolha_pista = input("\nEscolha uma pista (1 a 3): ").strip()

        if escolha_pista in ["1", "2", "3"]:
            pista = pistas_do_caso[int(escolha_pista) - 1]
            if pista not in pistas_coletadas:
                pistas_coletadas.append(pista)
                print("\nPista encontrada:", pista.upper())
                analisar_pista(pista)
            else:
                print("\nVocê já encontrou essa pista!")
        else:
            print("\nOpção inválida!")

    print("\nVocê encontrou todas as três pistas!")
    return pistas_coletadas


def realizar_acusacao(suspeitos_do_caso, culpado):
    print("\nSuspeitos disponíveis:")
    for i, suspeito in enumerate(suspeitos_do_caso, start=1):
        print(f"{i} - {suspeito.title()}")

    resposta = input("\nQuem é o culpado? (Digite o nome ou número): ").strip()

    if resposta in ["1", "2", "3"]:
        acusado = suspeitos_do_caso[int(resposta) - 1]
    else:
        acusado = resposta

    if acusado.lower() == culpado.lower():
        print("\nParabéns, investigador!")
        print("Você resolveu o caso!")
        return True
    else:
        print("\nVocê acusou a pessoa errada!")
        print("Continue investigando.")
        return False

# programa principal >>

def main():
    exibir_cabecalho()
    cadastrar_investigador()

    if menu_inicial():
        casos, suspeitos, depoimentos = carregar_dados()

        while True:
            dados_caso = selecionar_caso(casos, suspeitos, depoimentos)

            if dados_caso is not None:
                crime, descricao, culpado, pistas_do_caso, suspeitos_do_caso, depoimentos_do_caso = dados_caso

                analisar_cena_crime(crime, descricao)
                interrogar_suspeitos(suspeitos_do_caso, depoimentos_do_caso)
                pistas_coletadas = coletar_pistas(pistas_do_caso)
                menu_investigador(pistas_coletadas, suspeitos_do_caso, culpado)

            jogar_novamente = input("\nDeseja investigar outro caso? (S/N): ").strip().upper()
            if jogar_novamente != "S":
                break

    print("\nTe esperamos nos próximos mistérios da vida, investigador...")

if __name__ == "__main__":
    main()
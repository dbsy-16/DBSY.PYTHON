desconto = 5.0
moeda = "reais"

print("Bem-vindos ao sistema de avaliação!\n")

nome = input("Digite seu nome: ")

nome_jogo = input("Digite o nome do jogo: ")

idade = int(input("Digite sua idade: "))

clas_idade = int(input("Digite a classificação de idade do jogo: "))

orcamento = float(input("Digite o valor do seu orçamento: "))

valor_jogo = float(input("Digite o valor do jogo que deseja: "))

pode_avaliar = idade >= clas_idade

resto = orcamento - valor_jogo

if pode_avaliar:
    valor_jogo = valor_jogo - desconto

pode_comprar = orcamento >= valor_jogo and pode_avaliar

print("\n--- RESULTADO ---")
print("Usuário: " + str(nome))
print("Jogo: " + str(nome_jogo))
print("Pode avaliar? " + str(pode_avaliar))

if pode_comprar:
    print(f"Pagamento poderá ser operado, resta {resto} {moeda}.")
else:
    print(f"Não foi possível concluir. Seu saldo atual é de {orcamento} {moeda}.")
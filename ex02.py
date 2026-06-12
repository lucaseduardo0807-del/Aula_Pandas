import pandas as pd

cargos = []
salarios = []

qtd = int(input("Quantos cargos deseja cadastrar: "))

for i in range(qtd):
    print(f"Cadastro {i+i}: ")
    cargo = input("Digite o Cargo: ")
    salario = float(input("Digite o Salario: "))
    cargos.append(cargo)
    salarios.append(salario)

dados = {'cargos':cargos, 'salarios':salarios}
dados_inf = pd.DataFrame(dados)
print("Tabela de Cargos e Salários\n")
print(dados_inf)

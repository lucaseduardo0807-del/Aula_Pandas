import pandas as pd

nomes= []
provas1 = []
provas2 = []
provas3 = []

qtd = int(input("Quantidade de Alunos: "))
for i in range (qtd):
    print(f"Aluno número: {i +1}")
    nome = input("Nome: ")
    prova1 = float(input("Prova 01: "))
    prova2 = float(input("Prova 02: "))
    prova3 = float(input("Prova 03: "))
    nomes.append(nome)
    provas1.append(prova1)
    provas2.append(prova2)
    provas3.append(prova3)

dados = {'Aluno':nomes, 'Prova 01':provas1, 'Prova 02':provas2, 'Prova 03':provas3,}
dados_alunos = pd.DataFrame(dados)
print(dados_alunos)
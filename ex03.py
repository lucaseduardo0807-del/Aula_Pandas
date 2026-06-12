# Crie um data frame com nomes de alunos com as chaves nome, prova1, prova2 e prova3
# dar opotunidade do usario escolher a quantidade de alunos e fazer o input das informações
# mostre em forma de DataFrame

import pandas as pd
def criar_dataframe_alunos():
    try:
        qtd_alunos = int(input("Quantos alunos você deseja cadastrar? "))
        if qtd_alunos <= 0:
            print("Por favor insira um número maior que zero")
            return
    except ValueError:
        print("Você precisa digitar um número inteiro válido")
        return
    else:
        lista_alunos= []

    for i in range(qtd_alunos):
        print(f"\n--- Cadastro do {i+1}º Aluno ---")
        nome = input("Nome do aluno: ")
        try:
            p1 = float(input("Nota da Prova 1: "))
            p2 = float(input("Nota da Prova 2: "))
            p3 = float(input("Nota da Prova 3: "))
        except ValueError:
            print("Erro: As notas devem ser números. Vamos recomeçar o cadastro deste aluno.")
        else:
            dados_aluno = {
                "nome": nome,
                "prova1": p1,
                "prova2": p2,
                "prova3": p3
            }   

        lista_alunos.append(dados_aluno)
        df = pd.DataFrame(lista_alunos)
        print("\n=== DATAFRAME DOS ALUNOS ===")
        print(df)

criar_dataframe_alunos()
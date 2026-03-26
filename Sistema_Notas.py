turma = []

while True :
    print("-- Sistema de Notas")
    print("1 - Adicionar Novo Aluno")
    print("2 - Registrar Nota")
    print("3 - Registrar Faltas")
    print("4 - Calcular Média e Status")
    print ("5 - Estatísticas Rápidas")
    print("6 - Remover Aluno")
    print("7 - Listar Alunos")
    print("0 - Sair")

    while True:
        try:
            option = int(input("Escolha uma opção: "))
            break
        except ValueError: 
            print("Digite um número válido!")
        
    

    if option == 1:
        nome = input("Nome do Aluno: ").strip().title()
        encontrado = False
        for aluno in turma:

            if aluno["nome"] == nome:

                encontrado = True

        if encontrado:

            print("Aluno já registrado!!")

        else:
            aluno = {
                "nome": nome,
                "notas": [],
                "faltas": 0
            }
            turma.append(aluno)
            print("Aluno registrado com sucesso!!")
    



    elif option == 2:
        encontrado = False

        nome_aluno = input("Nome do aluno: ").strip().title()

        for aluno in turma:

            if aluno["nome"] == nome_aluno:

                encontrado = True

                print("Aluno Encontrado!!")

                while True:
                    while True:
                        try:
                            
                            nota = float(input("Nota: "))
                            if 0 <= nota <= 10:
                                break
                            else : 
                                print("Nota inválida")
                        except ValueError:
                            print("Nota Inválida")
                
                    aluno["notas"].append(nota)

                    resposta = input("Deseja adicionar outra nota? (S/n): ").strip().title()

                    if resposta == "N":
                        break
                    elif resposta != "S":
                        print("Resposta inválida")
                        continue

                break

        if not encontrado :
            print("Aluno não registrado!!")





    elif option == 3:

        encontrado = False
        nome_aluno = input("Nome do aluno: ").strip().title()

        for aluno in turma:
            if aluno["nome"] == nome_aluno:

                encontrado = True
                while True:
                    try:
                        faltas = int(input("Registrar Faltas: "))
                        if faltas >= 0:
                            break
                        else:
                            print("Digite um número positivo !!")
                    except ValueError:
                        print("Entrada inválida !!")

                aluno["faltas"] += faltas
            
                break
        if not encontrado:
            print("Aluno não registrado!!")




    elif option == 4:

        encontrado = False
        nome_aluno = input("Nome do aluno: ").strip().title()
            
        for aluno in turma:
            
            if aluno["nome"] == nome_aluno:

                encontrado = True

                if len(aluno["notas"]) == 0:

                    print("Aluno sem notas registradas!")

                else:
                    
                    media = sum(aluno["notas"]) / len(aluno["notas"])
                    
                    if aluno["faltas"] > 10:
                        status = ("Reprovado por faltas !!")
                        
                        print(f"média: {media}")
                        print(f"Status: {status}")
                        print(f"Faltas: {aluno['faltas']}")
                    
                    else:
                        if 9 <= media <= 10:
                            status = ("A(Excelente) !!")
                        elif 7 <= media <= 8.9:
                            status =("B(Bom) !!")
                        elif 5 <= media <= 6.9:
                            status = ("C (Regular) !!")
                        else:
                            status = ("D(Insuficiente) !!")
                    

                        print(f"média: {media}")
                        print(f"Status: {status}")
                        print(f"Faltas: {aluno['faltas']}")

                break 

        if not encontrado: 
            print("Aluno não registrado!!")   

    elif option == 5:
        
        nome_aluno = input("Nome do aluno: ").strip().title()
        
        encontrado = False
        
        for aluno in turma:
            
            if aluno["nome"] == nome_aluno:
                
                encontrado = True
                
                if len(aluno["notas"]) == 0:
                    print("Aluno sem notas registradas!!")
                else:
                    maior = max(aluno["notas"])
                    menor = min(aluno["notas"])
                    
                    print(f"Maior nota: {maior}")
                    print(f"Menor nota: {menor}")
                
                break

        if not encontrado:
            print("Aluno não registrado!!")

    elif option == 6:

        nome_aluno = input("Nome do aluno: ").strip().title()
        encontrado = False

        for aluno in turma:
            if aluno["nome"] == nome_aluno:
                encontrado = True

                confirmado = input("Tem certeza ? (S/N)").strip().title()

                if confirmado == "S":
                    turma.remove(aluno)
                    print("Aluno removido com sucesso !!")
                elif confirmado == "N":
                    print("Aluno não removido !!")
                else:
                    print("Resposta inválida")
                
                break
        if not encontrado:
            print("Aluno não registrado!!")

    elif option == 7:
        if len(turma) == 0:
            print("Nenhum aluno registrado !!")
        else:
            print("\n--- Lista Alunos ---")

            for i, aluno in enumerate(turma, start=1):
                print(f"{i}. {aluno['nome']}")

            print("--------------------")




    elif option == 0:
        print("Encerrando programa...")
        break            
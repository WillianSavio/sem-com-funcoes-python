
def menu_opcoes():
    print(" === SISTEMA ESCOLAR === ")
    print("1 - Cadastrar Aluno")
    print("2 - Listar Aluno")
    print("3 - Sair")
    print("4 - Mostrar total de alunos cadastrados")

def cadastro_aluno():
    nome = input("Digite o nome do aluno: ")
    nota1 = int(input("Digite a primeira nota: "))
    nota2 = int(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2

    if media >= 7:
        situacao = "APROVADO"

    else:
        situacao = "REPROVADO"

#ADICIONA NA LISTA: KAIQUE - APROVADO
    alunos.append(f"{nome} - {situacao}")
    print("Aluno cadastrado com sucesso!")

def listar_alunos():
    if len(alunos) > 0:
        for aluno in alunos:
            print(aluno)
    else:
          print("A lista de alunos está vazia!")

def quantidade_alunos_cadastrados():
    quantidade_alunos_cadastrados = len(alunos)
    print("A quantidade de alunos cadastrados são: ", quantidade_alunos_cadastrados)
    
       
# lISTA DE ALUNOS

alunos = []



while True:

    menu_opcoes()

    opcao = input("Escolha uma opção: ")

    match opcao:
        
        case "1": cadastro_aluno()
        case "2": listar_alunos()
        case "3":
            print("Encerrando o sistema...")
            break

        case "4": quantidade_alunos_cadastrados()
        case _:
            print("Opção invalida!")

            
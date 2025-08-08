"""
Organizador de Tarefas
-----------------------------------------
Um pequeno sistema para gerenciar tarefas simples do dia-a-dia em ordem de prioridade.
Objetivo: Treinar boas práticas de código e estrutura de projeto.
"""

# Lista para armazenar tarefas
tarefas = []

def adicionar_tarefa(tarefa):
    """Adiciona uma nova tarefa à lista."""
    tarefas.append(tarefa)
    print(f"Tarefa '{tarefa}' adicionada com sucesso.")

def listar_tarefas():
    """Lista todas as tarefas."""
    if not tarefas:
        print("Nenhuma tarefa encontrada.")
    else:
        print("\nTarefas:")
        for i, tarefa in enumerate(tarefas, start=1):
            print(f"{i}. {tarefa}")

def remover_tarefa(indice):
    """Remove uma tarefa pelo índice informado."""
    try:
        tarefa_removida = tarefas.pop(indice - 1)
        print(f"Tarefa '{tarefa_removida}' removida.")
    except IndexError:
        print("Índice inválido. Tente novamente.")

def menu():
    """Exibe o menu e gerencia a interação com o usuário."""
    while True:
        print("\n=== Organizador de Tarefas ===")
        print("1. Adicionar Tarefa")
        print("2. Listar Tarefas")
        print("3. Remover Tarefa")
        print("4. Sair")

        escolha = input("Escolha uma opção: ")

        if escolha == "1":
            tarefa = input("Digite a nova tarefa: ")
            adicionar_tarefa(tarefa)
        elif escolha == "2":
            listar_tarefas()
        elif escolha == "3":
            try:
                indice = int(input("Digite o número da tarefa para remover: "))
                remover_tarefa(indice)
            except ValueError:
                print("Digite um número válido.")
        elif escolha == "4":
            print("Saindo do sistema...")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()

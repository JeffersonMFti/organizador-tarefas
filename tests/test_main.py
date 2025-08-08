import importlib
import src.main as main

def setup_function():
    importlib.reload(main)   # recarrega o módulo para garantir estado limpo
    main.tarefas.clear()

def test_adicionar_tarefa():
    main.adicionar_tarefa("Estudar Python")
    assert "Estudar Python" in main.tarefas

def test_remover_tarefa():
    main.adicionar_tarefa("Exercitar")
    main.remover_tarefa(1)
    assert "Exercitar" not in main.tarefas


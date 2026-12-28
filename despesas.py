# feito por sergiodrodrigues

import json
from pathlib import Path

# O ficheiro fica na mesma pasta que este programa.
FICHEIRO = Path(__file__).with_name("despesas.json")


def carregar_despesas():
    # Recupera as despesas guardadas, se o ficheiro já existir.
    if FICHEIRO.exists():
        try:
            with FICHEIRO.open("r", encoding="utf-8") as ficheiro:
                dados = json.load(ficheiro)

            if isinstance(dados, list):
                return dados

        except json.JSONDecodeError:
            print("O ficheiro de despesas não está legível. Vou começar uma lista nova.")

    return []


def guardar_despesas(despesas):
    # Guarda a lista atual para a próxima vez que o programa for aberto.
    with FICHEIRO.open("w", encoding="utf-8") as ficheiro:
        json.dump(despesas, ficheiro, ensure_ascii=False, indent=2)


despesas = carregar_despesas()

while True:
    print("\n1. Adicionar despesa")
    print("2. Ver despesas")
    print("3. Ver total")
    print("4. Sair")

    escolha = input("Escolhe uma opção: ")

    if escolha == "1":
        descricao = input("Descrição: ").strip()

        if not descricao:
            print("A descrição não pode estar vazia.")
            continue

        try:
            # Aceita tanto 12.50 como 12,50.
            valor = float(input("Valor (€): ").strip().replace(",", "."))

            if valor <= 0:
                print("O valor deve ser maior do que zero.")
                continue

        except ValueError:
            print("Introduz um valor numérico válido.")
            continue

        despesas.append({"descricao": descricao, "valor": valor})
        guardar_despesas(despesas)
        print("Despesa registada e guardada.")

    elif escolha == "2":
        if not despesas:
            print("Ainda não há despesas.")
        else:
            for despesa in despesas:
                print(f"{despesa['descricao']}: €{despesa['valor']:.2f}")

    elif escolha == "3":
        total = sum(despesa["valor"] for despesa in despesas)
        print(f"Total: €{total:.2f}")

    elif escolha == "4":
        print("Até à próxima!")
        break

    else:
        print("Opção inválida.")

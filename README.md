# REGISTO DE DESPESAS

Um programa simples de terminal, feito em Python, para registar despesas e consultar o total gasto. As despesas ficam guardadas num ficheiro para continuarem disponíveis quando voltares a abrir o programa.

# REQUISITOS

É necessário ter Python 3 instalado.

# COMO EXECUTAR

Abre um terminal na pasta do projeto e executa:

`python` [`despesas.py`](despesas.py)

Em alguns sistemas, podes precisar de usar:

`python3` [`despesas.py`](despesas.py)

# COMO USAR

### Escolhe uma opção no menu:

1 — Adicionar uma despesa com descrição e valor.

2 — Ver as despesas guardadas.

3 — Consultar o total das despesas.

4 — Sair do programa.

Podes escrever o valor com ponto ou vírgula, por exemplo: 5.50 ou 5,50.

Se `despesas.json` ainda não existir, o programa começa com uma lista vazia e cria o ficheiro quando adicionares a primeira despesa.

As despesas são guardadas automaticamente em `despesas.json`, na mesma pasta que `despesas.py`. Não elimines esse ficheiro se quiseres manter os teus registos.

# ESTRUTURA DO PROJETO

`despesas.py`       Programa principal

`README.md`        Este ficheiro de instruções

`despesas.json`     Ficheiro criado pelo programa para guardar as despesas
 


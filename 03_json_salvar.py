import json

# Lista de alunos (simulando dados que poderiam vir da nuvem)
alunos = [
    {"nome": "João", "curso": "ADS"},
    {"nome": "Maria", "curso": "CC"},
    {"nome": "Ana", "curso": "ADS"}
]

# Salvando em arquivo local
with open("alunos.json", "w") as f:
    json.dump(alunos, f, indent=4)   #json.dump = grava lista em arquivo em formato json
                                     #indent = 4 = formata para facilitar a leitura
print("Arquivo 'alunos.json' salvo com sucesso!")

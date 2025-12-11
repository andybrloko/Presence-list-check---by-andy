listaN = []
visitasF = []
visitasM = []
listaN = input("Quais pessoas você deseja adicionar à lista? ").split()
visitasF = input ("Quantas visitas cada pessoa fez?" ).split()
visitasM = input ("Quantas visitas deveriam ter sido feitas? ").split()

dados = {}

for nome, feitas, dever in zip(listaN, visitasF, visitasM):
    dados[nome] = f"{feitas}/{dever}"
    if feitas != dever:
        status = "Fora de rotina"
    else:
        status = "OK"
        
    dados[nome] = f"{feitas}/{dever} | {status}"

for nome, visitas in dados.items():
    print(nome, visitas)

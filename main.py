import os

programas = []
contador = 1

print("Selecione o programa que deseja ler\n")

for programa in os.listdir("Programas"):
    programas.append(programa)
    
    print(f"{contador}) {programa}")
    contador += 1
    
    

programaSelecionado = input("\nDigite o numero: ")

print(programas[int(programaSelecionado) - 1])

variaveisX = []
variaveisZ = []
variavelY = 0
linhasBrutasDeCodigo = []
linhasLiquidasDeCodigo = []


with open(f"Programas/{programas[int(programaSelecionado) - 1]}", "r") as programaAtual:
    linhasBrutasDeCodigo = programaAtual.readlines()
    print(linhasBrutasDeCodigo)
    print("\n")

    variaveisX = linhasBrutasDeCodigo[0].split()

    print(variaveisX)
    

indiceLinhaLiquida = 1

#Organiza as linhas do codigo    
for linha in linhasBrutasDeCodigo[1:]:
    print(linha)
    
    linhaAtual = []
    
    if linha == "[":
        linhasLiquidasDeCodigo.append([indiceLinhaLiquida,])
    
    
indiceLinhaAtual = 1
    
while(True):
    print(linhasBrutasDeCodigo[indiceLinhaAtual])
    break





# Vou precisar implemetar os marcadores de linha
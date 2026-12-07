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
    print(linha.split(),"\n\n")
    linhasLiquidasDeCodigo.append(linha.split())
    

#Pre organiza o vetor de Z--------

tamanhoVetorDeZs = 0

for linha in linhasLiquidasDeCodigo:
    
    if linha[1][0] == "Z":
        tamanhoVetorDeZs += 1
        
while(tamanhoVetorDeZs > 0):
    variaveisZ.append("0")
    tamanhoVetorDeZs -= 1


print(variaveisZ)

#---------------------------------
    
    
indiceLinhaAtual = 0

print("\n\nIniciando Código: \n\n")

while(indiceLinhaAtual < len(linhasLiquidasDeCodigo)):
    
    print(f"Linha Atual: {indiceLinhaAtual +1}) {linhasBrutasDeCodigo[indiceLinhaAtual + 1]}")
    print(f"indiceLinhaAtual {indiceLinhaAtual}")
    print(f"linhasLiquidasDeCodigo {len(linhasLiquidasDeCodigo)}")
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "Y":
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variavelY +=1
            print("Y incrementado")
        else:
            variavelY -= 1
            print("Y decrementado")

    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "X":
        
        xAtual = variaveisX[int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1]
        
        print(f"X Atual: {xAtual}")
    
    
    indiceLinhaAtual += 1
    print()
    
    
print(variavelY)




# Vou precisar implemetar os marcadores de linha
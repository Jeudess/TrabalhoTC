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
    
    variaveisX = list(map(int,variaveisX))

    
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
    variaveisZ.append(0)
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

    
    # Operaçoes com X
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "X":
        
        xAtual = int(variaveisX[int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1])
        
        print(f"X Atual: {xAtual}")
    
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variaveisX[xAtual - 1] += 1
            print("X incrementado")
        else:
            variaveisX[xAtual - 1] -= 1
            print("X decrementado")
            
            
    
    # Operaçoes com Z
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "Z":
            
        ZAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1])
            
        print(f"Z Atual: {ZAtual}")
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variaveisZ[ZAtual - 1] += 1
            print("Z incrementado")
        else:
            variaveisZ[ZAtual - 1] -= 1
            print("Z decrementado")
    
    
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "IF":
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "Y":
            
            if variavelY != 0:
                
                
                indiceLinhaDestino = 0
                
                for l in linhasLiquidasDeCodigo:
                    
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                        
                        indiceLinhaAtual = indiceLinhaDestino
                        break
                
                indiceLinhaDestino += 1
                
                continue
            
            
        elif linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "X":
            ...
        else:
            ...
    
    
    
    indiceLinhaAtual += 1
    print()
    
    
print(variavelY)
print("Variaveis X: ", variaveisX)
print("Variaveis Z: ", variaveisZ)




# Vou precisar implemetar os marcadores de linha
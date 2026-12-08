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
zContados = []

for linha in linhasLiquidasDeCodigo:
    
    if linha[1][0] == "Z":
        
        if linha[1] not in zContados:
            zContados.append(linha[1])
            tamanhoVetorDeZs += 1
        
while(tamanhoVetorDeZs > 0):
    variaveisZ.append(0)
    tamanhoVetorDeZs -= 1


print(variaveisZ)

#---------------------------------
    
    
indiceLinhaAtual = 0

print(f"linhasLiquidasDeCodigo {len(linhasLiquidasDeCodigo)}")
print("\n\nIniciando Código: \n\n")

while(indiceLinhaAtual < len(linhasLiquidasDeCodigo)):
    
    print("-----------------------------------------------------------------")
    print(f"Linha Atual: {indiceLinhaAtual +1}) {linhasBrutasDeCodigo[indiceLinhaAtual + 1]}")
    print(f"indiceLinhaAtual {indiceLinhaAtual}")
    print("Y: ",variavelY)
    print("Variaveis X: ", variaveisX)
    print("Variaveis Z: ", variaveisZ,"\n\n")
    
    
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "Y":
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variavelY +=1
            print("Y incrementado")
        else:
            if variavelY > 0:
                variavelY -= 1
            print("Y decrementado")

    
    # Operaçoes com X
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "X":
        
        
        #Acho que essex atual é o problema, eu devo salvar em outra variavelpra usar nos if esse 
        # int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1
        # e depois alterar no z tb
        valorXAtual = int(variaveisX[int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1])
        xAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1
        
        print(f"Valor X Atual: {valorXAtual}")
        print(f"Indice X Atual: {xAtual}")
    
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variaveisX[xAtual] += 1
            print("X incrementado")
        else:
            if variaveisX[xAtual] > 0:
                print("Entrou")
                variaveisX[xAtual] -= 1
            print("X decrementado")
            
            
    
    # Operaçoes com Z
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "Z":
        
        valorZAtual = int(variaveisZ[int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1])
        ZAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1
                
        print(f"Valor Z Atual: {valorZAtual}")
        print(f"Indice Z Atual: {ZAtual}")
        
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
            variaveisZ[ZAtual] += 1
            print("Z incrementado")
        else:
            if variaveisZ[ZAtual] > 0:
                variaveisZ[ZAtual] -= 1
            print("Z decrementado")
    
    
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "IF":
        
        if linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "Y":
            
            if variavelY != 0:
                
                
                indiceLinhaDestino = 0
                labelExiste = False
                
                for l in linhasLiquidasDeCodigo:
                    
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                        
                        indiceLinhaAtual = indiceLinhaDestino
                        labelExiste = True
                        break
                
                    indiceLinhaDestino += 1
                
                if labelExiste:              
                    continue
                                
                break
            
            
        elif linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "X":
            
            valorXAtual = int(variaveisX[int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1])
            xAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1
                    
            print(f"Valor X Atual: {valorXAtual}")
            print(f"Indice X Atual: {xAtual}")
            
            if variaveisX[xAtual] != 0:
                
                indiceLinhaDestino = 0
                labelExiste = False
                
                for l in linhasLiquidasDeCodigo:
                                    
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                                        
                        indiceLinhaAtual = indiceLinhaDestino
                        labelExiste = True
                        break
                                
                    indiceLinhaDestino += 1
                                
                if labelExiste:              
                    continue
                                
                break
            
        else:
            
            valorZAtual = int(variaveisZ[int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1])
            ZAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1
                                
            print(f"Valor Z Atual: {valorZAtual}")
            print(f"Indice Z Atual: {ZAtual}")
            
            if variaveisZ[ZAtual] != 0:
                            
                indiceLinhaDestino = 0
                labelExiste = False
                            
                for l in linhasLiquidasDeCodigo:
                                                
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                                                    
                        indiceLinhaAtual = indiceLinhaDestino
                        labelExiste = True
                        break
                                            
                    indiceLinhaDestino += 1
                
                if labelExiste:              
                    continue
                
                break
    
    
    
    indiceLinhaAtual += 1
    print("-----------------------------------------------------------------")
    print()
    
    
print("Y: ",variavelY)
print("Variaveis X: ", variaveisX)
print("Variaveis Z: ", variaveisZ)



# Falta implemetar o [E], que finaliza o programa
# Testar o programa
# Falta Organizar os prints e partes do codigo em arquivos
# Verificar se o "continue" nas linhas de IF nao vao dar problema
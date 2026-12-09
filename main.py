from leitor import *

programas = LerProgramas()

programaSelecionado = input("\nDigite o numero: ")

print(programas[int(programaSelecionado) - 1])

variaveisX , linhasBrutasDeCodigo = IniciaXeLinhasBrutas(programas,programaSelecionado)

linhasLiquidasDeCodigo = IniciaLinhasLiquidas(linhasBrutasDeCodigo)

variaveisZ = IniciaZ(linhasLiquidasDeCodigo)
variavelY = 0
    
    
    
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



# Testar o programa
# Falta Organizar os prints e partes do codigo em arquivos
from leitor import *
from computacao import *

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
    
    
    # Operaçoes com Y -----------------------------------------------
    variavelY = OperacoesComY(linhasLiquidasDeCodigo, indiceLinhaAtual, variavelY)

    
    # Operaçoes com X -----------------------------------------------
    variaveisX = OperacoesComX(linhasLiquidasDeCodigo, indiceLinhaAtual,variaveisX)
            
            
    
    # Operaçoes com Z -----------------------------------------------
    variaveisZ = OperacoesComZ(linhasLiquidasDeCodigo, indiceLinhaAtual, variaveisZ)
    
    
    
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
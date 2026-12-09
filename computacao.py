

def OperacoesComY(linhasLiquidasDeCodigo: list,indiceLinhaAtual: int, variavelY: int) -> int:
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "Y":
            
            if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
                variavelY +=1
                print("Y incrementado")
            else:
                if variavelY > 0:
                    variavelY -= 1
                print("Y decrementado")
            
    return variavelY


def OperacoesComX(linhasLiquidasDeCodigo: list, indiceLinhaAtual: int, variaveisX: list) -> list:
    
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
                
    return variaveisX




def OperacoesComZ(linhasLiquidasDeCodigo: list, indiceLinhaAtual: int, variaveisZ: list) -> list:
    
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
                
    return variaveisZ
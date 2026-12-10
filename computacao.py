
# Operaçoes com Y -----------------------------------------------
# nessa função ele faz operações de incremento e decremento de Y, tipo
# [-] Y = Y + 1 e [-] Y = Y - 1
def OperacoesComY(linhasLiquidasDeCodigo: list,indiceLinhaAtual: int, variavelY: int, printarSnapshot: int) -> int:
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "Y":
            
            if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
                variavelY +=1
                if printarSnapshot == 1:
                    print("Y incrementado")
            else:
                if variavelY > 0:
                    variavelY -= 1
                if printarSnapshot == 1:
                    print("Y decrementado")
            
    return variavelY

# Operaçoes com X -----------------------------------------------
# nessa função ele faz operações de incremento e decremento de X, tipo
# [-] X1 = X1 + 1 e [-] X1 = X1 - 1
def OperacoesComX(linhasLiquidasDeCodigo: list, indiceLinhaAtual: int, variaveisX: list, printarSnapshot: int) -> list:
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "X":
        
            xAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1

        
            if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
                variaveisX[xAtual] += 1
                
                if printarSnapshot == 1:
                    print("X incrementado")
            else:
                if variaveisX[xAtual] > 0:
                    variaveisX[xAtual] -= 1
                
                if printarSnapshot == 1:
                    print("X decrementado")
                
    return variaveisX



# Operaçoes com Z -----------------------------------------------
# nessa função ele faz operações de incremento e decremento de Z, tipo
# [-] Z1 = Z1 + 1 e [-] Z1 = Z1 - 1 
def OperacoesComZ(linhasLiquidasDeCodigo: list, indiceLinhaAtual: int, variaveisZ: list, printarSnapshot: int) -> list:
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1][0] == "Z":

            ZAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][1][1]) - 1

            if linhasLiquidasDeCodigo[indiceLinhaAtual][4] == "+":
                variaveisZ[ZAtual] += 1
                if printarSnapshot == 1:
                    print("Z incrementado")
            else:
                if variaveisZ[ZAtual] > 0:
                    variaveisZ[ZAtual] -= 1
                if printarSnapshot == 1:
                    print("Z decrementado")
                
    return variaveisZ

# Operaçoes com IF ----------------------------------------------
# Nessa função ele faz operações com IF, tipo
# [-] IF X1 != 0 GOTO [A]
def OperacoesComIF(linhasLiquidasDeCodigo: list, indiceLinhaAtual: int, variavelY: int, variaveisX: list, variaveisZ: list):
    
    if linhasLiquidasDeCodigo[indiceLinhaAtual][1] == "IF":
        
        indiceLinhaDestino = 0
        labelExiste = 0
            
        if linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "Y":
                
            if variavelY != 0:
                    
                for l in linhasLiquidasDeCodigo:
                        
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                            
                        labelExiste = 1
                        break
                    
                    indiceLinhaDestino += 1
                    
                return [indiceLinhaDestino, labelExiste]
                
                
        elif linhasLiquidasDeCodigo[indiceLinhaAtual][2][0] == "X":
                
            xAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1

                
            if variaveisX[xAtual] != 0:
                    
                for l in linhasLiquidasDeCodigo:
                                        
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                                            
                        labelExiste = 1
                        break
                                    
                    indiceLinhaDestino += 1
                                    
                return [indiceLinhaDestino, labelExiste]
                
        else:
                
            ZAtual = int(linhasLiquidasDeCodigo[indiceLinhaAtual][2][1]) - 1

                
            if variaveisZ[ZAtual] != 0:
                                
                for l in linhasLiquidasDeCodigo:
                                                    
                    if l[0] == linhasLiquidasDeCodigo[indiceLinhaAtual][6]:
                                                        
                        labelExiste = 1
                        break
                                                
                    indiceLinhaDestino += 1
                    
                return [indiceLinhaDestino, labelExiste]
            
    return [indiceLinhaAtual , 2]
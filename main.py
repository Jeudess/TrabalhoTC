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
labelExiste = 2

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
    
    
    # Operaçoes com IF ----------------------------------------------
    indiceLinhaAtual , labelExiste = OperacoesComIF(linhasLiquidasDeCodigo, indiceLinhaAtual, variavelY, variaveisX, variaveisZ)
    
    if labelExiste == 1:
        continue
    
    if labelExiste == 0:
        break
    
    
    
    indiceLinhaAtual += 1
    print("-----------------------------------------------------------------")
    print()
    
    
print("Y: ",variavelY)
print("Variaveis X: ", variaveisX)
print("Variaveis Z: ", variaveisZ)



# Testar o programa
# Falta Organizar os prints e partes do codigo em arquivos
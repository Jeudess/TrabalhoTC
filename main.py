from leitor import *
from computacao import *

print("-> Selecione o programa que deseja ler\n   digite o número dele: \n")

# Essa Função ler todos os programas que estão na Programas
# e retorna uma list com o nome deles
programas = LerProgramas()

# Seleciona o programa
while(True):
    programaSelecionado = int(input("\nDigite o numero: "))
    
    
    if isinstance(programaSelecionado, int) and programaSelecionado <= len(programas) and programaSelecionado >= 1:
        break
    
    print("Digite um número de um programa: ")

print("\nPrograma selecionado: ",programas[int(programaSelecionado) - 1])

print("\nDeseja printar a computação das Snapshots?")
printarSnapshot = int(input("Digite 1 para sim ou 0 para não: "))

# Essa função vai colocar as variaveis x em uma list e vai separar as linhas do programa em uma 
# list com as linhas em formato de STR assim '[-] Y = Y + 1'
variaveisX , linhasBrutasDeCodigo = IniciaXeLinhasBrutas(programas,programaSelecionado)

# Essa função vai separar as linhas do programa em uma 
# list com as linhas nesse formato ['[-]', 'Y', '=', 'Y', '+', '1'], assim transformando as
# linhas brutas de codigo em linhas liquidas de codigo, que são masi faceis de trabalhar
linhasLiquidasDeCodigo = IniciaLinhasLiquidas(linhasBrutasDeCodigo)

# Essa função vai contar a quantidade de variaveis z no codigo e criar um vetor 
# com a quantidade de z iniciados como 0 , assim, 3 Zs -> [0, 0, 0]
variaveisZ = IniciaZ(linhasLiquidasDeCodigo)

# Inicia a variavel Y como 0
variavelY = 0
    
    
# Esse indice serve para iterar na etapa de computação e para finalizar o while da computação 
indiceLinhaAtual = 0

# Esse label serve na computação de linhas com if , ele tem 3 valores possiveis 0, 1 e 2
# se ele for 0 então a operação if mandou ele para um label que nao esta no programa, para encerrar, tipo [E]
# se ele for 1 entao o programa mandou ele para um label que existe no programa
# se ele for 2 ele estava em uma instrução que não era if e o programa continua
labelExiste = 2

print("\nVariáveis no inicio: ")
print("Variável Y: ", variavelY)
print("Variáveis X: ", variaveisX)
print("Variáveis Z: ", variaveisZ)

print("\n----------------------")
print("Código do programa: ")

for l in linhasBrutasDeCodigo:
    print(l)
    
print("----------------------")

print("\n\nIniciando computação do código: \n\n")

while(indiceLinhaAtual < len(linhasLiquidasDeCodigo)):
    
    if printarSnapshot == 1:
        print("-----------------------------------------------------------------")
        print(f"Linha Atual: {indiceLinhaAtual +1}) {linhasBrutasDeCodigo[indiceLinhaAtual + 1]}")
        print("Y: ",variavelY)
        print("Variaveis X: ", variaveisX)
        print("Variaveis Z: ", variaveisZ,"\n")
    
    
    # Operaçoes com Y -----------------------------------------------
    # nessa função ele faz operações de incremento e decremento de Y, tipo
    # [-] Y = Y + 1 e [-] Y = Y - 1 
    variavelY = OperacoesComY(linhasLiquidasDeCodigo, indiceLinhaAtual, variavelY, printarSnapshot)

    
    # Operaçoes com X -----------------------------------------------
    # nessa função ele faz operações de incremento e decremento de X, tipo
    # [-] X1 = X1 + 1 e [-] X1 = X1 - 1 
    variaveisX = OperacoesComX(linhasLiquidasDeCodigo, indiceLinhaAtual,variaveisX, printarSnapshot)
            
            
    
    # Operaçoes com Z -----------------------------------------------
    # nessa função ele faz operações de incremento e decremento de Z, tipo
    # [-] Z1 = Z1 + 1 e [-] Z1 = Z1 - 1 
    variaveisZ = OperacoesComZ(linhasLiquidasDeCodigo, indiceLinhaAtual, variaveisZ, printarSnapshot)
    
    
    # Operaçoes com IF ----------------------------------------------
    # Nessa função ele faz operações com IF, tipo
    # [-] IF X1 != 0 GOTO [A]
    indiceLinhaAtual , labelExiste = OperacoesComIF(linhasLiquidasDeCodigo, indiceLinhaAtual, variavelY, variaveisX, variaveisZ,)
    
    # Caso ele tenha entrado no if e achou um label no programa
    if labelExiste == 1:
        if printarSnapshot == 1:
            print("-----------------------------------------------------------------")
            print()
        continue
    
    # Caso ele tenha entrado no if e o label nao estava no programa, tipo [E], ai ele encerra
    if labelExiste == 0:
        if printarSnapshot == 1:
            print("-----------------------------------------------------------------")
            print()
        break
    
    
    # Passa pra proxima linha do codigo, caso nao tenha entrado em nennhum dos if de labelExite
    indiceLinhaAtual += 1
    if printarSnapshot == 1:
        print("-----------------------------------------------------------------")
        print()
    
print("Computação finalizada")

# Prints finais
print("\n\nY: ",variavelY)
print("Variaveis X: ", variaveisX)
print("Variaveis Z: ", variaveisZ)



# Testar o programa
# Falta Organizar os prints e partes do codigo em arquivos
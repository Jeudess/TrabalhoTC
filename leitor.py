import os

# Essa Função ler todos os programas que estão na Programas
# e retorna uma list com o nome deles
def LerProgramas() -> list:
    programas = []
    contador = 1

    print("Selecione o programa que deseja ler\n")

    for programa in os.listdir("Programas"):
        programas.append(programa)
    
        print(f"{contador}) {programa}")
        contador += 1
        
    return programas


# Essa função vai colocar as variaveis x em uma list e vai separar as linhas do programa em uma 
# list com as linhas em formato de STR assim '[-] Y = Y + 1'
def IniciaXeLinhasBrutas(programas: list, programaSelecionado: int) -> list[list[int] , list[str]]:
    
    variaveisX = []
    linhasBrutasDeCodigo = []
    
    with open(f"Programas/{programas[int(programaSelecionado) - 1]}", "r") as programaAtual:
        linhasBrutasDeCodigo = programaAtual.readlines()
        print(linhasBrutasDeCodigo)
        print("\n")

        variaveisX = linhasBrutasDeCodigo[0].split()
    
        variaveisX = list(map(int,variaveisX))

    
        print(variaveisX)
        
        return [variaveisX, linhasBrutasDeCodigo]
    
    
# Essa função vai separar as linhas do programa em uma 
# list com as linhas nesse formato ['[-]', 'Y', '=', 'Y', '+', '1'], assim transformando as
# linhas brutas de codigo em linhas liquidas de codigo, que são masi faceis de trabalhar   
def IniciaLinhasLiquidas(linhasBrutasDeCodigo: list) -> list:
    
    linhasLiquidasDeCodigo = []
    
    for linha in linhasBrutasDeCodigo[1:]:
        print(linha.split(),"\n\n")
        linhasLiquidasDeCodigo.append(linha.split())
        
    return linhasLiquidasDeCodigo


# Essa função vai contar a quantidade de variaveis z no codigo e criar um vetor 
# com a quantidade de z iniciados como 0 , assim, 3 Zs -> [0, 0, 0]
def IniciaZ(linhasLiquidasDeCodigo: list) -> list:
    
    tamanhoVetorDeZs = 0
    zContados = []
    variaveisZ = []

    for linha in linhasLiquidasDeCodigo:
    
        if linha[1][0] == "Z":
        
            if linha[1] not in zContados:
                zContados.append(linha[1])
                tamanhoVetorDeZs += 1
        
    while(tamanhoVetorDeZs > 0):
        variaveisZ.append(0)
        tamanhoVetorDeZs -= 1


    print(variaveisZ)
    return variaveisZ
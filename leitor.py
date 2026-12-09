import os

def LerProgramas() -> list:
    programas = []
    contador = 1

    print("Selecione o programa que deseja ler\n")

    for programa in os.listdir("Programas"):
        programas.append(programa)
    
        print(f"{contador}) {programa}")
        contador += 1
        
    return programas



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
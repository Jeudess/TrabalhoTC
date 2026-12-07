import os

programas = []


print("Selecione o programa que deseja ler\n")

for programa in os.listdir("Programas"):
    programas.append(programa)
    
    print(programa)
    
    

programaSelecionado = input("\nDigite o numero: ")

print(programas[int(programaSelecionado) - 1])

#----------------------------
print("\n\n-----------------------\n\n")

for programa in os.listdir("Programas"):
    print(programa)
    with open(f"Programas/{programa}", "r") as codigo:
        print(codigo.readlines())



print(programas)


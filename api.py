
def funcao1(decimal):
    binario = ""
    while decimal > 0:  
        resto = decimal % 2
        binario = str(resto) + binario
        decimal = decimal // 2
    return binario

def funcao2(decimal):
    hexadecimal = ""
    while decimal > 0:  
        resto = decimal % 16
        if resto < 10:
            hexadecimal = str(resto) + hexadecimal
        else:
            hexadecimal = chr(ord('A') + resto - 10) + hexadecimal
        decimal = decimal // 16
    return hexadecimal


def funcao3(decimal):
    octal = ""
    while decimal > 0:  
        resto = decimal % 8
        octal = str(resto) + octal
        decimal = decimal // 8
    return octal



def a():
    while True:
        print("Menu:")
        print("1 - Decimal para binário")
        print("2 - Decimal para hexadecimal")
        print("3 - Decimal para Octal")
        print("4 - Informações do projeto")
        print("5 - Sair")
     
        escolher = int(input("Escolha uma opção "))
        
        if escolher == 1:
            decimal = int(input("Escreva um numero decimal: "))
            print("Binário" , funcao1(decimal))
        elif escolher == 2:
            decimal = int(input("Escreva um numero decimal: "))
            print("Hexadecimal" , funcao2(decimal))
        elif escolher == 3:
            decimal = int(input("Escreva um numero decimal: "))
            print("Octal" , funcao3(decimal))
        elif escolher ==  4:
            print("Curso: Análise e desenvolvimento de sistemas")
            print("Componentes do grupo: Alessandro Medeiros Alves, Luiz Gustavo Uchoa, Julio Cesar Lopes, Gustavo França Umbelino, Kayky")
            print("Disciplinas envolvidas: Programação de computadores e Organização e arquitetura de Computadores")
            print("Versão do aplicativo: Visual Studio Code 1.8, Linguagem Python 3.11.2 64-bit ")
        elif escolher == 5:
            print("Bye Bye")
            break
        else:
            print("Escolha incorreta, escolha alguma das alternativas acima")
a()
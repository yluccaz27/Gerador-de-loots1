def somar(n1,n2):
    return n1 + n2

def subtrair(n1,n2):
    return n1-n2

def multi(n1,n2):
    return n1 * n2

def div(n1,n2):
    return n1/n2

def rest(n1,n2):
    return n1 % n2 


print("-" * 50)
print("-" * 10, "Calculadora V1.0", "-" * 10)
print("-"*50)
while operador != "000":
    operador = input("(Digite 000 para sair)\nSelecione seu operador:\n +\n -\n *\n /\n %\n Cos\n Sen\n")
    n1 = int(input("Digite o primeiro n: "))
    n2 = int(input("Digite o segundo n: "))

    if operador == "+":
        resultado =  somar(n1,n2)
        print(f"O resultado de {n1} + {n2} é {resultado}")
    elif operador == "-":
        resultado = subtrair(n1,n2)
        print(f"O resultado de {n1} - {n2} é {resultado}")
    elif operador == "*":
        resultado = multi(n1,n2)
        print(f"O resultado de {n1} * {n2} é {resultado}")
    elif operador == "/":
        resultado = div(n1, n2)
        print(f"O resultado de {n1} / {n2} é {resultado}")
    elif operador == "%":
        resultado = rest(n1,n2)
        print(f"O resultado de {n1} % {n2} é {resultado}")
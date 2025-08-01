def evaluar_numero(numero):
    if numero == 10:
        print("El número ingresado es 10")
    elif numero == 7:
        print("Se ha ingresado un comodín")
    elif numero % 2 == 0:
        print("El número ingresado es par")
    else:
        print("El número ingresado es impar")

# Función principal
def main():
    try:
        entrada = int(input("Ingrese el número a evaluar: "))
        evaluar_numero(entrada)
    except ValueError:
        print("Error: Debe ingresar un número entero válido.")

# Llamar a la función principal
if __name__ == "__main__":
    main()
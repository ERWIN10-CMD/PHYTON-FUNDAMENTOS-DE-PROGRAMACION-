def decimal_a_binario(numero):
    return [int(bit) for bit in bin(numero)[2:]]

numero_decimal = int(input("Introduce un número en base 10: "))

binario = decimal_a_binario(numero_decimal)
print(f"El número {numero_decimal} en binario es: ", *binario, sep="")

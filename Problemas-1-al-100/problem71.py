def main():

    respuesta = 0
    limite = 1000000

    fraccion = 3 / 7
    diferencia = 1 # Dado que todas las fracciones son menores que 1, podemos establecer como valor por defecto: 1

    b = 1

    while b <= limite:

        # Según la sucesión de Farey (una sucesión que lista fracciones irreducibles), dos fracciones irreducibles,
        # (a/b) y (c/d), son vecinos (los dos están de ladito :3), si y sólo si:
        # a * d - b * c = 1
        if (3 * b - 1) % 7 == 0:

            a = (3 * b - 1) // 7
            vecino = a / b

            d = fraccion - vecino

            if diferencia > d:

                diferencia = d
                respuesta = a

        b += 1

    # Sólo se incluye el numerador de la fracción que está al lado de 3/7
    print(respuesta)

main()
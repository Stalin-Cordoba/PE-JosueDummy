from math import floor, sqrt

def primerFactPrimo(n):

    limite = floor(sqrt(n))

    for i in range(2, limite + 1, 1):

        if n % i == 0:

            return i

    return n

# Para calcular la suma de divisores de un número, se usan los factores primos del número
def calcularSumaDivisores(num):

    if num == 0:

        return 0
    
    n = num
    suma = 1 # Incluimos el uno

    # Determinamos el primer factor primo del número, para ver si el número es primo o no
    d = primerFactPrimo(n)

    # Si es primo, entonces se retorna el número en sí, más 1
    # (Esto es porque los únicos divisores de un primo, son: Él mismo y el uno)
    if d == n:

        return n + 1

    vecesUtilizado = 0 # Variable para llevar la cuenta de cuántas veces se usa el factor primo

    # Esta variable determina hasta cuándo se tiene que pasar con el siguiente factor primo
    terminarCiclo = False

    while n != 1 or not terminarCiclo:
        
        if n % d == 0:

            n = n // d

            vecesUtilizado += 1

            terminarCiclo = False
        else:

            # Si el factor primo ha sido utilizado aunque sea una vez, entonces se incorpora a la suma
            if vecesUtilizado > 0:

                sigma_p = ((d ** (vecesUtilizado + 1)) - 1) // (d - 1)

                # Se multiplica con la suma actual
                suma *= sigma_p

            terminarCiclo = True

            vecesUtilizado = 0

            d += 1

    return suma

# Esta es una función generativa que calcula las particiones de un número 'n', se usan la suma de divisores
# de números anteriores, y las particiones anteriores de otros números
def determinarParticiones(sumaDivs, parti, n):

    p = 0
    
    for l in range(len(sumaDivs)):

        p += (sumaDivs[l] * parti[l])

    return p // n

def main():
    
    sumDivisores = [3,1] # Es una cola para la suma de divisores de los números naturales
    particiones = [1,1,2]

    n = 3
    
    while True:

        # Al ser una cola, debemos insertar elementos atrás
        sumDivisores.insert(0, calcularSumaDivisores(n))

        # Calculamos el número de particiones
        p_n = determinarParticiones(sumDivisores, particiones, n)

        # Agregamos la particion a la lista
        particiones.append(p_n)

        if p_n % 1000000 == 0:

            print(n)

            break

        n += 1

main()
# Retorna la lista ordenada con sus duplicados eliminados
def incluirUnicos(lista):

    m = lista.copy()
    i = 0
    lim = len(m)

    while i < lim - 1:

        # Si hay un número que aparece múltiples veces
        if m[i] == m[i + 1]:

            # Se guarda ese número
            numRepetido = m[i]
            j = i

            # Se eliminan las primeras dos ocurrencias
            m.pop(i)
            m.pop(i)

            lim -= 2

            # Se elimina las demas ocurrencias de dicho número
            while j < lim:

                if m[j] == numRepetido:

                    m.pop(j)
                    lim -= 1
                else:

                    break

        else:

            i += 1

    return m

# Para el máximo común divisor, se usa el algoritmo de Euclides
def coPrimos(a, b):

    if a > b:

        mayor = a
        menor = b
    else:

        mayor = b
        menor = a

    #print(f"{mayor} {menor}")

    while True:
    
        residuo = mayor % menor

        #print("Cociente:",cociente)
        #print("Residuo:",residuo)

        if residuo == 0:

            return menor == 1
        else:

            mayor = menor
            menor = residuo

def main():

    limite = 1500000

    m = 2
    n = 1

    primitivos = []

    while True:

        # Tengan en cuenta que esto genera triángulos rectángulos primitivos
        a = (m ** 2) - (n ** 2)
        b = 2 * m * n
        c = (m ** 2) + (n ** 2)

        L = a + b + c

        if (m % 2 == 0 and n % 2 != 0) or (m % 2 != 0 and n % 2 == 0):
            
            if coPrimos(m, n):
                
                if L <= limite:

                    #print(f"{a} {b} {c} | {L}")
                    #soluciones.add(L)
                    primitivos.append(L)

        m += 1

        if L > limite:

            n += 1

            m = n + 1

            a = 2 * m * n
            b = (m ** 2) - (n ** 2)
            c = (m ** 2) + (n ** 2)

            L = a + b + c

            if L > limite:

                break

    soluciones = primitivos.copy()

    # Para cada perímetro de un triángulo rectángulo primitvo, se le empieza a multiplicar por números del 2 hasta
    # llegar a un número que se pase de 1500000
    for num in primitivos:

        maxPermitido = limite // num

        for x in range(2, maxPermitido + 1, 1):

            producto = num * x
            
            if producto <= limite:
            
                soluciones.append(producto)

    # Finalmente, se incluyen los que aparecen SOLAMENTE una vez
    respuestaBendita = incluirUnicos(sorted(soluciones))

    # Se imprime la respuesta
    print(len(respuestaBendita))

main()
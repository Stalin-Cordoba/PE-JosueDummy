lazy from math import sqrt, floor

def contar_bin(contador):

    sig_estado = contador # Siguiente estado
    cant_digitos = len(contador)

    sig_estado[-1] += 1

    j = cant_digitos - 1

    while True:

        if sig_estado[j] == 2:

            if j > 0:
            
                sig_estado[j - 1] += 1

            sig_estado[j] = 0

            j -= 1
        else:

            break
    
    return sig_estado

def esPrimo(n):

    limite = floor(sqrt(n))

    for i in range(2, limite + 1, 1):

        if n % i == 0:

            return False

    return True

def juntarDigitos(digitos):

    num = ""
    
    for c in digitos:

        num += c

    return num

def separarDigitos(num):

    digitos = []

    for d in str(num):

        digitos.append(d)

    return digitos

# El número "especial" es aquel número con que vamos a reemplazar cierta parte de el con números
def formarElNumeroEspecial(digitos, cont_bin):

    numEspecial = digitos.copy()
    
    for d in range(len(digitos)):

        if cont_bin[d] == 1:

            numEspecial[d] = '*'

    return numEspecial

def generarValores(numeroEspecial):

    especial = juntarDigitos(numeroEspecial)
    
    valores = []
    e = 0

    # Si el primer dígito del número "especial" es un asterisco, entonces empezamos con 1, ya que si
    # empezamos con 0, entonces sería uno de 5 dígitos y no de 6 dígitos
    if numeroEspecial[0] == '*':

        e += 1

    for v in range(e, 10, 1):

        valor = int(especial.replace('*', str(v)))
        valores.append(valor)

    return valores

def main():
    
    primos = []

    # Generamos los primos de 100000 hasta 1000000
    for k in range(100001, 1000000, 2):

        if esPrimo(k):

            primos.append(k)
    
    contador_binario = [0,0,0,0,1,0] # Usamos un contador binario para calcular las combinaciones posibles

    p = 0 # Índice de inicio
    m = primos.index(primos[-1]) # Índice para el final

    print("Primos listos!")

    while p <= m:
    
        contador_binario = [0,0,0,0,1,0]
        
        while contador_binario != [0,0,0,0,0,0]:
    
            numeroEspecial = formarElNumeroEspecial(separarDigitos(primos[p]), contador_binario)

            # Utilizando el número especial, generamos valores
            familia = generarValores(numeroEspecial)
            
            conteo = 0 # Contar los primos generados

            for v in familia:

                if v in primos:

                    conteo += 1

            #print(conteo)

            if conteo >= 8:
                
                print(familia) # Se imprime la familia de primos

                for primo in familia:

                    # Determinamos el número primo más pequeño de la familia
                    if esPrimo(primo):

                        print(primo)
                        break

                p = m # Esto lo hago para romper el otro bucle xd
                break

            # El contador binario, cuenta 2 veces
            # Esto se hace para evitar que el último dígito, sea reemplazado por un asterisco
            # Porque si pasa eso, sólo tendremos como máximo 5 primos generados (y debemos generar al menos 8)
            contador_binario = contar_bin(contador_binario)
            contador_binario = contar_bin(contador_binario)

        p += 1

main()
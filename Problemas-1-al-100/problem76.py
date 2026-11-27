# NOTA: Esta es una función recursiva! (Shoutout a: comocomocomocomo)
# Se usa para que los números a utilizar, se puedan expresar en números más pequeños
def combinaciones(obje, i, numeritos):
    
    # Si llegamos a 1, entonces retornamos 1 (xd)
    if i == 0:

        return 1
    else:

        resultado = 0

        while obje >= 0:

            # Para calcular las combinaciones totales, se calculan primero las combinaciones de números pequeños
            # Esto se hace para calcular las combinaciones de números más grandes
            resultado = resultado + combinaciones(obje, i - 1, numeritos)
            obje = obje - numeritos[i]

        return resultado

def main():

    objetivo = 100
    numeros_disp = []

    for i in range(1, objetivo, 1):

        numeros_disp.append(i)
    
    cant = combinaciones(objetivo, objetivo - 2, numeros_disp)
    print(cant)

main()
def fact(num):

    producto = 1

    for i in range(num, 0, -1):

        producto *= i

    return producto

def main():

    cant_digitos = 9
    
    # Se calcula cada combinación
    for v in range(1, fact(cant_digitos) + 1, 1):

        # Como nos piden encontrar la cadena máxima, entonces tenemos que empezar con 6, para que
        # que en los nodos externos puedan ser: 6, 7, 8, 9 y 10
        # (El 10 debe ser nodo externo, porque sino se formará una cadena de 17 dígitos, pero el problema
        # dice que la cadena debe ser de 16 dígitos)
        respuesta = [6]
        
        digitos = [1,2,3,4,5,7,8,9,10]
        
        objetivo = v # El valor actual
        suma = 0
    
        for n in range(cant_digitos - 1, -1, -1):

            i = 0
            while True:

                # Para el i-esimo dígito, se calculan las combinaciones totales para el resto de espacios sin dígitos
                # Si la suma no llega al objetivo establecido, se sigue con el siguiente dígito
                suma += fact(n)

                if suma >= objetivo:

                    suma -= fact(n)
                    break
                else:

                    i += 1

            respuesta.append(digitos[i])
            digitos.pop(i) # Una vez utilizado un dígito, se quita del arreglo

        # Se verifica si el nodo externo del primer nodo, es el más pequeño
        if (respuesta[0] < respuesta[3]) and (respuesta[0] < respuesta[5]) and (respuesta[0] < respuesta[7]) and (respuesta[0] < respuesta[9]):
        
            nodo1 = [respuesta[0], respuesta[1], respuesta[2]]
            nodo2 = [respuesta[3],respuesta[2],respuesta[4]]
            nodo3 = [respuesta[5],respuesta[4],respuesta[6]]
            nodo4 = [respuesta[7],respuesta[6],respuesta[8]]
            nodo5 = [respuesta[9],respuesta[8],respuesta[1]]

            # Si la suma de todos los nodos son iguales, entonces imprimimos el conjunto solución
            if sum(nodo1) == sum(nodo2) and sum(nodo2) == sum(nodo3) and sum(nodo3) == sum(nodo4) and sum(nodo4) == sum(nodo5):

                print(f"{nodo1},{nodo2},{nodo3},{nodo4},{nodo5}")

main()
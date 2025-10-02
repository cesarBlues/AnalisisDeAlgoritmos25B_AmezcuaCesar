def mergeSort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    mitadIzq = arr[:mid]
    mitadDer = arr[mid:]

    izqOrdenada = mergeSort(mitadIzq)
    derOrdenada = mergeSort(mitadDer)

    return merge(izqOrdenada, derOrdenada)

def merge(izquierda, derecha):
    result = []
    i = j = 0

    while i < len(izquierda) and j < len(derecha):
        if izquierda[i] < derecha[j]:
            result.append(izquierda[i])
            i += 1
        else:
            result.append(derecha[j])
            j += 1

    result.extend(izquierda[i:])
    result.extend(derecha[j:])
    
    return result

# Prueba del algoritmo
arr = [38, 27, 43, 3, 9, 82, 10]
arrOrdenado = mergeSort(arr)
print(f'Arreglo ordenado: {arrOrdenado}')
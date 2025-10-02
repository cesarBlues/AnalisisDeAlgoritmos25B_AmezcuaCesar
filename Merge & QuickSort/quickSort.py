def quickSort(arreglo):
    # Caso base: listas de 0 o 1 elementos ya están ordenadas
    if len(arreglo) <= 1:
        return arreglo

    # Selecciona el pivote (aquí usamos el elemento central)
    pivote = arreglo[len(arreglo) // 2]
    
    # Elementos menores al pivote
    izquierda = [x for x in arreglo if x < pivote]
    # Elementos iguales al pivote
    centro = [x for x in arreglo if x == pivote]
    # Elementos mayores al pivote
    derecha = [x for x in arreglo if x > pivote]

    # Llamadas recursivas
    return quickSort(izquierda) + centro + quickSort(derecha)

# Ejemplo de uso:
arreglo = [7, 38, 27, 43, 3, 9, 82, 10]
arregloOrdenado = quickSort(arreglo)
print("Arreglo ordenado:", arregloOrdenado)
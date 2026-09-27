def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    # Divisão (O log n)
    meio = len(arr) // 2
    esquerda = merge_sort(arr[:meio])
    direita = merge_sort(arr[meio:])

    # Conquista/Combinação (O n)
    return merge(esquerda, direita)

def merge(esq, dir):
    resultado = []
    i = j = 0

    while i < len(esq) and j < len(dir):
        if esq[i] < dir[j]:
            resultado.append(esq[i])
            i += 1
        else:
            resultado.append(dir[j])
            j += 1
    
    resultado.extend(esq[i:])
    resultado.extend(dir[j:])
    return resultado

# Teste
lista = [38, 27, 43, 3, 9, 82, 10]
print(merge_sort(lista))
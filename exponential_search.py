import timeit

# 1. Algoritmos Corrigidos
def binary_search(nums, n, lo=0, hi=None):
    if hi is None:
        hi = len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == n:
            return mid
        elif nums[mid] < n:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def exponential_search(arr, target):
    n = len(arr)
    if n == 0:
        return -1
    if arr[0] == target:
        return 0
        
    i = 1
    # Multiplica por 2 enquanto estiver dentro do limite e for menor que o alvo
    while i < n and arr[i] <= target:
        i *= 2
        
    # Passa o limite correto para a busca binária
    return binary_search(arr, target, i // 2, min(i, n - 1))

# 2. Configurando o Cenário de Teste
# Criamos uma lista com 1 milhão de elementos
lista_gigante = list(range(1, 1000000))

# Cenário A: Elemento muito próximo do INÍCIO da lista
target_inicio = 50 

# Cenário B: Elemento muito próximo do FINAL da lista
target_final = 990000 

# 3. Função para executar os testes
def rodar_benchmark():
    print("--- Teste 1: Elemento no INÍCIO da lista ---")
    tempo_bin_inicio = timeit.timeit(lambda: binary_search(lista_gigante, target_inicio), number=10000)
    tempo_exp_inicio = timeit.timeit(lambda: exponential_search(lista_gigante, target_inicio), number=10000)
    
    print(f"Binary Search:      {tempo_bin_inicio:.5f} segundos")
    print(f"Exponential Search: {tempo_exp_inicio:.5f} segundos")
    
    print("\n--- Teste 2: Elemento no FINAL da lista ---")
    tempo_bin_final = timeit.timeit(lambda: binary_search(lista_gigante, target_final), number=10000)
    tempo_exp_final = timeit.timeit(lambda: exponential_search(lista_gigante, target_final), number=10000)
    
    print(f"Binary Search:      {tempo_bin_final:.5f} segundos")
    print(f"Exponential Search: {tempo_exp_final:.5f} segundos")

# Roda a comparação
rodar_benchmark()
import timeit

# 1. A base de tudo: Busca Binária
def binary_search(nums, target, lo, hi):
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# 2. O algoritmo Híbrido (Smart Exponential Search)
def smart_exponential_search(arr, target):
    n = len(arr)
    if n == 0:
        return -1
        
    mid = n // 2
    
    # Acertamos exatamente no meio de primeira?
    if arr[mid] == target:
        return mid
        
    # CASO 1: O alvo está na PRIMEIRA METADE (Esquerda)
    elif target < arr[mid]:
        if arr[0] == target:
            return 0
            
        i = 1
        limite_superior = mid - 1
        
        # Exponential Search tradicional (da esquerda pra direita)
        while i <= limite_superior and arr[i] <= target:
            i *= 2
            
        lo = i // 2
        hi = min(i, limite_superior)
        return binary_search(arr, target, lo, hi)
        
    # CASO 2: O alvo está na SEGUNDA METADE (Direita)
    else:
        if arr[n - 1] == target:
            return n - 1
            
        jump = 1
        limite_inferior = mid + 1
        
        # Reverse Exponential Search (da direita pra esquerda)
        while limite_inferior <= (n - 1 - jump) and arr[n - 1 - jump] >= target:
            jump *= 2
            
        lo = max(limite_inferior, n - 1 - jump)
        hi = n - 1 - (jump // 2)
        return binary_search(arr, target, lo, hi)

# --- FUNÇÕES APENAS PARA COMPARAÇÃO ---
def standard_binary_search(nums, target):
    return binary_search(nums, target, 0, len(nums) - 1)

def standard_exponential_search(arr, target):
    n = len(arr)
    if n == 0: return -1
    if arr[0] == target: return 0
    i = 1
    while i < n and arr[i] <= target:
        i *= 2
    return binary_search(arr, target, i // 2, min(i, n - 1))

# --- BENCHMARK (TESTE DE PERFORMANCE) ---
lista_gigante = list(range(1, 1000000))
target_inicio = 50       # Muito perto do começo
target_final = 999950    # Muito perto do final

print("--- Teste 1: Elemento no INÍCIO da lista ---")
print(f"Binary normal:      {timeit.timeit(lambda: standard_binary_search(lista_gigante, target_inicio), number=10000):.5f}s")
print(f"Exponential normal: {timeit.timeit(lambda: standard_exponential_search(lista_gigante, target_inicio), number=10000):.5f}s")
print(f"Smart Híbrido:      {timeit.timeit(lambda: smart_exponential_search(lista_gigante, target_inicio), number=10000):.5f}s")

print("\n--- Teste 2: Elemento no FINAL da lista ---")
print(f"Binary normal:      {timeit.timeit(lambda: standard_binary_search(lista_gigante, target_final), number=10000):.5f}s")
print(f"Exponential normal: {timeit.timeit(lambda: standard_exponential_search(lista_gigante, target_final), number=10000):.5f}s")
print(f"Smart Híbrido:      {timeit.timeit(lambda: smart_exponential_search(lista_gigante, target_final), number=10000):.5f}s")
import math

def e_primo(n):
    if n < 2: return False
    # O loop roda apenas até a raiz quadrada de n
    for i in range(2, int(math.sqrt(n)) + 1):
        print(range(2, int(math.sqrt(n)) + 1))
        print(int(math.sqrt(n)))
        if n % i == 0:
            print(n,i)
            return False
    return True

print(e_primo(5))
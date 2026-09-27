#encontrar a maior substing que repita numeros pares 3 vezes

def subStringPar(ls: str) -> int:
    l, r = 0, 0
    counter = {}
    _max = 0
    
    while r < len(ls):
        # Adiciona o caractere atual da direita ao contador
        if ls[r] in counter:
            counter[ls[r]] += 1 
        else:
            counter[ls[r]] = 1
            
        # Se for um número par e a contagem dele passar de 3, 
        # encolhemos a janela pela esquerda até a contagem voltar a 3
        while ls[r] in '02468' and counter[ls[r]] > 3:
            counter[ls[l]] -= 1
            l += 1
            
        # Atualiza o tamanho máximo
        _max = max(_max, r - l + 1)
        
        # Avança o ponteiro da direita
        r += 1
        
    return _max

test = '114343549781349931612345'
print(subStringPar(test))
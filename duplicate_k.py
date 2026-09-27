from collections import defaultdict

def dedupListDist(l: list[int] , k: int) -> bool:
    map = defaultdict(list)
    fleg = False
    for i,v in enumerate(l):
        if map.get(v):
            map[v][0] += 1
            map[v][2] = i - map[v][1]
            map[v][1] = i
        else:
            map[v] = [1,i,0]
        if map[v][2] <= k and map[v][0]>1:
            fleg = True
            break
    return fleg

def dedupListDist2(l: list[int] , k: int) -> bool:
    memoria = {} 
    for i, v in enumerate(nums):
        if v in memoria:
            if i - memoria[v] <= k:
                return True 
        memoria[v] = i
    return False


nums = [1,2,3,1,2,3,2]
k = 2

print(dedupListDist2(nums,k))
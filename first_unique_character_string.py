def first_character(s:str) -> int:
    ferq = {}
    for i in s:
        if ferq.get(i):
            ferq[i] +=1
        else:
            ferq[i] = 1

    for x,y in enumerate(s):
        if ferq[y] == 1:
            return x
    return -1
        

s = 'leetcode'
y = 'loveleetcode'
a = 'aabb'

print(first_character(s))
print(first_character(y))
print(first_character(a))

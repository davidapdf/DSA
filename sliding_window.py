def maximumLengthSubstring(s: str) -> int:
    l, r = 0, 0
    _max = 1
    counter = {}

    counter[s[0]] = 1

    while r < len(s) -1:
        r+=1
        if counter.get(s[r]):
            counter[s[r]] += 1
        else:
            counter[s[r]] = 1

        while counter[s[r]] == 3:
            counter[s[l]] -= 1
            l += 1
        _max = max(_max, r-l+1)
    
    return _max

sting = "ABC AABBCC ABCABCACB ABBCACB"

print(maximumLengthSubstring(sting))

def v2MaximumLengthSub(s: str) -> int:
    l,r = 0,0
    counter = {}
    _max = 0
    while r < len(s):
        if s[r] in counter:
            counter[s[r]] += 1
        else:
            counter[s[r]] = 1
        while counter[s[r]] == 3:
            counter[s[l]] -= 1
            l +=1
        _max = max(_max,r -l +1)
        r+=1
    return _max

print(v2MaximumLengthSub(sting))
S = 'acesescepuntext'
A = ['text', 'aces', 'an', 'care', 'escep', 'un', 'simplu']
l = len(S)

c = 0
for a in A:
    n = len(a)
    for i in range(l - n + 1):
        print(S[i:i+n])
        if S[i:i+n] == a:
            c += 1
            break
print(c)

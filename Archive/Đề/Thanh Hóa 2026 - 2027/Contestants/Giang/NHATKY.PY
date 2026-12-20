import bisect
#n = [-2, 3, 3, -1, 5, 5, 1]
#l = len(n)
inp = open('NHATKY.INP', 'r').read().split('\n')
l = int(inp[0])
n = list(map(int, inp[1].split()))


N = sorted(n)
p = bisect.bisect_left(N, 0)
P = sum(N[p:]) # positive

R = 1 # records | Giá trị ban đầu được tính vì không có giá trị trước nó
for i in range(1, l):
    if n[i] > max(n[:i]): R += 1

L = [] # longest
q = 0
for j in range(1, l):
    if n[j - 1] > n[j]:
        L.append(len(n[q:j]))
        q = j
L.append(len(n[q:j]))


out = open('NHATKI.OUT', 'w')
out.writelines(str(P) + ' ')
out.writelines(str(R) + ' ')
out.writelines(str(max(L)) + ' ')
out.close()
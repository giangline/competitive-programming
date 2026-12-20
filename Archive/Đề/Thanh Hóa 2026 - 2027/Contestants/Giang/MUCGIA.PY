inp = open('MUCGIA.INP', 'r').read().split('\n')
inp_len = list(map(int, inp[0].split()))
n = inp_len[0]
q = inp_len[1]
a = list(map(int, inp[1].split()))
record = inp[2:]
r = []
for re in record:
    r.append(list(map(int, re.split())))
l = len(r)
L = [[0, 0] for _ in range(4)]


for i in range(l):
    for v in a:
        if r[i][0] <= v and r[i][1] >= v:
            L[i][0] += 1 # count
            L[i][1] += v # sum
print(L)


out = open('MUCGIA.OUT', 'w')
for val in L: out.writelines(str(val[0]) + ' ' + str(val[1]) + '\n')
out.close()
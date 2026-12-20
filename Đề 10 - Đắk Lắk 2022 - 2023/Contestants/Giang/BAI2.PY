inp = list(map(int, open('BAI2.INP', 'r').read().split()))
a = inp[3:]
N = inp[0]
K = inp[1]
B = inp[2]

e = (K // N) * sum(a)
u = (B - 1) % N 
o = sum(a[u : u + (K % N)])

with open('BAI2.OUT', 'w') as out: out.writelines(str(e + o))
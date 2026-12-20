n = list(map(int, open('BAI1.INP', 'r').read().split()))

def nt(n):
    for i in range(2, n):
        if n % i == 0: return False
    return True

P = []
for i in range(2, 1000):
    if nt(i): P.append(i)

N = 1000
dp = [-10000] * (N + 3)
dp[0] = 0
for x in P:
    for s in range(N, x - 1, -1):
        for k in range(1, 3):
            if (s >= k * x): dp[s] = max(dp[s], dp[s - x * k] + k)

with open('BAI1.OUT', 'w') as out:
    for n in n:
        out.writelines(str(dp[n]) + '\n')

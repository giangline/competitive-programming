import sys
sys.stdin = open('STR.INP', 'r')
sys.stdout = open('STR.OUT', 'w')
s = input()
s = s.replace('\n', '')
count = 0
for char in s: 
    if char not in '01': count += 1
print(count)
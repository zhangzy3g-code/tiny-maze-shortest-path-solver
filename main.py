import os
w = os.listdir('/input')[0]
n = iter(open('/input/' + w))
e = open('/output/' + w[:-2] + 'out', 'w')
for d in range(int(next(n))):
 t, b = map(int, next(n).split())
 k = ''.join(next(n) for i in range(t))
 h = {k.index('S'): 0}
 c = list(h)
 for j in c:
  for i in j + 1, j - 1, j + b + 1, j - b - 1:
   if i not in h and i in range(len(k)) and k[i]>'#':
    h[i] = h[j] + 1
    c.append(i)
 print(h.get(k.index('E'), -1), file=e)
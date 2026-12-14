
import os
import bisect
i = os.getenv('MAKEFUN_INPUT_DIR', '/input')
n = os.listdir(i)[0]
a = map(int, open(i + '/' + n).read().split())
f = open(os.getenv('MAKEFUN_OUTPUT_DIR', '/output') + '/' + n[:-2] + 'out', 'w')
for w in range(next(a)):
    n = []
    for v in map(next, [a] * next(a)):i = bisect.bisect_left(n, v);n[i:i + 1] = v,
    print(len(n), file = f)
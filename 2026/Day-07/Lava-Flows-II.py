import sys,math,cmath,random,os,time,psutil,hashlib
from heapq import heappush,heappop
from bisect import bisect_right,bisect_left
from collections import Counter,deque,defaultdict
from itertools import permutations,combinations
from io import BytesIO, IOBase
from decimal import Decimal,getcontext

process = psutil.Process(os.getpid())
BUFSIZE = 8192
class FastIO(IOBase):
    newlines = 0
    def __init__(self, file):
        self._file = file
        self._fd = file.fileno()
        self.buffer = BytesIO()
        self.writable = "x" in file.mode or "r" not in file.mode
        self.write = self.buffer.write if self.writable else None
    def read(self):
        while True:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            if not b:
                break
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines = 0
        return self.buffer.read()
    def readline(self):
        while self.newlines == 0:
            b = os.read(self._fd, max(os.fstat(self._fd).st_size, BUFSIZE))
            self.newlines = b.count(b"\n") + (not b)
            ptr = self.buffer.tell()
            self.buffer.seek(0, 2), self.buffer.write(b), self.buffer.seek(ptr)
        self.newlines -= 1
        return self.buffer.readline()
    def flush(self):
        if self.writable:
            os.write(self._fd, self.buffer.getvalue())
            self.buffer.truncate(0), self.buffer.seek(0)
class IOWrapper(IOBase):
    def __init__(self, file):
        self.buffer = FastIO(file)
        self.flush = self.buffer.flush
        self.writable = self.buffer.writable
        self.write = lambda s: self.buffer.write(s.encode("ascii"))
        self.read = lambda: self.buffer.read().decode("ascii")
        self.readline = lambda: self.buffer.readline().decode("ascii")
sys.stdin, sys.stdout = IOWrapper(sys.stdin), IOWrapper(sys.stdout)

# functions #
# MOD = 998244353
MOD = 10**9 + 7
RANDOM = random.randrange(1,2**62)
def gcd(a,b):
    while b:
        a,b = b,a%b
    return a
def lcm(a,b):
    return a//gcd(a,b)*b

II = lambda : int(sys.stdin.readline().strip())
LII = lambda : list(map(int, sys.stdin.readline().split()))
MI = lambda x : x(map(int, sys.stdin.readline().split()))
SI = lambda : sys.stdin.readline().strip()
SLI = lambda : list(map(lambda x:ord(x)-97,sys.stdin.readline().strip()))
LII_1 = lambda : list(map(lambda x:int(x)-1, sys.stdin.readline().split()))
LII_C = lambda x : list(map(x, sys.stdin.readline().split()))
MATI = lambda x : [list(map(int, sys.stdin.readline().split())) for _ in range(x)]

base = os.environ.get("CP_DIR", os.path.expanduser("~/CP"))
sys.stdin  = open(os.path.join(base, "input.txt"), "r")
sys.stdout = sys.stderr = open(os.path.join(base, "output.txt"), "w")

start = time.time()

def solve():

    L = []
    while True:
        L.append(SI())
        if not L[-1]:
            L.pop()
            break

    d = Counter()

    from fractions import Fraction
    def add(r, s, k):
        for u, c in s.items():
            r[u] = r.get(u, 0) + k*c

    eq = {}
    for i in L:
        w = i.split()
        r = Counter()
        if "at" in w or "from" in w:
            x, y = map(int, w[2 if "from" in w else 3].split(","))
            r[w[0]] += 1
            if "from" in w:
                r[w[4]] -= 1
            r["x"] -= x
            r["y"] -= y
        elif "between" in w:
            r[w[0]] += 2
            r[w[3]] -= 1
            r[w[5]] -= 1
        else:
            continue

        for v in [v for v in r if v in eq]:
            add(r, eq[v], -r[v])
        p = next((u for u in r if r[u] and u not in ("x", "y")), None)
        if p is None:
            continue
        r = {u: Fraction(c) / r[p] for u, c in r.items() if c}
        for q in eq.values():
            if p in q:
                add(q, r, -q[p])
        eq[p] = r

    r = eq["X"]
    print(f'{-r.get("x", 0)},{-r.get("y", 0)}')


    # print(d)
    return

solve()

print("\n\n\n########## Stats ##########")
print(f"Time Taken : {time.time()-start:.2f} s")
mem = process.memory_info().rss / 1e6
print(f"Memory Used : {mem:.2f} MB")
print('Hash Value : ',end='')
print(hashlib.md5(open(__file__, 'rb').read()).hexdigest())
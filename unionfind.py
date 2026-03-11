#!/usr/bin/env python3
"""Union-Find (disjoint set) with path compression and union by rank."""
import sys
class UF:
    def __init__(self, n): self.p, self.r = list(range(n)), [0]*n
    def find(self, x):
        while self.p[x] != x: self.p[x] = self.p[self.p[x]]; x = self.p[x]
        return x
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b: return False
        if self.r[a] < self.r[b]: a, b = b, a
        self.p[b] = a
        if self.r[a] == self.r[b]: self.r[a] += 1
        return True
    def connected(self, a, b): return self.find(a) == self.find(b)
    def components(self): return len(set(self.find(i) for i in range(len(self.p))))
if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    uf = UF(n)
    for line in sys.stdin:
        parts = line.split()
        if len(parts) == 2:
            a, b = int(parts[0]), int(parts[1])
            uf.union(a, b)
            print(f"union({a},{b}) → {uf.components()} components")

#!/usr/bin/env python3
"""unionfind - Disjoint set / union-find with path compression and rank."""

import sys, json

class UnionFind:
    def __init__(self):
        self.parent = {}
        self.rank = {}
        self.size = {}

    def make(self, x):
        if x not in self.parent:
            self.parent[x] = x
            self.rank[x] = 0
            self.size[x] = 1

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        self.make(x); self.make(y)
        rx, ry = self.find(x), self.find(y)
        if rx == ry: return False
        if self.rank[rx] < self.rank[ry]: rx, ry = ry, rx
        self.parent[ry] = rx
        self.size[rx] += self.size[ry]
        if self.rank[rx] == self.rank[ry]: self.rank[rx] += 1
        return True

    def connected(self, x, y):
        return self.find(x) == self.find(y)

    def components(self):
        groups = {}
        for x in self.parent:
            r = self.find(x)
            groups.setdefault(r, []).append(x)
        return groups

def cmd_demo(args):
    uf = UnionFind()
    pairs = []
    for a in args:
        if '-' in a:
            x, y = a.split('-', 1)
            pairs.append((x, y))
    for x, y in pairs:
        uf.make(x); uf.make(y)
        merged = uf.union(x, y)
        print(f"  union({x}, {y}) → {'merged' if merged else 'already connected'}")
    comps = uf.components()
    print(f"\n{len(comps)} components:")
    for root, members in sorted(comps.items(), key=lambda x: -len(x[1])):
        print(f"  {root}: {{{', '.join(sorted(members))}}}")

def cmd_connected(args):
    """Parse unions then check connectivity."""
    uf = UnionFind()
    queries = []
    for a in args:
        if '=' in a:
            x, y = a.split('=', 1)
            uf.make(x); uf.make(y); uf.union(x, y)
        elif '?' in a:
            x, y = a.split('?', 1)
            queries.append((x, y))
    for x, y in queries:
        uf.make(x); uf.make(y)
        c = uf.connected(x, y)
        print(f"  {x} {'≡' if c else '≢'} {y}")

def cmd_kruskal(args):
    """Minimum spanning tree via Kruskal's algorithm."""
    edges = []
    for a in args:
        parts = a.split(':')
        x, y = parts[0].split('-')
        w = float(parts[1]) if len(parts) > 1 else 1
        edges.append((w, x, y))
    edges.sort()
    uf = UnionFind()
    mst = []
    total = 0
    for w, x, y in edges:
        uf.make(x); uf.make(y)
        if uf.union(x, y):
            mst.append((x, y, w))
            total += w
    print(f"MST ({len(mst)} edges, weight {total}):")
    for x, y, w in mst:
        print(f"  {x} -- {y}  (weight {w})")

CMDS = {
    'demo': (cmd_demo, 'A-B C-D ... — union pairs and show components'),
    'connected': (cmd_connected, 'A=B C=D X?Y — union (=) then query (?)'),
    'kruskal': (cmd_kruskal, 'A-B:W C-D:W ... — minimum spanning tree'),
}

def main():
    if len(sys.argv) < 2 or sys.argv[1] in ('-h', '--help'):
        print("Usage: unionfind <command> [args...]")
        for n, (_, d) in sorted(CMDS.items()):
            print(f"  {n:12s} {d}")
        sys.exit(0)
    cmd = sys.argv[1]
    if cmd not in CMDS: print(f"Unknown: {cmd}", file=sys.stderr); sys.exit(1)
    CMDS[cmd][0](sys.argv[2:])

if __name__ == '__main__':
    main()

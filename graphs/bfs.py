from collections import deque

def bfs(g, s):
    seen, q = {s}, deque([s])
    while q:
        u = q.popleft(); print(u, end=' ')
        for v in g[u]:
            if v not in seen:
                seen.add(v); q.append(v)

bfs({0:[1,2],1:[3],2:[3],3:[]}, 0)

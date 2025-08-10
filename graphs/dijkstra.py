import heapq

def dijkstra(g, s):
    d = {s: 0}; pq = [(0, s)]
    while pq:
        w, u = heapq.heappop(pq)
        if w > d.get(u, 1e9): continue
        for v, c in g[u]:
            if w + c < d.get(v, 1e9):
                d[v] = w + c; heapq.heappush(pq, (d[v], v))
    return d

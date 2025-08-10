class Node:
    def __init__(s, v): s.v, s.l, s.r = v, None, None

def inorder(n):
    return inorder(n.l) + [n.v] + inorder(n.r) if n else []

def levelorder(root):
    q, out = [root], []
    while q:
        n = q.pop(0); out.append(n.v)
        q += [c for c in (n.l, n.r) if c]
    return out

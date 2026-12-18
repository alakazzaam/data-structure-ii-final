from collections import deque


class Graph:
    def __init__(self):
        self._adj = {}      
        self._kind = {}    
        self._edges = set()  

    def add_node(self, node, kind=None):
        if node not in self._adj:
            self._adj[node] = []
        if kind:
            self._kind[node] = kind

    def add_edge(self, a, b):
        self.add_node(a)
        self.add_node(b)
        edge = frozenset((a, b))
        if a == b or edge in self._edges:
            return False
        self._edges.add(edge)
        self._adj[a].append(b)
        self._adj[b].append(a)
        return True

    def has_node(self, node):
        return node in self._adj

    def neighbors(self, node):
        return list(self._adj.get(node, []))

    def kind(self, node):
        return self._kind.get(node, "node")

    def nodes(self):
        return list(self._adj)

    def node_count(self):
        return len(self._adj)

    def edge_count(self):
        return len(self._edges)

    def degree(self, node):
        return len(self._adj.get(node, []))

    def bfs(self, start, max_depth=None):
        if start not in self._adj:
            return []
        visited = {start}
        queue = deque([(start, 0, None)])
        order = []
        while queue:
            node, depth, parent = queue.popleft()
            order.append((node, depth, parent))
            if max_depth is not None and depth >= max_depth:
                continue
            for nb in self._adj[node]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append((nb, depth + 1, node))
        return order

    def dfs(self, start, max_depth=None):
        if start not in self._adj:
            return []
        visited = set()
        stack = [(start, 0, None)]
        order = []
        while stack:
            node, depth, parent = stack.pop()
            if node in visited:
                continue
            visited.add(node)
            order.append((node, depth, parent))
            if max_depth is not None and depth >= max_depth:
                continue
            for nb in reversed(self._adj[node]): 
                if nb not in visited:
                    stack.append((nb, depth + 1, node))
        return order

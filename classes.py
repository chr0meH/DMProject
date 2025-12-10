import random

class Graph:
    def __init__(self, vertCount):
        self.verts = vertCount

    def add_edge(self, u, v, weight):
        pass

    def get_all_edges(self):
        pass

class MatrixGraph(Graph):
    def __init__(self, vertCount):
        super().__init__(vertCount)
        self.matrix = [[0] * vertCount for _ in range(vertCount)]

    def add_edge(self, u, v, weight):
        self.matrix[u][v] = weight
        self.matrix[v][u] = weight

    def get_all_edges(self):
        edges = []
        for i in range(self.verts):
            for j in range(i + 1, self.verts):
                if self.matrix[i][j] != 0:
                    edges.append((i, j, self.matrix[i][j]))
        return edges


class ListGraph(Graph):
    def __init__(self, vertCount):
        super().__init__(vertCount)
        self.adj = {i: [] for i in range(vertCount)}

    def add_edge(self, u, v, weight):
        self.adj[u].append((v, weight))
        self.adj[v].append((u, weight))

    def get_all_edges(self):
        edges = []
        for u in self.adj:
            for v, w in self.adj[u]:
                if u < v:
                    edges.append((u, v, w))
        return edges

class DSU:
    def __init__(self, vertCount):
        self.parent = list(range(vertCount))
    def FindSet(self, v):
        if self.parent[v] == v:
            return v
        self.parent[v] = self.FindSet(self.parent[v])
        return self.parent[v]
    def Unite(self, u, v):
        root_u = self.FindSet(u)
        root_v = self.FindSet(v)
        if root_u != root_v:
            if random.randint(0, 1) == 0:
                root_u, root_v = root_v, root_u
            self.parent[root_u] = root_v








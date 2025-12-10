from classes import Graph, DSU
def boruvka(graph : Graph):
    dsu = DSU(graph.verts)
    components = graph.verts
    edges = graph.get_all_edges()
    mst = []
    cheapest = [-1] * graph.verts
    while components > 1:
        for u,v,w in edges:
            set1 = dsu.FindSet(u)
            set2 = dsu.FindSet(v)
            if set1 != set2:
                if cheapest[set1] == -1 or cheapest[set1][2] > w:
                    cheapest[set1] = [u,v,w]
                if cheapest[set2] == -1 or cheapest[set2][2] > w:
                    cheapest[set2] = [u,v,w]
        edges_added_in_round = 0
        for vert in range(graph.verts):
            if cheapest[vert] != -1:
                u,v,w = cheapest[vert]
                set1 = dsu.FindSet(u)
                set2 = dsu.FindSet(v)
                if set1 != set2:
                    dsu.Unite(set1, set2)
                    mst.append((u, v, w))
                    components -= 1
                    edges_added_in_round += 1
        cheapest = [-1] * graph.verts
        if edges_added_in_round == 0:
            break
    return mst

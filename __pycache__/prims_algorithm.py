"""
Problem: Prim's algorithm builds a minimum spanning tree (MST)

Platform : HackerRank

Difficulty: Mid

"""

import heapq

def prim(graph, start):
    seen, heap, total = set(), [(0, start)], 0
    while heap:
        w, v = heapq.heappop(heap)
        if v in seen:
            continue
        seen.add(v)
        total += w
        for n, wt in graph[v]:
            if n not in seen:
                heapq.heappush(heap, (wt, n))
    return total

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

print(prim(graph, 'A'))   # 4
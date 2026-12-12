"""
Problem: Show a program for Dijkstra's algorithm

Platform : HackerRank

Difficulty: Mid

"""

import heapq

def dijkstra(graph, source):
    dist = {node: float("inf") for node in graph}
    parent = {source: None}
    dist[source] = 0
    heap = [(0, source)]

    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:          # skip outdated heap entries
            continue
        for neighbor, weight in graph[node]:
            new_dist = d + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                parent[neighbor] = node
                heapq.heappush(heap, (new_dist, neighbor))
    return dist, parent

def get_path(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent.get(target)
    return path[::-1]

graph = {
    'A': [('B', 1), ('C', 4)],
    'B': [('A', 1), ('C', 2), ('D', 5)],
    'C': [('A', 4), ('B', 2), ('D', 1)],
    'D': [('B', 5), ('C', 1)]
}

dist, parent = dijkstra(graph, 'A')
print(dist)
print(get_path(parent, 'D'))
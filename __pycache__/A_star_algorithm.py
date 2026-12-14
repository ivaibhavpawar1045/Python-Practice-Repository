"""
Problem: Show an A star search code

Platform : HackerRank

Difficulty: Mid

"""

import heapq

def astar(grid, start, goal):
    rows, cols = len(grid), len(grid[0])
    h = lambda p: abs(p[0] - goal[0]) + abs(p[1] - goal[1])  # Manhattan

    heap = [(h(start), start)]
    g = {start: 0}
    parent = {start: None}

    while heap:
        _, cur = heapq.heappop(heap)
        if cur == goal:
            path = []
            while cur:
                path.append(cur)
                cur = parent[cur]
            return path[::-1]
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nxt = (cur[0] + dr, cur[1] + dc)
            if 0 <= nxt[0] < rows and 0 <= nxt[1] < cols and grid[nxt[0]][nxt[1]] == 0:
                new_g = g[cur] + 1
                if new_g < g.get(nxt, float("inf")):
                    g[nxt] = new_g
                    parent[nxt] = cur
                    heapq.heappush(heap, (new_g + h(nxt), nxt))
    return None   # no path

grid = [
    [0, 0, 0, 0],
    [1, 1, 0, 1],
    [0, 0, 0, 0],
    [0, 1, 1, 0]
]

print(astar(grid, (0, 0), (3, 3)))
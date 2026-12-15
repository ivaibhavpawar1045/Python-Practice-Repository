"""
Problem:  program defines the heuristic function and prints its estimate for a few cells

Platform : HackerRank

Difficulty: Mid

"""

def heuristic(node, goal):
    return abs(node[0] - goal[0]) + abs(node[1] - goal[1])  # Manhattan distance

goal = (3, 3)

for cell in [(0, 0), (1, 2), (2, 3), (3, 3)]:
    print(cell, "-> h =", heuristic(cell, goal))
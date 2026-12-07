"""
Problem:  Program that use Heap Sort
Platform: Perplexity

Difficulty: easy 

"""

import heapq

def heap_sort(arr):
    heapq.heapify(arr)
    return [heapq.heappop(arr) for _ in arr[:]]

print(heap_sort([12, 11, 13, 5, 6, 7]))
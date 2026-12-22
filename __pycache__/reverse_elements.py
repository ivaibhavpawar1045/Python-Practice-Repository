"""
Problem:  Program for snippet calls the function

Platform : Perplexity

Difficulty: Mid

"""

def reverse_segments(lst, size):
    for i in range(0, len(lst), size):
        lst[i:i + size] = lst[i:i + size][::-1]

p = [1, 2, 3, 4, 5, 6, 7]
reverse_segments(p, 3)
print(p)   # [3, 2, 1, 6, 5, 4, 7]
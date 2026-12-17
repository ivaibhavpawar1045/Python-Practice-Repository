"""
Problem:  How to handle negative numbers in the loop

Platform : HackerRank

Difficulty: Mid

"""

n = int(input())
num = abs(n)
binary = ""

while num > 0:
    binary = str(num % 2) + binary
    num //= 2

binary = binary or "0"
print("-" + binary if n < 0 else binary)


"""
Problem:  Program convert binary to integer

Platform : Perplexity

Difficulty: Mid

"""


b = input()
num = 0

for bit in b:
    num = num * 2 + int(bit)

print(num)
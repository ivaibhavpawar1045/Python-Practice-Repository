

"""
Problem:  Show how to use bitwise operators

Platform: SelfStudy

Difficulty: mid 

"""


n = int(input())
print("Odd" if n & 1 else "Even")

def is_even(n):
     n % 2 == 0

def is_odd(n):
     n % 2 != 0
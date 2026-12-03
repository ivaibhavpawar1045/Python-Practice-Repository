
"""
Problem:  Use exception handling to perform integer division and print the error message if the input is invalid or the divisor is zero

Platform: Gemini

Difficulty: easy 

"""


t = int(input())

for _ in range(t):
    try:
        a, b = map(int, input().split())
        print(a // b)
    except (ZeroDivisionError, ValueError) as e:
        print("Error Code:", e)
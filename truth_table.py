
"""
Problem:  Write a short Python program that prints the truth tables for AND, OR, and NOT.

Platform: Gemini

Difficulty: easy 

"""

values = [True, False]

print("A\tB\tAND\tOR")
for a in values:
    for b in values:
        print(f"{a}\t{b}\t{a and b}\t{a or b}")

print("\nA\tNOT")
for a in values:
    print(f"{a}\t{not a}")
"""
Problem:   Calendar Module problem, the input is MM DD YYYY, so read it as month, day, year, create a date, and print the weekday name in uppercase

Platform: Perplexity

Difficulty: easy 

"""


import calendar

month, day, year = map(int, input().split())
print(calendar.day_name[calendar.weekday(year, month, day)].upper())
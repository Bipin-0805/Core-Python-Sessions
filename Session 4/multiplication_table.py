# Session 4 hands-on 1: multiplication table
# Run with: python multiplication_table.py

number = int(input("Table of: "))
for i in range(1, 11):
    print(f"{number} x {i} = {number * i}")

# Session 3 | Challenge Solution 3
# Speaker: Divya Thakur
# Run:  python solution_03_even_or_odd.py

# ## Question 3 solution

def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

# **Why:** `n % 2` is the remainder after dividing by 2. It is `0` for even numbers and `1` for odd ones. Python gives `-3 % 2 == 1`, so negative numbers are handled correctly.

assert check_even_odd(10) == "Even"
assert check_even_odd(7) == "Odd"
assert check_even_odd(0) == "Even"
assert check_even_odd(-3) == "Odd"
print("All tests passed")

# Session 3 | Challenge Solution 4
# Speaker: Divya Thakur
# Run:  python solution_04_temperature_elif_ladder.py

# ## Question 4 solution

def temperature_label(t):
    if t < 15:
        return "Cold"
    elif t <= 30:
        return "Pleasant"
    else:
        return "Hot"

# **Why:** Python checks from the top and stops at the first `True`. When the code reaches `elif t <= 30`, we already know `t >= 15`, so one comparison is enough for the middle band.

assert temperature_label(10) == "Cold"
assert temperature_label(15) == "Pleasant"
assert temperature_label(22.5) == "Pleasant"
assert temperature_label(30) == "Pleasant"
assert temperature_label(31) == "Hot"
print("All tests passed")

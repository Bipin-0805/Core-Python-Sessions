# Session 3 | Challenge Solution 2
# Speaker: Divya Thakur
# Run:  python solution_02_fix_equals_vs_double_equals.py

# ## Question 2 solution

def is_correct_pin(pin):
    return pin == 4321

# **Why:** `=` stores a value and cannot appear in an `if` condition. `==` asks whether two values are equal. Returning the comparison directly is simpler than `if ... return True / return False`, and it gives a `bool`.

assert is_correct_pin(4321) is True, "4321 should be accepted"
assert is_correct_pin(1234) is False, "1234 should be rejected"
assert is_correct_pin(0) is False, "0 should be rejected"
print("All tests passed")

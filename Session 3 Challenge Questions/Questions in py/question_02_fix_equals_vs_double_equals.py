# Session 3 | Challenge Question 2
# Speaker: Divya Thakur
# Complete the TODO / None placeholders, then run:  python question_02_fix_equals_vs_double_equals.py

# ## Question 2: Fix the bug (`=` vs `==`)
#
# The function below should return `True` only when the PIN is `4321`. The commented-out version crashes with a `SyntaxError` because it uses `=` where it should use `==`. Write a correct version.

# Buggy version (do not run it):
# def is_correct_pin(pin):
#     if pin = 4321:
#         return True
#     return False

def is_correct_pin(pin):
    # TODO: return True if pin is 4321, otherwise False
    pass

assert is_correct_pin(4321) is True, "4321 should be accepted"
assert is_correct_pin(1234) is False, "1234 should be rejected"
assert is_correct_pin(0) is False, "0 should be rejected"
print("All tests passed")

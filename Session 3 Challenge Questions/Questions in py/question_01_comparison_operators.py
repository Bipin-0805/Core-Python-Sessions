# Session 3 | Challenge Question 1
# Speaker: Divya Thakur
# Complete the TODO / None placeholders, then run:  python question_01_comparison_operators.py

# ## Question 1: Comparison operators (predict, then verify)
#
# Replace each `None` with `True` or `False`. Work out the answer in your head first, then check with the test.

x = 7
y = 3
word = "Yes"

r1 = None   # x == 7
r2 = None   # x != y
r3 = None   # x <= y
r4 = None   # word == "yes"
r5 = None   # word.lower() == "yes"
r6 = None   # 0 <= 85 <= 100

expected = [True, True, False, False, True, True]
results = [r1, r2, r3, r4, r5, r6]
assert all(isinstance(r, bool) for r in results), "Each answer must be True or False, not None"
assert results == expected, f"Got {results}"
print("All tests passed")

# Session 3 | Challenge Solution 1
# Speaker: Divya Thakur
# Run:  python solution_01_comparison_operators.py

# ## Question 1 solution

x = 7
y = 3
word = "Yes"

r1 = True    # 7 == 7
r2 = True    # 7 != 3
r3 = False   # 7 <= 3
r4 = False   # "Yes" is not equal to "yes" (capital Y)
r5 = True    # "Yes".lower() is "yes"
r6 = True    # 0 <= 85 and 85 <= 100

# **Why:** Every comparison returns a `bool`. Text comparisons are case-sensitive, so `.lower()` is needed to ignore capitals. A chained comparison such as `0 <= 85 <= 100` checks a range.

expected = [True, True, False, False, True, True]
results = [r1, r2, r3, r4, r5, r6]
assert all(isinstance(r, bool) for r in results), "Each answer must be True or False, not None"
assert results == expected, f"Got {results}"
print("All tests passed")

# Session 4 | Challenge Question 6: Skipping absent students with continue
# Speaker: Divya Thakur
#
# Write `sum_present(scores)` that adds up the scores, skipping any score of `-1` (absent). Use `continue` to skip the absent students.
#
# Example: `sum_present([72, -1, 85, -1, 90])` gives `247`.

def sum_present(scores):
    # TODO
    pass

assert sum_present([72, -1, 85, -1, 90]) == 247
assert sum_present([-1, -1]) == 0
assert sum_present([]) == 0
print("All tests passed")

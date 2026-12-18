# Session 4 | Challenge Question 5: Finding the first failure with break
# Speaker: Divya Thakur
#
# Write `first_below(marks, pass_mark=40)` that returns the first mark that is below `pass_mark`. If no mark is below it, return `None`.
#
# Use a `for` loop and `break` as soon as you find the answer.
#
# Example: `first_below([72, 38, 90])` gives `38`.

def first_below(marks, pass_mark=40):
    # TODO
    pass

assert first_below([72, 38, 90]) == 38
assert first_below([72, 90]) is None
assert first_below([35, 20], 40) == 35
assert first_below([], 40) is None
print("All tests passed")

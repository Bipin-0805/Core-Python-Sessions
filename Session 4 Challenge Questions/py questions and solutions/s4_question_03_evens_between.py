# Session 4 | Challenge Question 3: Even numbers with a range() step
# Speaker: Divya Thakur
#
# Write `evens_between(start, stop)` that returns the even numbers from `start` up to, but not including, `stop`. Use `range()` with a step of 2.
#
# Hint: if `start` is odd, the first even number is `start + 1`.
#
# Example: `evens_between(1, 10)` gives `[2, 4, 6, 8]`.

def evens_between(start, stop):
    # TODO
    pass

assert evens_between(1, 10) == [2, 4, 6, 8]
assert evens_between(4, 9) == [4, 6, 8]
assert evens_between(3, 5) == [4]
assert evens_between(6, 6) == []
print("All tests passed")

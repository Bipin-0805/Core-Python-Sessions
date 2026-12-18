# Session 4 | Challenge Solution 5: Finding the first failure with break
# Speaker: Divya Thakur

def first_below(marks, pass_mark=40):
    found = None
    for m in marks:
        if m < pass_mark:
            found = m
            break
    return found

# Why: `break` stops the loop at the first failing mark. Without it, the loop would keep going and `found` would end up holding the last failing mark, not the first.

assert first_below([72, 38, 90]) == 38
assert first_below([72, 90]) is None
assert first_below([35, 20], 40) == 35
assert first_below([], 40) is None
print("All tests passed")

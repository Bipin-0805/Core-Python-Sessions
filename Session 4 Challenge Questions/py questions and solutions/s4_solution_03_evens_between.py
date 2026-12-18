# Session 4 | Challenge Solution 3: Even numbers with a range() step
# Speaker: Divya Thakur

def evens_between(start, stop):
    first = start if start % 2 == 0 else start + 1
    result = []
    for n in range(first, stop, 2):
        result.append(n)
    return result

# Why: The third argument of `range()` is the step. Starting at the first even number and stepping by 2 means every value in the loop is even.

assert evens_between(1, 10) == [2, 4, 6, 8]
assert evens_between(4, 9) == [4, 6, 8]
assert evens_between(3, 5) == [4]
assert evens_between(6, 6) == []
print("All tests passed")

# Session 4 | Challenge Solution 2: Squares with range()
# Speaker: Divya Thakur

def squares_up_to(n):
    result = []
    for i in range(1, n + 1):
        result.append(i * i)
    return result

# Why: `range(1, n + 1)` produces 1 to n. The stop value (`n + 1`) is excluded, which is why the `+ 1` is needed.

assert squares_up_to(5) == [1, 4, 9, 16, 25]
assert squares_up_to(1) == [1]
assert squares_up_to(0) == []
print("All tests passed")

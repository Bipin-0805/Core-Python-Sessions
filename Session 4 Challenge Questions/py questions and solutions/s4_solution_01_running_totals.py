# Session 4 | Challenge Solution 1: Running totals with for
# Speaker: Divya Thakur

def running_totals(values):
    result = []
    total = 0
    for v in values:
        total += v
        result.append(total)
    return result

# Why: The `total` variable sits outside the loop, so it carries from one step to the next. `append` adds each running total to the result list.

assert running_totals([1, 2, 3, 4]) == [1, 3, 6, 10]
assert running_totals([5]) == [5]
assert running_totals([]) == []
print("All tests passed")

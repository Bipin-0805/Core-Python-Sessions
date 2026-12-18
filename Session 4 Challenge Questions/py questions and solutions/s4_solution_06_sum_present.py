# Session 4 | Challenge Solution 6: Skipping absent students with continue
# Speaker: Divya Thakur

def sum_present(scores):
    total = 0
    for s in scores:
        if s == -1:
            continue
        total += s
    return total

# Why: `continue` jumps to the next item without running the rest of the loop body, so absent entries are never added to `total`.

assert sum_present([72, -1, 85, -1, 90]) == 247
assert sum_present([-1, -1]) == 0
assert sum_present([]) == 0
print("All tests passed")

# Session 4 | Challenge Solution 4: Doubling with while
# Speaker: Divya Thakur

def first_power_of_two_above(limit):
    p = 1
    while p <= limit:
        p = p * 2
    return p

# Why: The loop keeps doubling while `p` is not yet greater than `limit`. The update `p = p * 2` is what makes the condition eventually False.

assert first_power_of_two_above(100) == 128
assert first_power_of_two_above(1) == 2
assert first_power_of_two_above(0) == 1
print("All tests passed")

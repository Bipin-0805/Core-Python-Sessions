# Session 3 | Challenge Question 4
# Speaker: Divya Thakur
# Complete the TODO / None placeholders, then run:  python question_04_temperature_elif_ladder.py

# ## Question 4: if / elif / else ladder (temperature)
#
# Write `temperature_label(t)` that returns:
# - `"Cold"` when `t < 15`
# - `"Pleasant"` when `15 <= t <= 30`
# - `"Hot"` when `t > 30`
#
# Check the conditions from the top, so each branch only needs one comparison.

def temperature_label(t):
    # TODO: use if / elif / else
    pass

assert temperature_label(10) == "Cold"
assert temperature_label(15) == "Pleasant"
assert temperature_label(22.5) == "Pleasant"
assert temperature_label(30) == "Pleasant"
assert temperature_label(31) == "Hot"
print("All tests passed")

# Session 3 | Challenge Solution 5
# Speaker: Divya Thakur
# Run:  python solution_05_club_entry_logical_operators.py

# ## Question 5 solution

def can_enter_club(age, has_id, is_member, is_banned):
    return ((age >= 18 and has_id) or is_member) and not is_banned

# **Why:** `and` is checked before `or`, but parentheses make the rule clear. `not is_banned` is combined with `and` at the end, so a banned person is refused even when they are a member. Each rule is a condition that is `True` or `False`, and the logical operators combine them.

assert can_enter_club(20, True, False, False) is True
assert can_enter_club(16, True, False, False) is False
assert can_enter_club(16, False, True, False) is True
assert can_enter_club(16, False, True, True) is False
assert can_enter_club(25, False, False, False) is False
assert can_enter_club(20, True, False, True) is False
print("All tests passed")

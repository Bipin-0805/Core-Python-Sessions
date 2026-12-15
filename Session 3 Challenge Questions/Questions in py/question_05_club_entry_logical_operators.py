# Session 3 | Challenge Question 5
# Speaker: Divya Thakur
# Complete the TODO / None placeholders, then run:  python question_05_club_entry_logical_operators.py

# ## Question 5: Logical operators (club entry)
#
# Write `can_enter_club(age, has_id, is_member, is_banned)` that returns `True` or `False`.
#
# A person can enter if **either**:
# - they are 18 or older **and** have an ID, **or**
# - they are a member
#
# **But** nobody who is banned can enter, whatever the other conditions are.
#
# *Hint:* Use parentheses to group the `and` and `or` parts.

def can_enter_club(age, has_id, is_member, is_banned):
    # TODO: return True or False
    pass

assert can_enter_club(20, True, False, False) is True
assert can_enter_club(16, True, False, False) is False
assert can_enter_club(16, False, True, False) is True
assert can_enter_club(16, False, True, True) is False
assert can_enter_club(25, False, False, False) is False
assert can_enter_club(20, True, False, True) is False
print("All tests passed")

# Session 3 | Challenge Question 6
# Speaker: Divya Thakur
# Complete the TODO / None placeholders, then run:  python question_06_grade_classifier_validation.py

# ## Question 6: Grade classifier with validation and a warning
#
# Write `grade_report(marks, attendance)` that returns a string:
#
# 1. If `marks` is below 0 or above 100, return `"Invalid marks"`. Check this first.
# 2. Otherwise, assign a grade: 90+ is A, 75+ is B, 60+ is C, 40+ is D, and anything below 40 is F.
# 3. Return `"Grade X"`. If `attendance` is below 75, add `" - Warning: low attendance"` to the end.
#
# Test your function with the marks from the session: 95.5, 82, 64, 45, 39 and 105.

def grade_report(marks, attendance):
    """Return the grade report as a string. See the question above for the rules."""
    # TODO
    pass

assert grade_report(95.5, 80) == "Grade A"
assert grade_report(82, 80) == "Grade B"
assert grade_report(64, 90) == "Grade C"
assert grade_report(45, 90) == "Grade D"
assert grade_report(39, 90) == "Grade F"
assert grade_report(105, 90) == "Invalid marks"
assert grade_report(-1, 90) == "Invalid marks"
assert grade_report(82, 60) == "Grade B - Warning: low attendance"
assert grade_report(39, 60) == "Grade F - Warning: low attendance"
print("All tests passed")

# Session 3 | Challenge Solution 6
# Speaker: Divya Thakur
# Run:  python solution_06_grade_classifier_validation.py

# ## Question 6 solution

def grade_report(marks, attendance):
    """Return the grade report as a string."""
    # Step 1: range check first
    if marks < 0 or marks > 100:
        return "Invalid marks"

    # Step 2: grades from highest to lowest
    if marks >= 90:
        grade = "A"
    elif marks >= 75:
        grade = "B"
    elif marks >= 60:
        grade = "C"
    elif marks >= 40:
        grade = "D"
    else:
        grade = "F"

    # Step 3: add the attendance warning if needed
    result = f"Grade {grade}"
    if attendance < 75:
        result += " - Warning: low attendance"
    return result

# **Why:**
# - The range check comes first, so `105` never reaches the grade ladder.
# - The grades are ordered from highest to lowest. If `B` (75+) came before `A` (90+), then `95` would be marked as B.
# - The attendance check is a separate `if`, because it is an independent rule. It does not replace the grade.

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

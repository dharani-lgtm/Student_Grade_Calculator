def get_remarks(grade):
    remarks = {
        "A": "Excellent!",
        "B": "Very Good!",
        "C": "Good!",
        "D": "Needs Improvement!",
        "F": "Fail!"
    }
    return remarks.get(grade, "Invalid Grade")

# Test
print(f"Remarks: {get_remarks('A')}")
# Student Grade Calculator

def calculate_average(marks):
    return sum(marks) / len(marks)

# Test
marks = [85, 90, 78, 92, 88]
avg = calculate_average(marks)
print(f"Average Marks: {avg}")
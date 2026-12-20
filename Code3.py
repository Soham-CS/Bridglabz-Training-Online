
marks = [
    [80, 70, 90],
    [60, 80, 70],
    [100, 90, 80]
]

rows = len(marks)
cols = len(marks[0])

student_averages = []
subject_averages = []

for i in range(rows):
    total = 0

    for j in range(cols):
        total += marks[i][j]

    average = total / cols
    student_averages.append(
        f"Student {i + 1} Avg: {average:.2f}"
    )

#column-wise
for j in range(cols):
    total = 0

    for i in range(rows):
        total += marks[i][j]

    average = total / rows
    subject_averages.append(
        f"Subject {j + 1} Avg: {average:.2f}"
    )

print(" | ".join(student_averages))
print(" | ".join(subject_averages))

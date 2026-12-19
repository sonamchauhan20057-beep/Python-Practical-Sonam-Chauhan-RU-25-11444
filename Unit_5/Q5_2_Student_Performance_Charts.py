# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 5
# Question: 5.2
# Program: Multi-Chart Student Performance Report

import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Student": [f"Student_{i:02d}" for i in range(1, 21)],
    "English":     [78, 85, 67, 90, 72, 88, 56, 95, 81, 69, 74, 92, 63, 80, 86, 71, 59, 77, 83, 84],
    "Mathematics": [82, 91, 65, 88, 75, 79, 58, 96, 84, 70, 77, 89, 61, 85, 90, 73, 55, 80, 86, 92],
    "Science":     [80, 87, 70, 92, 68, 85, 60, 94, 82, 72, 76, 90, 66, 83, 88, 74, 57, 79, 84, 91],
    "Computer":    [90, 95, 75, 96, 80, 91, 65, 99, 88, 76, 85, 97, 70, 89, 93, 81, 62, 86, 90, 94],
    "Physics":     [76, 82, 63, 89, 70, 84, 54, 92, 79, 66, 72, 88, 60, 78, 85, 69, 52, 75, 81, 87]
}

df = pd.DataFrame(data)
subjects = ["English", "Mathematics", "Science", "Computer", "Physics"]
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100

def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    return "F"

df["Grade"] = df["Percentage"].apply(assign_grade)

print("===== STUDENT PERFORMANCE REPORT =====")
print(df.to_string(index=False))
print("\nSubject averages:")
print(df[subjects].mean().round(2))
print("\nGrade distribution:")
print(df["Grade"].value_counts().sort_index())

# (a) Grouped/colored bar chart: average marks per subject.
averages = df[subjects].mean()
fig, ax = plt.subplots(figsize=(9, 5))
bars = ax.bar(subjects, averages, label="Average marks")
ax.bar_label(bars, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 110)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("subject_average_bar.png", dpi=300)
plt.close(fig)

# (b) Pie chart: percentage grade distribution with largest slice exploded.
grade_counts = df["Grade"].value_counts().sort_index()
explode = [0.1 if count == grade_counts.max() else 0 for count in grade_counts]
fig, ax = plt.subplots(figsize=(7, 6))
ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
       explode=explode, startangle=90)
ax.set_title("Grade Distribution")
ax.legend(grade_counts.index, title="Grades")
fig.tight_layout()
fig.savefig("grade_distribution_pie.png", dpi=300)
plt.close(fig)

# (c) Histogram: distribution of overall percentages.
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=6, edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("percentage_histogram.png", dpi=300)
plt.close(fig)

df.to_csv("student_performance.csv", index=False)
print("\nSaved student_performance.csv and three chart PNG files.")

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("student_marks.csv")

print("===== STUDENT MARKS DATA =====")
print(df)

avg_marks = df.mean(numeric_only=True)
print("\nAverage Marks per Subject:")
print(avg_marks)

max_marks = df.max(numeric_only=True)
print("\nMaximum Marks per Subject:")
print(max_marks)

min_marks = df.min(numeric_only=True)
print("\nMinimum Marks per Subject:")
print(min_marks)

plt.bar(df['Name'], df['Maths'])
plt.xlabel("Students")
plt.ylabel("Maths Marks")
plt.title("Maths Marks Comparison")
plt.show()

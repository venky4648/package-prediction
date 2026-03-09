import pandas as pd

rows = 1000
data = {
    "experience": list(range(1, rows + 1)),
    "education_level": [(i % 4) + 1 for i in range(rows)],
    "skills": list(range(2, rows + 2)),
    "salary": [25000 + (i * 500) for i in range(rows)]
}

df = pd.DataFrame(data)

file_path = "employee_salary_dataset_1000_rows.csv"

df.to_csv(file_path, index=False)

print("CSV file created at:", file_path)
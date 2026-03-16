# UC9 – Aggregate Data (Sum / Average) using Comprehension

dataset = [
    {"id": 1, "name": "Alice", "salary": 50000},
    {"id": 2, "name": "Bob", "salary": 60000},
    {"id": 3, "name": "Charlie", "salary": 55000},
    {"id": 4, "name": "David", "salary": 65000}
]

# Extract salary values using list comprehension
salaries = [record["salary"] for record in dataset]

total_salary = sum(salaries)
average_salary = total_salary / len(salaries)

print("Total Salary:", total_salary)
print("Average Salary:", average_salary)
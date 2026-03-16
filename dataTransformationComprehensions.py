# UC4 – Extract Specific Columns from Dataset

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000},
    {"id": 4, "name": "David", "age": 35, "salary": 65000}
]

# Extract only name and salary
extracted_data = [
    {"name": record["name"], "salary": record["salary"]}
    for record in dataset
]

print("Extracted Columns (Name & Salary):")

for record in extracted_data:
    print(record)
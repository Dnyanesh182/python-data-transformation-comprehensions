# UC2 – Filter Records Based on Condition using List Comprehension

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000},
    {"id": 4, "name": "David", "age": 35, "salary": 65000}
]

# Filter employees with salary > 55000
filtered_records = [record for record in dataset if record["salary"] > 55000]

print("Filtered Records (Salary > 55000):")

for record in filtered_records:
    print(record)
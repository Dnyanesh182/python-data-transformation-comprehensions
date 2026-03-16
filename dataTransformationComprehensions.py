# UC7 – Group Data Based on a Key using Dictionary Comprehension

dataset = [
    {"id": 1, "name": "Alice", "department": "HR", "salary": 50000},
    {"id": 2, "name": "Bob", "department": "IT", "salary": 60000},
    {"id": 3, "name": "Charlie", "department": "HR", "salary": 55000},
    {"id": 4, "name": "David", "department": "IT", "salary": 65000}
]

# Get unique departments
departments = {record["department"] for record in dataset}

# Group dataset by department
grouped_data = {
    dept: [record for record in dataset if record["department"] == dept]
    for dept in departments
}

print("Grouped Data by Department:")

for dept, employees in grouped_data.items():
    print(dept, ":", employees)
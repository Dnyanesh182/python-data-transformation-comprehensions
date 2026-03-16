# UC6 – Create New Derived Fields from Existing Data

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000}
]

# Create derived fields
updated_dataset = [
    {
        **record,
        "annual_salary": record["salary"] * 12,
        "tax": record["salary"] * 0.10
    }
    for record in dataset
]

print("Dataset with Derived Fields:")

for record in updated_dataset:
    print(record)
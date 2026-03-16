# UC5 – Remove Invalid or Missing Records from Dataset

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": None},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000},
    {"id": 4, "name": "David", "age": 35, "salary": -1000}
]

# Remove invalid salary records
clean_dataset = [
    record for record in dataset
    if record["salary"] is not None and record["salary"] > 0
]

print("Cleaned Dataset:")

for record in clean_dataset:
    print(record)
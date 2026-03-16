# UC3 – Transform Dataset Fields using List Comprehension

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000},
    {"id": 4, "name": "David", "age": 35, "salary": 65000}
]

# Transform dataset fields
transformed_dataset = [
    {
        "id": record["id"],
        "name": record["name"].upper(),
        "age": record["age"],
        "salary": record["salary"] * 1.10
    }
    for record in dataset
]

print("Transformed Dataset:")

for record in transformed_dataset:
    print(record)
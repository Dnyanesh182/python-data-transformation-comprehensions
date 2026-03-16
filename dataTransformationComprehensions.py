# UC8 – Convert List Data into Dictionary Mapping

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000}
]

# Convert list dataset to dictionary mapping by id
data_mapping = {record["id"]: record for record in dataset}

print("Dictionary Mapping by ID:")

for key, value in data_mapping.items():
    print(key, ":", value)
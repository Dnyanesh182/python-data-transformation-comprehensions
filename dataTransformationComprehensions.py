# UC1 – Load Raw Dataset into List of Dictionaries

dataset = [
    {"id": 1, "name": "Alice", "age": 25, "salary": 50000},
    {"id": 2, "name": "Bob", "age": 30, "salary": 60000},
    {"id": 3, "name": "Charlie", "age": 28, "salary": 55000},
    {"id": 4, "name": "David", "age": 35, "salary": 65000}
]

print("Raw Dataset:")

for record in dataset:
    print(record)
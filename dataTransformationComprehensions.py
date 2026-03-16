# UC10 – Generate Final Filtered and Transformed Dataset Summary

dataset = [
    {"id": 1, "name": "Alice", "salary": 50000},
    {"id": 2, "name": "Bob", "salary": 60000},
    {"id": 3, "name": "Charlie", "salary": 55000},
    {"id": 4, "name": "David", "salary": 65000}
]

# Step 1: Filter records
filtered_data = [record for record in dataset if record["salary"] > 50000]

# Step 2: Transform dataset
transformed_data = [
    {
        "name": record["name"],
        "salary": record["salary"],
        "annual_salary": record["salary"] * 12
    }
    for record in filtered_data
]

# Step 3: Aggregate summary
salaries = [record["salary"] for record in filtered_data]
total_salary = sum(salaries)
average_salary = total_salary / len(salaries)

print("----- Final Dataset Summary -----")
print("Total Records:", len(filtered_data))
print("Average Salary:", average_salary)

print("\nProcessed Dataset:")
for record in transformed_data:
    print(record)
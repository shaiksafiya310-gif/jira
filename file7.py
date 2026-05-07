employee_data = [
    (101, "Alice Smith", "Engineering", 90000, 5),
    (102, "Bob Johnson", "Marketing", 75000, 3),
    (103, "Charlie Brown", "Engineering", 120000, 8),
    (104, "Diana Prince", "HR", 65000, 2),
    (105, "Edward King", "Marketing", 80000, 5),
    (106, "Frank Castle", "Engineering", 95000, 0)
]

salary_sorted = sorted(employee_data, key=lambda x: x[3], reverse=True)

print("Employees sorted by salary:")
for emp in salary_sorted:
    print(emp)

service_sorted = sorted(employee_data, key=lambda x: (-x[4], x[1]))

print("\nEmployees sorted by years of service and name:")
for emp in service_sorted:
    print(emp)

total_salary = sum(emp[3] for emp in employee_data)

min_salary = min(emp[3] for emp in employee_data)

max_salary = max(emp[3] for emp in employee_data)

avg_service = sum(emp[4] for emp in employee_data) / len(employee_data)

print("\nTotal Salary:", total_salary)
print("Minimum Salary:", min_salary)
print("Maximum Salary:", max_salary)
print("Average Years of Service:", avg_service)

high_earners = []

for emp in employee_data:
    if emp[3] > 90000:
        high_earners.append(emp[1])

print("\nEmployees earning more than 90000:")
print(high_earners)


for i in range(len(employee_data)):
    if employee_data[i][0] == 104:
        del employee_data[i]
        break

print("\nEmployee data after deletion:")
for emp in employee_data:
    print(emp)


all_service = all(emp[4] >= 1 for emp in employee_data)
print("\nAll employees have at least 1 year of service:", all_service)

engineering_low_salary = any(emp[2] == "Engineering" and emp[3] < 70000 for emp in employee_data)

print("Any Engineering employee earning less than 70000:", engineering_low_salary)
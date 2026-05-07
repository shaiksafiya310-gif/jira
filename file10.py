employees = [
    (1001, "Alice Johnson", "Sales", 15000, 4.2),
    (1002, "Bob Smith", "Sales", 12000, 3.8),
    (1003, "Carol Davis", "Marketing", 8000, 4.5),
    (1004, "David Brown", "Sales", 18000, 4.0),
    (1005, "Eva Wilson", "Marketing", 9500, 3.2),
    (1006, "Frank Miller", "IT", 11000, 3.9),
    (1007, "Grace Lee", "Sales", 13500, 2.1),
    (1008, "Henry Taylor", "IT", 10500, 4.1),
    (1009, "Ivy Chen", "Marketing", 7800, 3.7),
    (1010, "Jack Davis", "IT", 12500, 3.5)
]

departments = {}

for emp in employees:
    emp_id, name, dept, sales, rating = emp

    if dept not in departments:
        departments[dept] = []

    departments[dept].append(emp)

print("Top 3 Performers by Department:\n")

for dept in departments:

    sorted_employees = sorted(departments[dept], key=lambda x: x[3], reverse=True)

    print(dept, "Department:")

    for i in range(min(3, len(sorted_employees))):
        print(i + 1, ".", sorted_employees[i][1] + ": $" + str(sorted_employees[i][3]))

    print()

print("Department Average Ratings:")

for dept in departments:

    total_rating = 0

    for emp in departments[dept]:
        total_rating += emp[4]

    avg_rating = total_rating / len(departments[dept])

    print(dept + ":", round(avg_rating, 2))

print("\nEmployees Needing Improvement (Rating < 3.0):")

for emp in employees:
    if emp[4] < 3.0:
        print(emp[1], "(" + emp[2] + "): Rating", emp[4])

performance_list = []

for emp in employees:
    score = emp[3] * emp[4]
    performance_list.append((emp[1], score))

performance_list.sort(key=lambda x: x[1], reverse=True)

print("\nPerformance Ranking (Sales × Rating):")

for i in range(len(performance_list)):
    print(i + 1, ".", performance_list[i][0] + ":", performance_list[i][1])

print("\nDepartment Performance Summary:\n")

for dept in departments:

    total_sales = 0
    total_rating = 0
    employee_count = len(departments[dept])

    for emp in departments[dept]:
        total_sales += emp[3]
        total_rating += emp[4]

    avg_sales = total_sales / employee_count
    avg_rating = total_rating / employee_count

    print(
        dept + ":",
        employee_count,
        "employees, Avg Sales: $" + str(round(avg_sales, 2)) +
        ", Avg Rating:",
        round(avg_rating, 2)
    )
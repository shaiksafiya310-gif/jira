tasks_definitions = [
    ("T1", "Compile Code", 1, []),
    ("T2", "Run Unit Tests", 2, ["T1"]),
    ("T3", "Generate Report", 3, ["T2"]),
    ("T4", "Deploy Artifacts", 2, ["T1"]),
    ("T5", "Urgent Patch", 0, [])
]

task_queue = tasks_definitions.copy()

print("Original Task Queue:")
for task in task_queue:
    print(task)

task_queue.sort(key=lambda x: x[2])

print("\nTasks Sorted by Priority:")
for task in task_queue:
    print(task)

completed_tasks = []

print("\nProcessing Tasks:")

for task in task_queue:
    task_id, description, priority, dependencies = task

    if all(dep in completed_tasks for dep in dependencies):
        print(task_id, "-", description, "Processed")
        completed_tasks.append(task_id)
    else:
        print(task_id, "-", description, "Skipped (Dependencies not completed)")

print("\nCompleted Tasks:")
print(completed_tasks)

new_task = ("T6", "Emergency DB Backup", 0, [])

task_queue.insert(0, new_task)

print("\nTask Queue after inserting new high priority task:")
for task in task_queue:
    print(task)

reverse_tasks = sorted(tasks_definitions, key=lambda x: x[2])

reverse_tasks.reverse()

print("\nReverse Order Processing:")

while reverse_tasks:
    task = reverse_tasks.pop()

    print("Processing:", task[0], "-", task[1])

priorities = []

for task in tasks_definitions:
    priorities.append(task[2])

print("\nMinimum Priority:", min(priorities))
print("Maximum Priority:", max(priorities))
print("Sum of Priorities:", sum(priorities))

updated_tasks = []

for task in tasks_definitions:
    if task[0] == "T4":
        new_task = ("T4", "Deploy Artifacts", 2, [])
        updated_tasks.append(new_task)
    else:
        updated_tasks.append(task)

print("\nUpdated Tasks after removing dependency from T4:")
for task in updated_tasks:
    print(task)
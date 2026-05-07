log_data = [
    ("2023-10-26 10:00:00", "INFO", "User logged in"),
    ("2023-10-26 10:01:00", "ERROR", "Database connection failed"),
    ("2023-10-26 10:01:30", "INFO", "Data processed successfully"),
    ("2023-10-26 10:02:00", "WARN", "Low disk space"),
    ("2023-10-26 10:03:00", "ERROR", "Database connection failed"),
    ("2023-10-26 10:04:00", "INFO", "User logged out"),
    ("2023-10-26 10:05:00", "ERROR", "Null pointer exception"),
    ("2023-10-26 10:05:30", "DEBUG", "Debugging user session"),
]
error_logs = []

for log in log_data:
    if log[1] == "ERROR":
        error_logs.append(log)

print("Error Logs:")
print(error_logs)

count = 0

for log in error_logs:
    if log[2] == "Database connection failed":
        count = count + 1

print("\nDatabase connection failed count:", count)

warn_found = False

for log in log_data:
    if log[1] == "WARN":
        print("\nFirst Warning Log:")
        print("Timestamp:", log[0])
        print("Message:", log[2])
        warn_found = True
        break

if warn_found == False:
    print("No WARN log found")

# 4. Sort Logs by Timestamp
sorted_logs = sorted(log_data)

print("\nSorted Logs:")
for log in sorted_logs:
    print(log)

all_short = all(len(log[2]) < 100 for log in log_data)
print("\nAll messages are less than 100 characters:", all_short)

critical_found = any(log[1] == "CRITICAL" for log in log_data)
print("Any CRITICAL logs present:", critical_found)

new_log = ("2023-10-26 10:06:00", "INFO", "System check complete")

log_data.append(new_log)

print("\nUpdated Log Data:")
for log in log_data:
    print(log)
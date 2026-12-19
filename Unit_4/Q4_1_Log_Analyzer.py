# Name: Sonam Chauhan
# Roll Number: RU-25-11444
# Unit: 4
# Question: 4.1
# Program: Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime

log_file = "server.log"
report_file = "report.txt"
audit_file = "audit.txt"

sample_logs = [
    "2026-12-18 09:00:00 INFO Server started successfully",
    "2026-12-18 09:01:00 INFO User login successful",
    "2026-12-18 09:02:00 WARNING Disk space is getting low",
    "2026-12-18 09:03:00 ERROR Database connection failed",
    "2026-12-18 09:04:00 INFO Request processed successfully",
    "2026-12-18 09:05:00 INFO User logout successful",
    "2026-12-18 09:06:00 WARNING High memory usage detected",
    "2026-12-18 09:07:00 INFO Backup started",
    "2026-12-18 09:08:00 INFO Backup completed",
    "2026-12-18 09:09:00 ERROR File not found",
    "2026-12-18 09:10:00 INFO Server health check passed",
    "2026-12-18 09:11:00 INFO Request processed successfully",
    "2026-12-18 09:12:00 WARNING Slow network response",
    "2026-12-18 09:13:00 INFO User login successful",
    "2026-12-18 09:14:00 ERROR Authentication service unavailable",
    "2026-12-18 09:15:00 INFO Cache cleared",
    "2026-12-18 09:16:00 INFO Request processed successfully",
    "2026-12-18 09:17:00 WARNING CPU usage is high",
    "2026-12-18 09:18:00 INFO Server running normally",
    "2026-12-18 09:19:00 ERROR Backup failed"
]

# Write mode creates the sample log file.
with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity_counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []

for line in lines:
    parts = line.split()
    if len(parts) >= 4 and parts[2] in severity_counts:
        severity_counts[parts[2]] += 1
    all_words.extend(word.strip(".,:;!?").lower() for word in parts[3:])

word_counts = Counter(word for word in all_words if word)
top_words = word_counts.most_common(5)
total_words = sum(len(line.split()) for line in lines)
total_characters = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "==========================",
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    "",
    "Severity counts:"
]
for severity, count in severity_counts.items():
    report.append(f"{severity}: {count}")

report.extend(["", "Top 5 frequent message words:"])
for word, count in top_words:
    report.append(f"{word}: {count}")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at: {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nFiles created: {log_file}, {report_file}, {audit_file}")

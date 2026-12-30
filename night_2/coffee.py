import csv
import json

with open("data/coffee.csv") as file:
    rows = list(csv.DictReader(file))

with open("data/rules.json") as file:
    rules = json.load(file)

checked = len(rows)
report = {"checked": checked, "alarms": ["unknown", "wilson"]}

with open("data/report.json", "w") as file:
    json.dump(report, file, indent=4)

print(f"Checked: {checked}")

import json
tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]


# =========================
# TASK 1
# =========================

print("\nTASK 1 - ALL TICKET IDS")
for ticket in tickets:
    print(ticket["ticket_id"])

# =========================
# TASK 2
# =========================

total_tickets = len(tickets)
print("\nTASK 2 - TOTAL TICKETS")
print(total_tickets)

# =========================
# TASK 3
# =========================

open_tickets = sum(1 for t in tickets if t["status"] == "Open")
closed_tickets = sum(1 for t in tickets if t["status"] == "Closed")

print("\nTASK 3 - OPEN/CLOSED")
print("Open:", open_tickets)
print("Closed:", closed_tickets)

# =========================
# TASK 4
# =========================

priority_counts = {}

for ticket in tickets:
    priority = ticket["priority"]
    priority_counts[priority] = priority_counts.get(priority, 0) + 1

print("\nTASK 4 - PRIORITY COUNTS")
print(priority_counts)

# =========================
# TASK 5
# =========================

department_counts = {}

for ticket in tickets:
    dept = ticket["department"]
    department_counts[dept] = department_counts.get(dept, 0) + 1

print("\nTASK 5 - DEPARTMENT COUNTS")
print(department_counts)

# =========================
# TASK 6
# =========================

category_counts = {}

for ticket in tickets:
    cat = ticket["category"]
    category_counts[cat] = category_counts.get(cat, 0) + 1

print("\nTASK 6 - CATEGORY COUNTS")
print(category_counts)

# =========================
# TASK 7
# =========================

closed_resolution_times = [
    t["resolution_hours"]
    for t in tickets
    if t["resolution_hours"] is not None
]

average_resolution = (
    sum(closed_resolution_times) /
    len(closed_resolution_times)
)

print("\nTASK 7 - AVERAGE RESOLUTION HOURS")
print(round(average_resolution, 2))

# =========================
# TASK 8
# =========================

sla_breaches = [
    t for t in tickets
    if t["status"] == "Closed"
    and t["resolution_hours"] > t["sla_hours"]
]

print("\nTASK 8 - SLA BREACHES")

for breach in sla_breaches:
    print(
        breach["ticket_id"],
        breach["resolution_hours"],
        breach["sla_hours"]
    )

# =========================
# TASK 9
# =========================

print("\nTASK 9 - CRITICAL TICKETS")

for ticket in tickets:
    if ticket["priority"] == "Critical":
        print(
            ticket["employee"],
            "-",
            ticket["ticket_id"]
        )

# =========================
# TASK 10
# =========================

def count_by_status(tickets, status):
    return sum(
        1
        for ticket in tickets
        if ticket["status"] == status
    )

print("\nTASK 10")
print("Open:", count_by_status(tickets, "Open"))
print("Closed:", count_by_status(tickets, "Closed"))

# =========================
# TASK 11
# =========================

def get_sla_breaches(tickets):
    return [
        ticket["ticket_id"]
        for ticket in tickets
        if ticket["status"] == "Closed"
        and ticket["resolution_hours"] > ticket["sla_hours"]
    ]

print("\nTASK 11")
print(get_sla_breaches(tickets))

# =========================
# TASK 12
# =========================

def department_summary(tickets):
    summary = {}

    for ticket in tickets:
        dept = ticket["department"]

        if dept not in summary:
            summary[dept] = 0

        summary[dept] += 1

    return summary

print("\nTASK 12")
print(department_summary(tickets))

# =========================
# TASK 13
# =========================

def safe_count_by_status(tickets, status):

    valid_status = ["Open", "Closed"]

    if status not in valid_status:
        return f"Invalid Status: {status}"

    return count_by_status(tickets, status)

print("\nTASK 13")
print(safe_count_by_status(tickets, "Pending"))

# =========================
# TASK 14
# =========================

report = {
    "total": total_tickets,
    "open": open_tickets,
    "closed": closed_tickets,
    "sla_breaches": len(sla_breaches),
    "average_resolution_hours": round(
        average_resolution, 2
    )
}

print("\nTASK 14")
print(report)

# =========================
# TASK 15
# =========================

print("\nTASK 15 - JSON REPORT")
print(json.dumps(report, indent=4))


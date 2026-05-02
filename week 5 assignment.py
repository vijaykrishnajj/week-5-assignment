# ----------------------------------------
# STEP 1: Create the original messy list
data = [
    1121, "Jackie Grainger", 22.22,
    1122, "Jignesh Thrakkar", 25.25,
    1127, "Dion Green", 28.75, False,
    24.32, 1132, "Jacob Gerber",
    "Sarah Sanderson", 23.45, 1137, True,
    "Brandon Heck", 1138, 25.84, True,
    1152, "David Toma", 22.65,
    23.75, 1157, "Charles King", False,
    "Jackie Grainger", 1121, 22.22, False,
    22.65, 1152, "David Toma"
]

# ----------------------------------------
# STEP 2: Extract valid employee records (id, name, wage)
employees = []
seen = set()  # to avoid duplicates

i = 0
while i < len(data):
    # look for pattern: int, string, float
    if (
        isinstance(data[i], int) and
        i + 2 < len(data) and
        isinstance(data[i + 1], str) and
        isinstance(data[i + 2], float)
    ):
        emp_id = data[i]
        name = data[i + 1]
        wage = data[i + 2]

        key = (emp_id, name, wage)

        # avoid duplicates
        if key not in seen:
            employees.append({
                "employee_id": emp_id,
                "name": name,
                "hourly_rate": wage
            })
            seen.add(key)

        i += 3  # move past valid record
    else:
        i += 1  # skip junk data

# ----------------------------------------
# STEP 3: Add total_hourly_rate (wage * 1.3)
for emp in employees:
    emp["total_hourly_rate"] = emp["hourly_rate"] * 1.3

# ----------------------------------------
# STEP 4: Find underpaid salaries (28.15 to 30.65)
underpaid_salaries = []

for emp in employees:
    if 28.15 <= emp["total_hourly_rate"] <= 30.65:
        underpaid_salaries.append(emp)

# ----------------------------------------
# STEP 5: Calculate raises
company_raises = []

for emp in employees:
    rate = emp["hourly_rate"]

    # Apply raise rules
    if 22 <= rate < 24:
        raise_amount = rate * 0.05
    elif 24 <= rate < 26:
        raise_amount = rate * 0.04
    elif 26 <= rate < 28:
        raise_amount = rate * 0.03
    else:
        raise_amount = rate * 0.02

    company_raises.append({
        "name": emp["name"],
        "raise_amount": round(raise_amount, 2)
    })

# ----------------------------------------
# STEP 6: Print all results

print("\n--- Clean Employee Data ---")
for emp in employees:
    print(emp)

print("\n--- Underpaid Salaries ---")
for emp in underpaid_salaries:
    print(emp)

print("\n--- Company Raises ---")
for r in company_raises:
    print(r)
def bug_report():
    project_name = input("Enter the project name: ")
    bug_id = input("Enter the bug ID: ")
    description = input("Enter the bug description: ")

    severity = int(input("Enter the severity score (1–5): "))
    fixing_hours = float(input("Enter the estimated fixing hours: "))
    hourly_rate = float(input("Enter the developer's hourly rate: $"))
    answer = input("Is the bug reproducible? (yes/no): ").strip().lower()

    is_reproducible = answer == "yes"

    # Calculate the estimated time and cost.
    fixing_cost = fixing_hours * hourly_rate
    testing_hours = fixing_hours * 0.25
    testing_cost = testing_hours * hourly_rate
    total_hours = fixing_hours + testing_hours
    total_cost = fixing_cost + testing_cost

    # Each comparison produces True or False.
    is_critical = severity >= 4
    takes_over_eight_hours = fixing_hours > 8
    costs_over_one_thousand = total_cost > 1000
    is_urgent = is_critical and is_reproducible

    print("\n--- Bug Report ---")
    print(f"Project: {project_name}")
    print(f"Bug ID: {bug_id}")
    print(f"Description: {description}")
    print(f"Severity: {severity}/5")
    print(f"Reproducible: {is_reproducible}")

    print("\n--- Time and Cost Estimates ---")
    print(f"Fixing time: {fixing_hours:.2f} hours")
    print(f"Fixing cost: ${fixing_cost:,.2f}")
    print(f"Testing time: {testing_hours:.2f} hours")
    print(f"Testing cost: ${testing_cost:,.2f}")
    print(f"Total estimated time: {total_hours:.2f} hours")
    print(f"Total estimated cost: ${total_cost:,.2f}")

    print("\n--- Bug Assessment ---")
    print(f"Critical bug: {is_critical}")
    print(f"Fixing takes more than 8 hours: {takes_over_eight_hours}")
    print(f"Total cost exceeds $1,000: {costs_over_one_thousand}")
    print(f"Requires urgent attention: {is_urgent}")


bug_report()

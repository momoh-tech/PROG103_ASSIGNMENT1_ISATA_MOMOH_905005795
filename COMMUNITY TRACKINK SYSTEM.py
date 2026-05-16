# ============================================================
#   COMMUNITY DATA PROCESSING SYSTEM
# ============================================================

#  Constants
MIN_AGE = 1
MAX_AGE = 120
MIN_HOUSEHOLD = 1
MAX_HOUSEHOLD_SIZE = 20
MIN_INCOME = 0
MAX_INCOME = 100000

# --- Global list to store all community member records ---
community_records = []
member_counter = 0


# ============================================================
# FUNCTION 1: Validate numeric input within a given range
# ============================================================
def validate_input(prompt, min_val, max_val, data_type="int"):
    """Repeatedly prompts the user until a valid number within range is entered."""
    while True:
        try:
            if data_type == "float":
                value = float(input(prompt))
            else:
                value = int(input(prompt))

            if min_val <= value <= max_val:
                return value
            else:
                print(f"  [!] Value must be between {min_val} and {max_val}. Try again.")
        except ValueError:
            print("  [!] Invalid input. Please enter a number.")


# ============================================================
# FUNCTION 2: Validate yes/no input
# ============================================================
def validate_yes_no(prompt):
    """Repeatedly prompts the user until 'yes' or 'no' is entered."""
    while True:
        response = input(prompt).strip().lower()
        if response in ("yes", "no"):
            return response
        else:
            print("  [!] Please enter 'yes' or 'no'.")


# ============================================================
# FUNCTION 3: Add a new community member record
# ============================================================
def add_member():
    """Collects and stores a new community member's details."""
    global member_counter

    print("\n--- REGISTER NEW COMMUNITY MEMBER ---")

    # Input: Name
    name = input("  Enter full name: ").strip()
    if not name:
        print("  [!] Name cannot be empty. Record not added.")
        return

    # Input: Age
    age = validate_input("  Enter age: ", MIN_AGE, MAX_AGE)

    # Input: Gender
    while True:
        gender = input("  Enter gender (Male/Female/Other): ").strip().capitalize()
        if gender in ("Male", "Female", "Other"):
            break
        else:
            print("  [!] Please enter Male, Female, or Other.")

    # Input: Household size
    household_size = validate_input("  Enter household size (number of people): ", MIN_HOUSEHOLD, MAX_HOUSEHOLD_SIZE)

    # Input: Monthly income
    monthly_income = validate_input(
        "  Enter monthly income (Le): ", MIN_INCOME, MAX_INCOME, data_type="float"
    )

    # Input: Clean water access
    water_access = validate_yes_no("  Does this member have access to clean water? (yes/no): ")

    # Input: Employment status
    employed = validate_yes_no("  Is this member currently employed? (yes/no): ")

    # Increment counter and assign member ID
    member_counter += 1
    member_id = f"CM{member_counter:03d}"

    # Build the record dictionary
    record = {
        "id": member_id,
        "name": name,
        "age": age,
        "gender": gender,
        "household_size": household_size,
        "monthly_income": monthly_income,
        "water_access": water_access,
        "employed": employed
    }

    community_records.append(record)
    print(f"\n  [✓] Member '{name}' registered successfully with ID: {member_id}")


# ============================================================
# FUNCTION 4: Display all community member records
# ============================================================
def view_all_members():
    """Displays all stored community member records."""
    print("\n--- ALL COMMUNITY MEMBER RECORDS ---")

    if not community_records:
        print("  No records found. Please add community members first.")
        return

    for i, member in enumerate(community_records, start=1):
        print(f"\n  Record #{i}")
        print(f"  Member ID       : {member['id']}")
        print(f"  Name            : {member['name']}")
        print(f"  Age             : {member['age']}")
        print(f"  Gender          : {member['gender']}")
        print(f"  Household Size  : {member['household_size']} people")
        print(f"  Monthly Income  : Le {member['monthly_income']:,.2f}")
        print(f"  Clean Water     : {member['water_access'].capitalize()}")
        print(f"  Employed        : {member['employed'].capitalize()}")
        print("  " + "-" * 40)


# ============================================================
# FUNCTION 5: Search for a member by ID
# ============================================================
def search_member():
    """Searches for and displays a specific member record by ID."""
    print("\n--- SEARCH COMMUNITY MEMBER ---")
    search_id = input("  Enter Member ID (e.g. CM001): ").strip().upper()

    found = False
    for member in community_records:
        if member["id"] == search_id:
            found = True

            # Determine vulnerability status using if/elif/else
            if member["water_access"] == "no" and member["employed"] == "no":
                status = "High Vulnerability"
            elif member["water_access"] == "no" or member["employed"] == "no":
                status = "Moderate Vulnerability"
            else:
                status = "Low Vulnerability"

            print(f"\n  [✓] Member Found!")
            print(f"  Member ID       : {member['id']}")
            print(f"  Name            : {member['name']}")
            print(f"  Age             : {member['age']}")
            print(f"  Gender          : {member['gender']}")
            print(f"  Household Size  : {member['household_size']} people")
            print(f"  Monthly Income  : Le {member['monthly_income']:,.2f}")
            print(f"  Clean Water     : {member['water_access'].capitalize()}")
            print(f"  Employed        : {member['employed'].capitalize()}")
            print(f"  Vulnerability   : {status}")
            break

    if not found:
        print(f"  [!] No member found with ID '{search_id}'.")


# ============================================================
# FUNCTION 6: Filter members by category
# ============================================================
def filter_members():
    """Filters and displays members matching a selected vulnerability category."""
    print("\n--- FILTER MEMBERS BY CATEGORY ---")
    print("  1. No clean water access")
    print("  2. Unemployed")
    print("  3. Both (no water AND unemployed)")
    print("  4. Elderly (age 60 and above)")
    print("  5. Large households (6 or more people)")

    choice = input("\n  Select filter (1-5): ").strip()

    results = []

    # Loop through records and apply selected filter
    for member in community_records:
        if choice == "1" and member["water_access"] == "no":
            results.append(member)
        elif choice == "2" and member["employed"] == "no":
            results.append(member)
        elif choice == "3" and member["water_access"] == "no" and member["employed"] == "no":
            results.append(member)
        elif choice == "4" and member["age"] >= 60:
            results.append(member)
        elif choice == "5" and member["household_size"] >= 6:
            results.append(member)

    if not results:
        print("  No members match the selected filter.")
        return

    filter_labels = {
        "1": "No Clean Water Access",
        "2": "Unemployed",
        "3": "No Water AND Unemployed",
        "4": "Elderly (60+)",
        "5": "Large Households (6+ people)"
    }

    label = filter_labels.get(choice, "Unknown")
    print(f"\n  Filter: {label} — {len(results)} member(s) found\n")

    for member in results:
        print(f"  ID: {member['id']}  |  Name: {member['name']}  |  Age: {member['age']}  |  Income: Le {member['monthly_income']:,.2f}  |  Household: {member['household_size']}")
    print()


# ============================================================
# FUNCTION 7: Generate summary/statistical report
# ============================================================
def summary_report():
    """Calculates and displays a statistical summary of all community data."""
    print("\n--- COMMUNITY SUMMARY REPORT ---")

    if not community_records:
        print("  No data available. Please register community members first.")
        return

    total = len(community_records)

    # Accumulators
    total_age = 0
    total_household = 0
    total_income = 0.0
    water_yes = 0
    employed_yes = 0
    male_count = 0
    female_count = 0
    other_count = 0

    # Loop through all records to accumulate statistics
    for member in community_records:
        total_age += member["age"]
        total_household += member["household_size"]
        total_income += member["monthly_income"]

        if member["water_access"] == "yes":
            water_yes += 1
        if member["employed"] == "yes":
            employed_yes += 1

        if member["gender"] == "Male":
            male_count += 1
        elif member["gender"] == "Female":
            female_count += 1
        else:
            other_count += 1

    # Calculated averages
    avg_age = round(total_age / total, 1)
    avg_household = round(total_household / total, 1)
    avg_income = round(total_income / total, 2)
    water_pct = round((water_yes / total) * 100, 1)
    employed_pct = round((employed_yes / total) * 100, 1)

    print(f"\n  Total Members Registered : {total}")
    print(f"  Average Age              : {avg_age} years")
    print(f"  Average Household Size   : {avg_household} people")
    print(f"  Average Monthly Income   : Le {avg_income:,.2f}")
    print(f"  Clean Water Access       : {water_yes} of {total} ({water_pct}%)")
    print(f"  Employed Members         : {employed_yes} of {total} ({employed_pct}%)")
    print(f"\n  Gender Breakdown:")
    print(f"    Male   : {male_count}")
    print(f"    Female : {female_count}")
    print(f"    Other  : {other_count}")
    print(f"\n  Vulnerability Overview:")
    print(f"    No clean water         : {total - water_yes} member(s)")
    print(f"    Unemployed             : {total - employed_yes} member(s)")
    print(f"    No water AND unemployed: {sum(1 for m in community_records if m['water_access'] == 'no' and m['employed'] == 'no')} member(s)")
    print("  " + "-" * 40)


# ============================================================
# MAIN MENU — Entry Point
# ============================================================
def main():
    """Main function: displays the menu and runs the program loop."""
    print("=" * 55)
    print("      COMMUNITY DATA PROCESSING SYSTEM")
    print("=" * 55)

    while True:
        print("\n  MAIN MENU")
        print("  1. Register New Community Member")
        print("  2. View All Member Records")
        print("  3. Search Member by ID")
        print("  4. Filter Members by Category")
        print("  5. Generate Summary Report")
        print("  6. Exit")

        choice = input("\n  Enter your choice (1-6): ").strip()

        if choice == "1":
            add_member()
        elif choice == "2":
            view_all_members()
        elif choice == "3":
            search_member()
        elif choice == "4":
            filter_members()
        elif choice == "5":
            summary_report()
        elif choice == "6":
            print("\n  Exiting system. Goodbye!\n")
            break
        else:
            print("  [!] Invalid choice. Please enter a number from 1 to 6.")


# ============================================================
# Run the program
# ============================================================
if __name__ == "__main__":
    main()
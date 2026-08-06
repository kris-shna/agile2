import json


def calculate_research_score(faculty):
    """1. Calculate a research score"""
    return (
        0.4 * faculty["Number of Publications"]
        + 0.3 * faculty["H-index"]
        + 0.3 * faculty["Industry Collaboration Score"]
    )


def allocate_grants(faculty_list):
    """2. Allocate grants according to research score"""
    for faculty in faculty_list:
        try:
            budget = float(faculty["Project Budget Requested"])
            if budget < 0:
                raise ValueError("Budget cannot be negative.")

            score = calculate_research_score(faculty)
            faculty["Research Score"] = round(score, 2)

            # Allocation logic based on score
            if score >= 80:
                allocated = budget * 1.0
            elif score >= 50:
                allocated = budget * 0.75
            else:
                allocated = budget * 0.50

            faculty["Allocated Grant"] = round(allocated, 2)

        except (ValueError, TypeError) as e:
            # 10. Handle invalid budget
            print(
                f"Error in Faculty ID {faculty.get('Faculty ID')}: Invalid budget value ({faculty.get('Project Budget Requested')}). {e}"
            )
            faculty["Project Budget Requested"] = 0.0
            faculty["Research Score"] = 0.0
            faculty["Allocated Grant"] = 0.0


def display_high_grants(faculty_list, threshold=100000):
    """3. Display faculty receiving grants above $100,000"""
    print(f"\n--- Faculty Receiving Grants Above ${threshold:,.2f} ---")
    found = False
    for f in faculty_list:
        if f.get("Allocated Grant", 0) > threshold:
            print(
                f"ID: {f['Faculty ID']} | Name: {f['Faculty Name']} | Grant: ${f['Allocated Grant']:,.2f}"
            )
            found = True
    if not found:
        print("No faculty members found above this threshold.")


def find_max_funding_department(faculty_list):
    """4. Find the department receiving maximum funding"""
    dept_funding = {}
    for f in faculty_list:
        dept = f["Department"]
        grant = f.get("Allocated Grant", 0)
        dept_funding[dept] = dept_funding.get(dept, 0) + grant

    if not dept_funding:
        return None, 0

    max_dept = max(dept_funding, key=dept_funding.get)
    return max_dept, dept_funding[max_dept]


def rank_faculty(faculty_list):
    """5. Rank faculty members based on Research Score"""
    return sorted(
        faculty_list, key=lambda x: x.get("Research Score", 0), reverse=True
    )


def calculate_average_score(faculty_list):
    """6. Calculate average research score"""
    if not faculty_list:
        return 0
    total_score = sum(f.get("Research Score", 0) for f in faculty_list)
    return round(total_score / len(faculty_list), 2)


def identify_top_performer(ranked_list):
    """7. Identify the top performer"""
    if not ranked_list:
        return None
    return ranked_list[0]


def save_rankings(ranked_list, filename="rankings.json"):
    """8. Save the rankings to a file"""
    try:
        with open(filename, "w") as file:
            json.dump(ranked_list, file, indent=4)
        print(f"\nRankings successfully saved to {filename}")
    except IOError as e:
        print(f"Error saving file: {e}")


def read_rankings(filename="rankings.json"):
    """9. Read the rankings back"""
    try:
        with open(filename, "r") as file:
            data = json.load(file)
        print(f"\nSuccessfully read rankings from {filename}")
        return data
    except FileNotFoundError:
        print(f"File {filename} not found.")
        return []
    except json.JSONDecodeError:
        print("Error decoding JSON from the file.")
        return []


if __name__ == "__main__":
    # Sample dataset including an invalid budget case for testing error handling (Requirement 10)
    faculty_data = [
        {
            "Faculty ID": "F001",
            "Faculty Name": "Dr. Alice Smith",
            "Department": "Computer Science",
            "Number_of_Publications": 25,
            "H-index": 15,
            "Project Budget Requested": 120000,
            "Industry Collaboration Score": 85,
        },
        {
            "Faculty ID": "F002",
            "Faculty Name": "Dr. Bob Jones",
            "Department": "Mechanical Engineering",
            "Number_of_Publications": 10,
            "H-index": 8,
            "Project Budget Requested": 95000,
            "Industry Collaboration Score": 40,
        },
        {
            "Faculty ID": "F003",
            "Faculty Name": "Dr. Carol White",
            "Department": "Computer Science",
            "Number_of_Publications": 30,
            "H-index": 20,
            "Project Budget Requested": "INVALID_BUDGET",
            "Industry Collaboration Score": 90,
        },
    ]

    # Standardize keys to match instructions
    for f in faculty_data:
        if "Number_of_Publications" in f:
            f["Number of Publications"] = f.pop("Number_of_Publications")

    print("--- Processing Faculty Research Data ---")
    allocate_grants(faculty_data)

    display_high_grants(faculty_data, 50000)

    max_dept, max_funding = find_max_funding_department(faculty_data)
    print(
        f"\nDepartment with Maximum Funding: {max_dept} (${max_funding:,.2f})"
    )

    ranked_faculty = rank_faculty(faculty_data)

    print("\n--- Faculty Rankings ---")
    for idx, f in enumerate(ranked_faculty, 1):
        print(
            f"{idx}. {f['Faculty Name']} - Score: {f.get('Research Score', 0)}"
        )

    avg_score = calculate_average_score(faculty_data)
    print(f"\nAverage Research Score: {avg_score}")

    top_performer = identify_top_performer(ranked_faculty)
    if top_performer:
        print(f"Top Performer: {top_performer['Faculty Name']}")

    save_rankings(ranked_faculty)
    _ = read_rankings()

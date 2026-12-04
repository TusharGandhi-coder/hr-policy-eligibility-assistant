import pymupdf
import pandas as pd


PDF_PATH = "data/Employee-Handbook-for-Nonprofits-and-Small-Businesses.pdf"
OUTPUT_PATH = "data/hr_policies.csv"


# Open PDF
document = pymupdf.open(PDF_PATH)


def extract_section(start_marker, end_marker, start_page, end_page):
    pages = []

    for page_number in range(start_page, end_page + 1):
        page = document[page_number - 1]
        page_text = page.get_text("text")
        pages.append(page_text)

    combined_text = "\n".join(pages)

    start = combined_text.find(start_marker)

    if start == -1:
        print(f"Start marker not found: {start_marker}")
        return None

    if end_marker:
        end = combined_text.find(end_marker)

        if end == -1:
            print(f"End marker not found: {end_marker}")
            return None
    else:
        end = len(combined_text)

    return combined_text[start:end].strip()
# --------------------------------------------------
# POLICY CONFIGURATION
# --------------------------------------------------

policies = [

    {
        "policy_id": "HR007",
        "category": "Payroll and Overtime",
        "policy_name": "Overtime",
        "start_marker": "D. Overtime",
        "end_marker": "BENEFITS AND LEAVES OF ABSENCE",
        "start_page": 12,
        "end_page": 12,
        "eligibility_criteria": "Overtime eligibility depends on employee classification and applicable overtime rules."
    },

    {
        "policy_id": "HR009",
        "category": "Benefits and Leaves",
        "policy_name": "Vacation Benefits",
        "start_marker": "B. Vacation Benefits",
        "end_marker": "C. Holidays",
        "start_page": 13,
        "end_page": 14,
        "eligibility_criteria": "All regular full-time employees are eligible for vacation benefits. There is a 90-calendar-day waiting period before vacation time can be used."
    },

    {
        "policy_id": "HR010",
        "category": "Benefits and Leaves",
        "policy_name": "Holidays",
        "start_marker": "C. Holidays",
        "end_marker": "D. Sick Leave Benefits",
        "start_page": 14,
        "end_page": 15,
        "eligibility_criteria": "Holiday benefits are provided to eligible employees according to the handbook's holiday and attendance requirements."
    },

    {
        "policy_id": "HR011",
        "category": "Benefits and Leaves",
        "policy_name": "Sick Leave Benefits",
        "start_marker": "D. Sick Leave Benefits",
        "end_marker": "E. Workers’ Compensation Insurance",
        "start_page": 15,
        "end_page": 16,
        "eligibility_criteria": "Employees, including part-time and temporary employees, qualify to accrue paid sick leave under the policy. Employees may take accrued sick leave after working at least 90 calendar days."
    },

    {
        "policy_id": "HR012",
        "category": "Benefits and Leaves",
        "policy_name": "Workers’ Compensation Insurance",
        "start_marker": "E. Workers’ Compensation Insurance",
        "end_marker": "F. Health Insurance",
        "start_page": 16,
        "end_page": 17,
        "eligibility_criteria": "Work-related injuries or illnesses are covered under the organization's workers' compensation program, subject to the policy terms."
    },

    {
        "policy_id": "HR013",
        "category": "Benefits and Leaves",
        "policy_name": "Health Insurance",
        "start_marker": "F. Health Insurance",
        "end_marker": "G. Jury and Witness Duty",
        "start_page": 17,
        "end_page": 17,
        "eligibility_criteria": "Employees regularly working at least 30 hours per week and their dependents are eligible to participate, subject to the insurance plan's terms and conditions."
    },

    {
        "policy_id": "HR014",
        "category": "Benefits and Leaves",
        "policy_name": "Jury and Witness Duty",
        "start_marker": "G. Jury and Witness Duty",
        "end_marker": "H. Family Care, Medical, and Military Family Leave",
        "start_page": 17,
        "end_page": 18,
        "eligibility_criteria": "Regular full-time employees who have completed at least 90 calendar days of employment are eligible for the specified paid jury-duty leave."
    },

    {
        "policy_id": "HR015",
        "category": "Benefits and Leaves",
        "policy_name": "Family Care, Medical, and Military Family Leave",
        "start_marker": "H. Family Care, Medical, and Military Family Leave",
        "end_marker": "I. Pregnancy Leave",
        "start_page": 18,
        "end_page": 26,
        "eligibility_criteria": "Eligibility includes the handbook's stated employment-duration, hours-worked, and covered-worksite requirements, subject to the applicable leave provisions."
    },

    {
        "policy_id": "HR016",
        "category": "Benefits and Leaves",
        "policy_name": "Pregnancy Leave",
        "start_marker": "I. Pregnancy Leave",
        "end_marker": "J. Other Disability Leaves",
        "start_page": 26,
        "end_page": 28,
        "eligibility_criteria": "Pregnancy-related disability leave is provided according to the applicable policy and legal requirements described in the handbook."
    },

    {
        "policy_id": "HR017",
        "category": "Benefits and Leaves",
        "policy_name": "Other Disability Leaves",
        "start_marker": "J. Other Disability Leaves",
        "end_marker": "K. Military Leave",
        "start_page": 28,
        "end_page": 28,
        "eligibility_criteria": "Disability leave is provided as described in the handbook to reasonably accommodate qualifying employees."
    },

    {
        "policy_id": "HR018",
        "category": "Benefits and Leaves",
        "policy_name": "Military Leave",
        "start_marker": "K. Military Leave",
        "end_marker": "L. Bereavement Leave",
        "start_page": 28,
        "end_page": 28,
        "eligibility_criteria": "Military leave is provided according to the applicable military-leave requirements described in the handbook."
    },

    {
        "policy_id": "HR019",
        "category": "Benefits and Leaves",
        "policy_name": "Bereavement Leave",
        "start_marker": "L. Bereavement Leave",
        "end_marker": "M. Time Off To Vote",
        "start_page": 28,
        "end_page": 28,
        "eligibility_criteria": "Bereavement leave is available according to the conditions described in the handbook."
    },

    {
        "policy_id": "HR020",
        "category": "Benefits and Leaves",
        "policy_name": "Time Off To Vote",
        "start_marker": "M. Time Off To Vote",
        "end_marker": "N. Time Off for School Activities/Suspension",
        "start_page": 28,
        "end_page": 29,
        "eligibility_criteria": "Time off to vote is provided according to the requirements described in the handbook."
    },

    {
        "policy_id": "HR021",
        "category": "Benefits and Leaves",
        "policy_name": "Time Off for School Activities",
        "start_marker": "N. Time Off for School Activities/Suspension",
        "end_marker": "STANDARDS OF CONDUCT",
        "start_page": 29,
        "end_page": 29,
        "eligibility_criteria": "Eligible employees may request time off for qualifying school activities or suspension-related circumstances according to the handbook."
    }
]


# --------------------------------------------------
# BUILD DATASET
# --------------------------------------------------

dataset = []

for policy_info in policies:

    print(f"Extracting {policy_info['policy_id']} - {policy_info['policy_name']}...")

    policy_text = extract_section(
        policy_info["start_marker"],
        policy_info["end_marker"],
        policy_info["start_page"],
        policy_info["end_page"]
    )

    if policy_text is None:
        print("Skipped.\n")
        continue

    record = {
        "policy_id": policy_info["policy_id"],
        "category": policy_info["category"],
        "policy_name": policy_info["policy_name"],
        "policy_text": policy_text,
        "eligibility_criteria": policy_info["eligibility_criteria"],
        "source_page": f"{policy_info['start_page']}-{policy_info['end_page']}"
    }

    dataset.append(record)


# Convert to DataFrame
df = pd.DataFrame(dataset)


# Save final dataset
df.to_csv(
    OUTPUT_PATH,
    index=False,
    encoding="utf-8"
)


print("\n================================")
print("FINAL DATASET CREATED")
print("================================")

print(f"Total policies: {len(df)}")
print(f"Saved to: {OUTPUT_PATH}")

print("\nPolicies:")
print(df[["policy_id", "policy_name", "source_page"]].to_string(index=False))
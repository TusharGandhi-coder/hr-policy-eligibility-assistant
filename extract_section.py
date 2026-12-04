import pymupdf
import pandas as pd


pdf_path = "data/Employee-Handbook-for-Nonprofits-and-Small-Businesses.pdf"

document = pymupdf.open(pdf_path)

pages = []

for page_number in range(13, 15):
    page = document[page_number - 1]
    page_text = page.get_text("text")
    pages.append(page_text)

vacation_text = "\n".join(pages)


start_marker = "B. Vacation Benefits"
end_marker = "C. Holidays"

start = vacation_text.find(start_marker)
end = vacation_text.find(end_marker)

if start == -1:
    print("Vacation section start not found.")
elif end == -1:
    print("Vacation section end not found.")
else:
    vacation_policy = vacation_text[start:end]

    policy = {
        "policy_id": "HR009",
        "category": "Benefits and Leaves",
        "policy_name": "Vacation Benefits",
        "policy_text": vacation_policy,
        "eligibility_criteria": "All regular full-time employees are eligible for vacation benefits. There is a 90-calendar-day waiting period before vacation time can be used.",
        "source_page": "13-14"
    }

    df = pd.DataFrame([policy])

    df.to_csv(
        "data/hr_policies.csv",
        index=False,
        encoding="utf-8"
    )

    print("Policy added successfully.")
    print(df)
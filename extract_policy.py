import fitz


pdf_path = "data/Employee-Handbook-for-Nonprofits-and-Small-Businesses.pdf"

document = fitz.open(pdf_path)

print("Total pages:", len(document))

text = ""

for page_number, page in enumerate(document, start=1):

    page_text = page.get_text("text")

    text += f"\n\n===== PAGE {page_number} =====\n\n"
    text += page_text


with open("data/raw_policy_text.txt", "w", encoding="utf-8") as file:
    file.write(text)


print("Extraction completed.")
print("Saved to: data/raw_policy_text.txt")
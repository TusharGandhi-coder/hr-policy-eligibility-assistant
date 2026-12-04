import re


# Read the raw extracted text
with open("data/raw_policy_text.txt", "r", encoding="utf-8") as file:
    text = file.read()


# Fix spaces that were incorrectly inserted inside words
text = re.sub(r"(?<=\w) (?=\w)", " ", text)


# Remove excessive spaces at the beginning/end of lines
lines = text.splitlines()

cleaned_lines = []

for line in lines:
    line = line.strip()

    if line:
        cleaned_lines.append(line)


# Join the cleaned lines
cleaned_text = "\n".join(cleaned_lines)


# Save cleaned text
with open("data/clean_policy_text.txt", "w", encoding="utf-8") as file:
    file.write(cleaned_text)


print("Cleaning completed.")
print("Saved to: data/clean_policy_text.txt")
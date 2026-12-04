
import pandas as pd
import re

# 1. Load all HR policies
df = pd.read_csv("data/hr_policies.csv")

# 2. Store all generated chunks
all_chunks = []

# 3. Process every policy
for _, row in df.iterrows():

    policy_id = row["policy_id"]
    policy_name = row["policy_name"]
    text = row["policy_text"]

    # 4. Clean whitespace
    cleaned_text = re.sub(r"\s+", " ", str(text)).strip()

    # 5. Split into words
    words = cleaned_text.split()

    # 6. Chunk settings
    chunk_size = 100
    overlap = 20
    start = 0
    chunk_number = 1

    # 7. Generate chunks
    while start < len(words):

        end = start + chunk_size
        chunk_text = " ".join(words[start:end])

        # 8. Attach metadata
        all_chunks.append({
            "policy_id": policy_id,
            "policy_name": policy_name,
            "chunk_id": chunk_number,
            "text": chunk_text
        })

        chunk_number += 1
        start += chunk_size - overlap

# 9. Convert chunks into a DataFrame
chunks_df = pd.DataFrame(all_chunks)

# 10. Save the final dataset
chunks_df.to_csv("data/hr_chunks.csv", index=False)

print("CHUNKING COMPLETED")
print("Total policies:", len(df))
print("Total chunks:", len(chunks_df))
print("Saved to: data/hr_chunks.csv")


import faiss
import numpy as np
import pandas as pd
from sentence_transformers import SentenceTransformer

# 1. Load the saved FAISS index
index = faiss.read_index("data/hr_policy.index")

# 2. Load the original text chunks
chunks_df = pd.read_csv("data/hr_chunks.csv")

# 3. Load the same embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 4. Ask an employee question
question = input("Enter your HR question: ")

# 5. Convert question into an embedding
query_embedding = model.encode([question])

# 6. Convert to float32 and normalize
query_embedding = np.asarray(query_embedding, dtype="float32")
faiss.normalize_L2(query_embedding)

# 7. Search for the 3 most similar chunks
scores, indices = index.search(query_embedding, 3)

# 8. Display the results
print("\nMOST RELEVANT HR POLICIES\n")

for rank, idx in enumerate(indices[0]):
    result = chunks_df.iloc[idx]

    print(f"Result {rank + 1}")
    print("Policy ID:", result["policy_id"])
    print("Policy Name:", result["policy_name"])
    print("Similarity Score:", round(float(scores[0][rank]), 4))
    print("Relevant Text:", result["text"])
    print("-" * 60)

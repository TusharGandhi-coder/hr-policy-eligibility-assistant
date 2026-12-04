
import faiss
import numpy as np
import pandas as pd

# 1. Load embeddings and chunk information
embeddings = np.load("data/hr_embeddings.npy")
chunks_df = pd.read_csv("data/hr_chunks.csv")

# 2. Convert embeddings to float32
embeddings = np.asarray(embeddings, dtype="float32")

# 3. Normalize vectors
faiss.normalize_L2(embeddings)

# 4. Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatIP(dimension)

# 5. Add vectors to index
index.add(embeddings)

# 6. Save the index
faiss.write_index(index, "data/hr_policy.index")

# 7. Display results
print("FAISS INDEX CREATED SUCCESSFULLY")
print("Total vectors:", index.ntotal)
print("Vector dimensions:", dimension)
print("Total chunks:", len(chunks_df))
print("Saved to: data/hr_policy.index")

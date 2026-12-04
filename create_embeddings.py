
import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer

# 1. Load our HR chunks
df = pd.read_csv("data/hr_chunks.csv")

# 2. Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# 3. Extract text from all chunks
texts = df["text"].tolist()

# 4. Generate embeddings
embeddings = model.encode(
    texts,
    show_progress_bar=True
)

# 5. Save embeddings
np.save("data/hr_embeddings.npy", embeddings)

# 6. Display results
print("EMBEDDINGS GENERATED SUCCESSFULLY")
print("Total chunks:", len(texts))
print("Embedding shape:", embeddings.shape)
print("Saved to: data/hr_embeddings.npy")

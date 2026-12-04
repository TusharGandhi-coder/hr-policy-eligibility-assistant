
import os
from pathlib import Path

import faiss
import numpy as np
import pandas as pd

from google import genai
from dotenv import load_dotenv

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data"

# Load environment variables
load_dotenv(BASE_DIR / ".env")

# Load saved policy data
index = faiss.read_index(str(DATA_DIR / "hr_policy.index"))
chunks_df = pd.read_csv(DATA_DIR / "hr_chunks.csv")

# Initialize these only when needed
model = None
client = None


def ask_hr_question(question):
    global model, client

    # Load embedding model only when first question arrives
    if model is None:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("all-MiniLM-L6-v2")

    # Initialize Gemini client only when needed
    if client is None:
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            raise ValueError("GEMINI_API_KEY is missing")
        client = genai.Client(api_key=api_key)

    # Convert question into embedding
    query_embedding = model.encode([question])
    query_embedding = np.asarray(query_embedding, dtype="float32")
    faiss.normalize_L2(query_embedding)

    # Retrieve top 3 relevant chunks
    scores, indices = index.search(query_embedding, 3)

    retrieved_chunks = []

    for idx in indices[0]:
        if idx == -1:
            continue

        result = chunks_df.iloc[idx]

        retrieved_chunks.append(
            f"""
Policy ID: {result['policy_id']}
Policy Name: {result['policy_name']}
Policy Text: {result['text']}
"""
        )

    context = "\n".join(retrieved_chunks)

    prompt = f"""
You are an HR policy assistant.
Answer using ONLY the policy information below.

If information is unavailable, clearly say the handbook
does not provide enough information.

Do not invent rules, benefits, or eligibility.

POLICY INFORMATION:
{context}

EMPLOYEE QUESTION:
{question}

Give a simple and clear answer.
"""

    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=prompt
    )

    return {
        "answer": response.output_text,
        "sources": retrieved_chunks
    }

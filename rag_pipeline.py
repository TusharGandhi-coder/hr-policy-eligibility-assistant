
import os
from pathlib import Path

import faiss
import numpy as np
import pandas as pd
from dotenv import load_dotenv
from google import genai
from google.genai import types

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "Data"

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing")

client = genai.Client(api_key=api_key)

index = faiss.read_index(str(DATA_DIR / "hr_policy.index"))
chunks_df = pd.read_csv(DATA_DIR / "hr_chunks.csv")


def ask_hr_question(question):
    # Embed the employee's question in the same 768D space
    result = client.models.embed_content(
        model="gemini-embedding-001",
        contents=question,
        config=types.EmbedContentConfig(
            task_type="RETRIEVAL_QUERY",
            output_dimensionality=768
        )
    )

    query_embedding = np.asarray(
        [result.embeddings[0].values],
        dtype="float32"
    )
    faiss.normalize_L2(query_embedding)

    # Retrieve the three most relevant policy chunks
    scores, indices = index.search(query_embedding, 3)

    retrieved_chunks = []

    for idx in indices[0]:
        if idx == -1:
            continue

        result = chunks_df.iloc[idx]
        retrieved_chunks.append(
            f"Policy ID: {result['policy_id']}\n"
            f"Policy Name: {result['policy_name']}\n"
            f"Policy Text: {result['text']}"
        )

    context = "\n\n".join(retrieved_chunks)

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

    return response.output_text

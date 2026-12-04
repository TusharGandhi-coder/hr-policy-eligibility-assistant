import os
import faiss
import numpy as np
import pandas as pd

from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv

# Load API key
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

# Load saved data
index = faiss.read_index("Data/hr_policy.index")
chunks_df = pd.read_csv("Data/hr_chunks.csv")

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def ask_hr_question(question):

    # Convert question into embedding
    query_embedding = model.encode([question])

    query_embedding = np.asarray(
        query_embedding,
        dtype="float32"
    )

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

    # Ask Gemini using retrieved policy context
    prompt = f"""
    You are an HR policy assistant.

    Answer the employee's question using ONLY the
    policy information provided below.

    If the answer is not available in the provided
    information, clearly say that the handbook does
    not provide enough information.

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

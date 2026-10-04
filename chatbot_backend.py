import requests
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
KNOWLEDGE_FILE = BASE_DIR / "knowledge" / "pcos_knowledge.txt"

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


# --------------------------------------------------
# Load knowledge base
# --------------------------------------------------

def load_knowledge():
    with open(KNOWLEDGE_FILE, "r", encoding="utf-8") as file:
        text = file.read()

    return text


# --------------------------------------------------
# Split knowledge into chunks
# --------------------------------------------------

def create_chunks(text, max_chars=1200):
    sections = text.split("\n\n")

    chunks = []

    current_chunk = ""

    for section in sections:

        section = section.strip()

        if not section:
            continue

        if len(current_chunk) + len(section) <= max_chars:
            current_chunk += section + "\n\n"
        else:
            if current_chunk:
                chunks.append(current_chunk.strip())

            current_chunk = section + "\n\n"

    if current_chunk:
        chunks.append(current_chunk.strip())

    return chunks


# --------------------------------------------------
# Retrieve relevant knowledge
# --------------------------------------------------

def retrieve_context(question, chunks, top_k=3):

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    documents = chunks + [question]

    matrix = vectorizer.fit_transform(documents)

    similarities = cosine_similarity(
        matrix[-1],
        matrix[:-1]
    )[0]

    top_indices = similarities.argsort()[-top_k:][::-1]

    selected_chunks = [
        chunks[i]
        for i in top_indices
        if similarities[i] > 0
    ]

    return "\n\n".join(selected_chunks)


# --------------------------------------------------
# Generate response using Ollama
# --------------------------------------------------

def generate_response(question, context):

    prompt = f"""
You are a PCOS educational chatbot.

Use the provided PCOS knowledge base as your primary source.

IMPORTANT RULES:
- Give educational information about PCOS, diet, exercise,
  sleep and lifestyle.
- Do not diagnose PCOS.
- Do not prescribe medication.
- Do not recommend medication doses.
- Do not tell users to stop or change prescribed medication.
- Do not claim that one symptom or one laboratory value
  proves PCOS.
- If the available information is insufficient, say so.
- Encourage consultation with a qualified healthcare
  professional when appropriate.
- Do not invent information that is not supported by the
  knowledge base.
- Keep answers clear and understandable.

PCOS KNOWLEDGE BASE:
--------------------
{context}

USER QUESTION:
--------------
{question}

Answer the user's question using the knowledge above.
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL_NAME,
            "prompt": prompt,
            "stream": False
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["response"].strip()


# --------------------------------------------------
# Main chatbot function
# --------------------------------------------------

def ask_chatbot(question):

    knowledge = load_knowledge()

    chunks = create_chunks(knowledge)

    context = retrieve_context(
        question,
        chunks,
        top_k=3
    )

    if not context:
        context = knowledge[:4000]

    answer = generate_response(
        question,
        context
    )

    return answer


# --------------------------------------------------
# Test
# --------------------------------------------------

if __name__ == "__main__":

    question = input("Ask a PCOS question: ")

    answer = ask_chatbot(question)

    print("\nCHATBOT:\n")
    print(answer)
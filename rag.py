import os
from pypdf import PdfReader
import chromadb
from sentence_transformers import SentenceTransformer
from google import genai
from dotenv import load_dotenv

load_dotenv()
gemini = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

embedder = SentenceTransformer("all-MiniLM-L6-v2")
client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection("docs")


def chunk_text(text, size=500, overlap=100):
    words = text.split()
    chunks = []
    start = 0
    while start < len(words):
        chunks.append(" ".join(words[start:start + size]))
        start += size - overlap
    return chunks


def ingest(folder="docs"):
    for filename in os.listdir(folder):
        if not filename.lower().endswith(".pdf"):
            continue
        reader = PdfReader(os.path.join(folder, filename))
        for page_num, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""
            for i, chunk in enumerate(chunk_text(text)):
                collection.upsert(
                    ids=[f"{filename}-{page_num}-{i}"],
                    documents=[chunk],
                    embeddings=[embedder.encode(chunk).tolist()],
                    metadatas=[{"source": filename, "page": page_num}],
                )
    print("Ingestion done.")


def ask(question, top_k=4):
    q_emb = embedder.encode(question).tolist()
    results = collection.query(query_embeddings=[q_emb], n_results=top_k)
    docs = results["documents"][0]
    metas = results["metadatas"][0]

    context = "\n\n".join(docs)
    prompt = (
        "Answer the question using ONLY the context below. "
        "If the answer is not in the context, say you don't know.\n\n"
        f"Context:\n{context}\n\nQuestion: {question}"
    )
    answer = gemini.models.generate_content(
        model="gemini-3.8-flash", contents=prompt
    ).text
    sources = sorted({f"{m['source']} (page {m['page']})" for m in metas})
    return answer, sources


if __name__ == "__main__":
    ingest()

import pymupdf
import faiss

import os
import psutil

def check_memory(stage):
    process = psutil.Process(os.getpid())
    memory_mb = process.memory_info().rss / (1024 * 1024)

    print(f"MEMORY - {stage}: {memory_mb:.2f} MB", flush=True)


model = None
chunks = []
index = None


def get_model():
    global model

    if model is None:
        check_memory("Before model loading")

        from sentence_transformers import SentenceTransformer

        model = SentenceTransformer(
            "sentence-transformers/paraphrase-MiniLM-L3-v2",
            device="cpu"
        )

        check_memory("After model loading")

    return model


def extract_pdf_text(pdf_content):
    with pymupdf.open(stream=pdf_content, filetype="pdf") as document:
        pages = []

        for page in document:
            pages.append(page.get_text())

    return "\n".join(pages)


def split_text(text):
    chunks = []

    chunk_size = 500
    overlap = 50
    start = 0

    while start < len(text):
        chunk = text[start:start + chunk_size]
        chunks.append(chunk)
        start += chunk_size - overlap

    return chunks

def create_embeddings(text_chunks):
    embeddings = get_model().encode(
        text_chunks,
        batch_size=1,
        show_progress_bar=False,
        convert_to_numpy=True
    )
    return embeddings

def create_faiss_index(embeddings):
    embeddings = embeddings.astype("float32")

    dimension = embeddings.shape[1]

    new_index = faiss.IndexFlatL2(dimension)

    new_index.add(embeddings)

    return new_index

def process_pdf(pdf_content):
    global chunks, index

    check_memory("Before PDF extraction")

    extracted_text = extract_pdf_text(pdf_content)
    check_memory("After PDF extraction")

    chunks = split_text(extracted_text)
    check_memory("After text chunking")

    del extracted_text

    embeddings = create_embeddings(chunks)
    check_memory("After embedding generation")

    index = create_faiss_index(embeddings)

    del embeddings

    check_memory("After FAISS indexing")

    return len(chunks)

def search_similar_chunks(question):
    if index is None:
        return []

    query_embedding = get_model().encode([question])

    distances, indices = index.search(query_embedding, 3)

    results = []

    for i in indices[0]:
        if i != -1:
            results.append(chunks[i])

    return results

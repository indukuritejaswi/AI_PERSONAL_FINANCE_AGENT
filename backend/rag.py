
import pymupdf
import os
import psutil

from rank_bm25 import BM25Okapi


def check_memory(stage):
    process = psutil.Process(os.getpid())
    memory_mb = process.memory_info().rss / (1024 * 1024)

    print(f"MEMORY - {stage}: {memory_mb:.2f} MB", flush=True)


chunks = []
bm25 = None


def extract_pdf_text(pdf_content):
    with pymupdf.open(stream=pdf_content, filetype="pdf") as document:
        pages = []

        for page in document:
            pages.append(page.get_text())

    return "\n".join(pages)


def split_text(text):
    text_chunks = []

    chunk_size = 500
    overlap = 50
    start = 0

    while start < len(text):
        chunk = text[start:start + chunk_size]
        text_chunks.append(chunk)
        start += chunk_size - overlap

    return text_chunks


def create_bm25_index(text_chunks):
    tokenized_chunks = [
        chunk.lower().split()
        for chunk in text_chunks
    ]

    return BM25Okapi(tokenized_chunks)


def process_pdf(pdf_content):
    global chunks, bm25

    check_memory("Before PDF extraction")

    extracted_text = extract_pdf_text(pdf_content)

    check_memory("After PDF extraction")

    chunks = split_text(extracted_text)

    check_memory("After text chunking")

    del extracted_text

    bm25 = create_bm25_index(chunks)

    check_memory("After BM25 indexing")

    return len(chunks)


def search_similar_chunks(question):
    if bm25 is None:
        return []

    tokenized_question = question.lower().split()

    scores = bm25.get_scores(tokenized_question)

    top_indices = scores.argsort()[::-1][:3]

    results = []

    for i in top_indices:
        if scores[i] > 0:
            results.append(chunks[i])

    return results

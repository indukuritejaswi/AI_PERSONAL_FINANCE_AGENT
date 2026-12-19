
import pymupdf
import faiss

model = None
chunks = []
index = None


def get_model():
    global model

    if model is None:
        from sentence_transformers import SentenceTransformer
        model = SentenceTransformer("sentence-transformers/paraphrase-MiniLM-L3-v2",device="cpu")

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

    import gc

    extracted_text = extract_pdf_text(pdf_content)

    chunks = split_text(extracted_text)

    del extracted_text
    gc.collect()

    embeddings = create_embeddings(chunks)

    index = create_faiss_index(embeddings)

    del embeddings
    gc.collect()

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

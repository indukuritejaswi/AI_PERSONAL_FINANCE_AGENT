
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
    document = pymupdf.open(stream=pdf_content, filetype="pdf")

    text = ""

    for page in document:
        text += page.get_text()

    document.close()

    return text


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
        batch_size=4,
        show_progress_bar=False
    )
    return embeddings

def create_faiss_index(embeddings):
    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    return index


def process_pdf(pdf_content):
    global chunks, index

    extracted_text = extract_pdf_text(pdf_content)

    chunks = split_text(extracted_text)

    embeddings = create_embeddings(chunks)

    index = create_faiss_index(embeddings)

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

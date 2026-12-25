from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

# The local embedding model. Constructing it downloads the weights once
# (~90MB) into the Hugging Face cache (~/.cache/huggingface), then loads them
# into memory. Runs on your CPU — no API call, no key. Built once at import,
# same "build once" pattern as the ChatAnthropic model in llm.py.
embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")


def load_chunks(path: str = "data/handbook.md") -> list[Document]:
    """Read the document and split it into overlapping chunks (Stage 7a)."""
    with open(path) as f:
        content = f.read()
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    return splitter.create_documents([content])


def build_store(path: str = "data/handbook.md") -> InMemoryVectorStore:
    """Embed every chunk and load them into an in-memory vector store (Stage 7b).

    from_documents() does the whole index-time phase in one call:
    for each chunk it runs the embedder on .page_content, then stores
    {vector, text, metadata} keyed for similarity search.
    """
    chunks = load_chunks(path)
    return InMemoryVectorStore.from_documents(chunks, embeddings)


if __name__ == "__main__":
    store = build_store()

    query = "how many paid vacation days do employees get?"
    # query-time: embed the question, return the k nearest chunks by vector distance
    matches = store.similarity_search(query, k=2)

    print(f"query: {query!r}\n")
    for i, doc in enumerate(matches):
        print(f"--- match {i} ({len(doc.page_content)} chars) ---")
        print(doc.page_content)
        print()

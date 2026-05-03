from ingestion.loaders import (
    load_pdfs,
    load_markdown,
    load_text,
    load_websites
)
from ingestion.chunker import chunk_documents


def ingest_all(web_urls=None):

    print("📂 Loading PDFs...")
    pdf_docs = load_pdfs()

    print("📝 Loading Markdown...")
    md_docs = load_markdown()

    print("📄 Loading Text files...")
    txt_docs = load_text()

    web_docs = []
    if web_urls:
        print("🌐 Loading Websites...")
        web_docs = load_websites(web_urls)

    all_docs = pdf_docs + md_docs + txt_docs + web_docs

    print(f"📊 Total documents loaded: {len(all_docs)}")

    chunks = chunk_documents(all_docs)

    print(f"🧠 Total chunks created: {len(chunks)}")

    return chunks


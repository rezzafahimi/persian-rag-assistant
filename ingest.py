import unicodedata
from pathlib import Path
from pypdf import PdfReader

DATA_DIR = Path("data")
CHUNK_SIZE = 500   # تعداد کاراکتر هر تکه
OVERLAP = 100      # هم‌پوشانی بین تکه‌ها


def read_pdf(path):
    """متن هر صفحه را برمی‌گرداند."""
    reader = PdfReader(path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = unicodedata.normalize("NFKC", page.extract_text() or "")
        pages.append((number, text))
    return pages


def split_text(text, size=CHUNK_SIZE, overlap=OVERLAP):
    """متن را به تکه‌های هم‌پوشان تقسیم می‌کند."""
    chunks = []
    start = 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks


def main():
    all_chunks = []
    for pdf in DATA_DIR.glob("*.pdf"):
        for page_number, text in read_pdf(pdf):
            for chunk in split_text(text):
                all_chunks.append(
                    {"source": pdf.name, "page": page_number, "text": chunk}
                )
    print(f"تعداد تکه‌ها: {len(all_chunks)}")
    if all_chunks:
        print(all_chunks[0])


if __name__ == "__main__":
    main()
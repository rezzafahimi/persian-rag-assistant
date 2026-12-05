import numpy as np
from sentence_transformers import SentenceTransformer
from ingest import DATA_DIR, read_pdf, split_text

MODEL_NAME = "intfloat/multilingual-e5-small"


def load_chunks():
    chunks = []
    for pdf in DATA_DIR.glob("*.pdf"):
        for page_number, text in read_pdf(pdf):
            for piece in split_text(text):
                chunks.append(
                    {"source": pdf.name, "page": page_number, "text": piece}
                )
    return chunks


def main():
    chunks = load_chunks()
    print(f"{len(chunks)} تکه آماده شد. در حال بارگذاری مدل...")
    model = SentenceTransformer(MODEL_NAME)

    # مدل e5 برای متن‌ها پیشوند passage: و برای سؤال‌ها پیشوند query: می‌خواهد
    passages = ["passage: " + c["text"] for c in chunks]
    vectors = model.encode(passages, normalize_embeddings=True)

    while True:
        question = input("\nسؤال (برای خروج بنویس exit): ").strip()
        if question.lower() == "exit":
            break
        q_vec = model.encode(["query: " + question], normalize_embeddings=True)[0]
        scores = vectors @ q_vec
        for i in np.argsort(scores)[::-1][:3]:
            c = chunks[i]
            print(f"\n[امتیاز {scores[i]:.2f}] {c['source']} - صفحه {c['page']}")
            print(c["text"][:200])


if __name__ == "__main__":
    main()
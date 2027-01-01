import sys

from embedding_engine import (
    DOCUMENTS_FILE,
    EMBEDDINGS_FILE,
    OUTPUTS_DIR,
    EmbeddingEngine,
    load_documents,
)
from search_engine import SearchEngine

# Ensure clean UTF-8 encoding support across all terminals
if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SEARCH_RESULTS_FILE = OUTPUTS_DIR / "search_results.txt"

TEST_QUERIES = [
    "Backend JavaScript",
    "Database",
    "Authentication",
    "Containerization",
]


def main() -> None:
    print("=" * 60)
    print("Day 10 - AI Semantic Search Assignments & Bonus")
    print("=" * 60)

    OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)

    # Assignment 3: Load at least 10 documents from documents.txt
    print("\n--- Assignment 3: Load Documents ---")
    documents = load_documents(DOCUMENTS_FILE)
    print(f"[✓] Loaded {len(documents)} documents from '{DOCUMENTS_FILE.name}'.")
    assert len(documents) >= 10, "Expected at least 10 documents in documents.txt!"

    # Demonstrate optional word-window chunking with overlap (for Q3/Q4 understanding)
    overlapped_chunks = load_documents(DOCUMENTS_FILE, chunk_size=10, overlap=3)
    print(f"[i] Optional chunking demo (size=10 words, overlap=3): {len(overlapped_chunks)} chunks.")

    # Assignment 1: EmbeddingEngine (load_model, create_embeddings, save_embeddings)
    print("\n--- Assignment 1: EmbeddingEngine ---")
    engine = EmbeddingEngine()
    backend = engine.load_model()
    embeddings = engine.create_embeddings(documents)
    saved_embeddings = engine.save_embeddings(EMBEDDINGS_FILE, embeddings=embeddings, texts=documents)
    print(f"[✓] Created {len(embeddings)} embeddings (backend: {backend}).")
    print(f"[✓] Saved embeddings to outputs/{saved_embeddings.name}.")

    # Assignment 2: SearchEngine (search, top_k, similarity)
    print("\n--- Assignment 2: SearchEngine ---")
    search_engine = SearchEngine(engine, documents=documents, embeddings=embeddings)
    sample_sim = search_engine.similarity(embeddings[0], embeddings[0])
    assert abs(sample_sim - 1.0) < 1e-6, "Self-similarity must be 1.0!"
    print(f"[✓] Self-similarity check passed: {sample_sim:.4f}")

    # Assignments 4 & 5 (Bonus): Run all 4 required queries and save Top 3 results
    print("\n--- Assignments 4 & 5: Semantic Search Queries (Top 3) ---")
    lines = [
        "=" * 60,
        "AI SEMANTIC SEARCH - ASSIGNMENT 4 & 5 OUTPUTS",
        f"Embedding Backend: {backend}",
        f"Documents Indexed: {len(documents)}",
        "=" * 60,
        "",
    ]

    for idx, query in enumerate(TEST_QUERIES, start=1):
        best = search_engine.search(query)
        top_3 = search_engine.top_k(query, k=3)
        assert best is not None and len(top_3) == 3

        print(f"\nQuery {idx}: {query}")
        print(f"  Best Match: {best[0]:.2f}  {best[1]}")
        print("  Top 3 Results:")
        lines.append(f"Query {idx}: {query}")
        lines.append("-" * 60)
        lines.append(f"Best Match: {best[0]:.2f}  {best[1]}")
        lines.append("Top 3 Results:")
        for score, doc in top_3:
            row = f"  {score:.2f}  {doc}"
            print(row)
            lines.append(row)
        lines.append("")

    SEARCH_RESULTS_FILE.write_text("\n".join(lines), encoding="utf-8")
    print(f"\n[✓] Saved all query results to outputs/{SEARCH_RESULTS_FILE.name}.")
    print("=" * 60)
    print("All Day-10 assignments and Bonus checks passed!")
    print("=" * 60)


if __name__ == "__main__":
    main()

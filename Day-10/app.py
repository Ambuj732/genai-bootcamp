import sys

from embedding_engine import (
    DOCUMENTS_FILE,
    EMBEDDINGS_FILE,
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


def display_menu() -> None:
    """Displays the AI Semantic Search console menu."""
    print("\n" + "=" * 24)
    print("AI SEMANTIC SEARCH")
    print("=" * 24)
    print("1 Load Documents")
    print("2 Search")
    print("3 Show Chunks")
    print("4 Exit")


def load_and_index(engine: EmbeddingEngine) -> tuple[list[str], SearchEngine]:
    """Loads documents.txt, builds embeddings, saves them, and returns a SearchEngine."""
    documents = load_documents(DOCUMENTS_FILE)
    if engine.backend == "uninitialized":
        engine.load_model()
    embeddings = engine.create_embeddings(documents, fit_vocabulary=True)
    saved_path = engine.save_embeddings(EMBEDDINGS_FILE, embeddings=embeddings, texts=documents)
    search_engine = SearchEngine(engine, documents=documents, embeddings=embeddings)
    print(f"[✓] Loaded {len(documents)} document chunks from '{DOCUMENTS_FILE.name}'.")
    print(f"[✓] Embeddings created (backend: {engine.backend}) and saved to '{saved_path.name}'.")
    return documents, search_engine


def main() -> None:
    """Main interactive loop for AI Semantic Search (Local)."""
    engine = EmbeddingEngine()
    documents: list[str] = []
    search_engine: SearchEngine | None = None

    try:
        while True:
            display_menu()
            try:
                choice = input("Enter your choice (1-4): ").strip()
            except EOFError:
                print("\nExiting AI Semantic Search.")
                break

            if choice == "1":
                print("\n--- 1. Load Documents ---")
                documents, search_engine = load_and_index(engine)

            elif choice == "2":
                print("\n--- 2. Search ---")
                if search_engine is None:
                    print("[i] Documents not loaded yet. Loading now...")
                    documents, search_engine = load_and_index(engine)

                query = input("Enter your search query: ").strip()
                if not query:
                    print("[!] Search query cannot be empty.")
                    continue

                top_results = search_engine.top_k(query, k=3)
                if not top_results:
                    print("[!] No matching documents found.")
                    continue

                best_score, best_doc = top_results[0]
                print("\n" + "=" * 50)
                print("Best Match")
                print("=" * 50)
                print(f"{best_score:.2f}  {best_doc}")

                print("\nTop 3 Results:")
                for score, doc in top_results:
                    print(f"  {score:.2f}  {doc}")
                print("=" * 50)

            elif choice == "3":
                print("\n--- 3. Show Chunks ---")
                if not documents:
                    print("[i] No chunks loaded yet. Choose option 1 to load documents.")
                    continue
                print(f"Total Chunks: {len(documents)}\n")
                for idx, chunk in enumerate(documents, start=1):
                    print(f"[{idx}] {chunk}")

            elif choice == "4":
                print("\nThank you for using AI Semantic Search. Goodbye!")
                break

            else:
                print("[!] Invalid choice. Please enter a number between 1 and 4.")

    except KeyboardInterrupt:
        print("\n\nExiting AI Semantic Search. Goodbye!")


if __name__ == "__main__":
    main()

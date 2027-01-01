import json
import math
import re
from collections import Counter
from pathlib import Path
from typing import Optional

DEFAULT_MODEL_NAME = "all-MiniLM-L6-v2"
BASE_DIR = Path(__file__).resolve().parent
DOCUMENTS_FILE = BASE_DIR / "documents.txt"
OUTPUTS_DIR = BASE_DIR / "outputs"
EMBEDDINGS_FILE = OUTPUTS_DIR / "embeddings.json"

# Lightweight offline synonym expansion used ONLY when sentence-transformers
# is not installed. Real neural embeddings handle semantics natively.
_FALLBACK_SYNONYMS = {
    "database": ("mongodb", "nosql", "data", "documents", "stores", "persistence", "querying"),
    "db": ("mongodb", "database", "nosql", "stores"),
    "authentication": ("jwt", "oauth", "login", "secures", "tokens", "auth", "authorization"),
    "auth": ("jwt", "oauth", "authentication", "authorization", "secures", "login"),
    "secure": ("jwt", "oauth", "authentication", "authorization", "secures", "tokens"),
    "containerization": ("docker", "kubernetes", "containers", "containerized", "packages", "orchestrates"),
    "container": ("docker", "kubernetes", "containers", "containerization", "packages"),
    "containers": ("docker", "kubernetes", "containerization", "containerized", "packages"),
    "backend": ("node", "nodejs", "express", "server", "api", "apis", "rest"),
    "javascript": ("node", "nodejs", "js", "react", "express"),
    "frontend": ("react", "ui", "user", "interfaces", "components"),
    "ai": ("python", "machine", "learning", "nlp", "llm", "rag", "embeddings"),
}


def _tokenize(text: str, expand_synonyms: bool = False) -> list[str]:
    cleaned = text.lower().replace("node.js", "nodejs")
    tokens = re.findall(r"[a-z0-9]+", cleaned)
    if not expand_synonyms:
        return tokens
    expanded = list(tokens)
    for tok in tokens:
        expanded.extend(_FALLBACK_SYNONYMS.get(tok, ()))
    return expanded


def load_documents(
    file_path: Path | str = DOCUMENTS_FILE,
    chunk_size: Optional[int] = None,
    overlap: int = 0,
) -> list[str]:
    """
    Loads documents from a text file and splits them into clean chunks.

    - When chunk_size is None (default), each non-empty paragraph/line is one chunk.
    - When chunk_size is set (in words), applies sliding-window chunking with word overlap.
    """
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Documents file not found: {path}")

    raw_text = path.read_text(encoding="utf-8")
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n+", raw_text) if p.strip()]
    if not chunk_size or chunk_size <= 0:
        return paragraphs

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("overlap must be >= 0 and strictly less than chunk_size.")

    step = chunk_size - overlap
    chunks: list[str] = []
    for para in paragraphs:
        words = para.split()
        if len(words) <= chunk_size:
            chunks.append(para)
            continue
        for start in range(0, len(words), step):
            chunk_words = words[start : start + chunk_size]
            if chunk_words:
                chunks.append(" ".join(chunk_words))
            if start + chunk_size >= len(words):
                break
    return chunks


class EmbeddingEngine:
    """
    Assignment 1: Generates and persists vector embeddings for text chunks.

    Methods:
        - load_model()
        - create_embeddings()
        - save_embeddings()

    Uses SentenceTransformers ('all-MiniLM-L6-v2') when installed, and falls back
    to a lightweight pure-Python TF-IDF vectorizer so the lab still runs offline
    before heavy ML packages are installed.
    """

    def __init__(self, model_name: str = DEFAULT_MODEL_NAME):
        self.model_name = model_name
        self.model = None
        self.backend = "uninitialized"
        self.embeddings = None
        self.documents: list[str] = []
        # Fallback TF-IDF state
        self._vocab: dict[str, int] = {}
        self._idf: list[float] = []

    def load_model(self, model_name: Optional[str] = None) -> str:
        """Loads the SentenceTransformer model, or falls back to local TF-IDF."""
        if model_name:
            self.model_name = model_name

        try:
            from sentence_transformers import SentenceTransformer

            self.model = SentenceTransformer(self.model_name)
            self.backend = "sentence-transformers"
            print(f"[✓] Loaded SentenceTransformer model: {self.model_name}")
        except ImportError:
            self.model = None
            self.backend = "tfidf-fallback"
            print(
                "[i] 'sentence-transformers' is not installed; using lightweight local "
                "TF-IDF fallback embeddings.\n"
                "    Run 'pip install -r Day-10/requirements.txt' for neural embeddings."
            )
        except Exception as e:
            self.model = None
            self.backend = "tfidf-fallback"
            print(f"[Warning] Could not load '{self.model_name}' ({e}). Using local TF-IDF fallback.")

        return self.backend

    def _fit_fallback(self, texts: list[str]) -> None:
        tokenized = [_tokenize(t, expand_synonyms=True) for t in texts]
        doc_freq: Counter[str] = Counter()
        for toks in tokenized:
            doc_freq.update(set(toks))

        vocab_terms = sorted(doc_freq.keys())
        self._vocab = {term: idx for idx, term in enumerate(vocab_terms)}
        num_docs = max(len(texts), 1)
        self._idf = [
            math.log((1.0 + num_docs) / (1.0 + doc_freq[term])) + 1.0
            for term in vocab_terms
        ]

    def _encode_fallback(self, texts: list[str], expand_synonyms: bool = True) -> list[list[float]]:
        vectors: list[list[float]] = []
        dim = len(self._vocab)
        for text in texts:
            counts = Counter(_tokenize(text, expand_synonyms=expand_synonyms))
            vec = [0.0] * dim
            for term, count in counts.items():
                idx = self._vocab.get(term)
                if idx is not None:
                    vec[idx] = (1.0 + math.log(count)) * self._idf[idx]
            vectors.append(vec)
        return vectors

    def create_embeddings(
        self,
        texts: list[str],
        fit_vocabulary: bool = True,
    ):
        """Creates numerical vector embeddings for a list of strings."""
        if not texts:
            raise ValueError("Cannot create embeddings for an empty list of texts.")

        if self.backend == "uninitialized":
            self.load_model()

        if self.backend == "sentence-transformers" and self.model is not None:
            vectors = self.model.encode(texts, convert_to_numpy=True)
            if fit_vocabulary:
                self.documents = list(texts)
                self.embeddings = vectors
            return vectors

        # Lightweight pure-Python TF-IDF fallback
        if fit_vocabulary or not self._vocab:
            self._fit_fallback(texts)
            self.documents = list(texts)
        vectors = self._encode_fallback(texts, expand_synonyms=True)
        if fit_vocabulary:
            self.embeddings = vectors
        return vectors

    def encode_query(self, query: str):
        """Encodes a single query string into the same embedding space as documents."""
        if self.backend == "sentence-transformers" and self.model is not None:
            return self.model.encode([query], convert_to_numpy=True)[0]
        return self._encode_fallback([query], expand_synonyms=True)[0]

    def save_embeddings(
        self,
        path: Path | str = EMBEDDINGS_FILE,
        embeddings=None,
        texts: Optional[list[str]] = None,
    ) -> Path:
        """
        Saves embeddings to disk.
        Writes .npy when numpy is available and path ends with .npy; otherwise writes JSON.
        """
        target = Path(path)
        target.parent.mkdir(parents=True, exist_ok=True)
        vectors = self.embeddings if embeddings is None else embeddings
        docs = self.documents if texts is None else texts

        if vectors is None:
            raise ValueError("No embeddings available to save. Call create_embeddings() first.")

        serializable = vectors.tolist() if hasattr(vectors, "tolist") else list(vectors)

        if target.suffix.lower() == ".npy":
            import numpy as np

            np.save(target, np.array(serializable, dtype=float))
            return target

        payload = {
            "backend": self.backend,
            "model_name": self.model_name if self.backend == "sentence-transformers" else "tfidf-fallback",
            "document_count": len(docs),
            "embedding_dimension": len(serializable[0]) if serializable else 0,
            "documents": docs,
            "embeddings": serializable,
        }
        target.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")
        return target

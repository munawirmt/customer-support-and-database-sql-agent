from pathlib import Path
from pypdf import PdfReader
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

class PolicyVectorStore:
    def __init__(self):
        self.docs = []
        self.vectorizer = TfidfVectorizer()
        self.doc_vectors = None
        self.reload_docs()

    def reload_docs(self):
        self.docs = []
        docs_dir = Path("docs")
        docs_dir.mkdir(exist_ok=True)

        # 1. എല്ലാ .txt ഫയലുകളും വായിക്കുന്നു
        for txt_file in docs_dir.glob("*.txt"):
            for line in txt_file.read_text(encoding="utf-8", errors="ignore").splitlines():
                if line.strip():
                    self.docs.append(f"[{txt_file.name}] {line.strip()}")

        # 2. എല്ലാ .pdf ഫയലുകളും വായിക്കുന്നു
        for pdf_file in docs_dir.glob("*.pdf"):
            try:
                reader = PdfReader(str(pdf_file))
                for page_num, page in enumerate(reader.pages):
                    text = page.extract_text() or ""
                    for line in text.splitlines():
                        if len(line.strip()) > 15:
                            self.docs.append(f"[{pdf_file.name} - Page {page_num+1}] {line.strip()}")
            except Exception as e:
                print(f"Error reading {pdf_file.name}: {e}")

        if self.docs:
            self.doc_vectors = self.vectorizer.fit_transform(self.docs)
        else:
            self.doc_vectors = None

    def search_policy(self, query: str) -> str:
        if not self.docs or self.doc_vectors is None:
            return "No policy documents found."
        query_vec = self.vectorizer.transform([query])
        similarities = cosine_similarity(query_vec, self.doc_vectors).flatten()
        top_indices = similarities.argsort()[-4:][::-1]
        matched = [self.docs[i] for i in top_indices if similarities[i] > 0.05]
        return "\n".join(matched) if matched else "\n".join(self.docs[:3])

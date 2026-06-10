from pathlib import Path

from sentence_transformers import SentenceTransformer
from sentence_transformers.util import cos_sim


class RagService:

    def __init__(self):

        faq_path = (
            Path(__file__)
            .parent.parent
            / "data"
            / "faq.md"
        )

        content = faq_path.read_text()

        self.documents = [
            section.strip()
            for section in content.split("# ")
            if section.strip()
        ]

        self.model = SentenceTransformer(
            "sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2"
        )

        self.embeddings = self.model.encode(
            self.documents,
            convert_to_tensor=True
        )

    def search(
        self,
        query: str
    ) -> str:

        query_embedding = self.model.encode(
            query,
            convert_to_tensor=True
        )

        similarities = cos_sim(
            query_embedding,
            self.embeddings
        )[0]

        best_index = similarities.argmax().item()
        best_score = similarities[best_index].item()

        if best_score < 0.25:
            return "Jeg fandt ikke et relevant svar i vidensgrundlaget."

        return self.documents[best_index]
from pathlib import Path


class FAQService:

    def __init__(self):

        faq_path = (
            Path(__file__)
            .parent.parent
            / "data"
            / "faq.md"
        )

        self.content = faq_path.read_text()

    def search(
        self,
        query: str
    ):

        query = query.lower()

        if "forsikring" in query:
            return (
                "PensionDanmark tilbyder "
                "livsforsikring, kritisk sygdom "
                "og tab af erhvervsevne."
            )

        if "sundhed" in query:
            return (
                "PensionDanmark tilbyder "
                "sundhedsordninger afhængigt "
                "af overenskomst."
            )

        if "pension" in query:
            return (
                "PensionDanmark tilbyder "
                "alderspension til medlemmer."
            )

        return None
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

        if (
            "forsikring" in query
            or "dækket" in query
            or "dækning" in query
        ):
            return (
                "PensionDanmark tilbyder "
                "livsforsikring, kritisk sygdom "
                "og tab af erhvervsevne."
            )

        if (
            "syg" in query
            or "sygdom" in query
            or "kritisk sygdom" in query
        ):
            return (
                "Hvis et medlem rammes af "
                "kritisk sygdom, kan der være "
                "mulighed for udbetaling efter "
                "gældende regler."
            )

        if (
            "arbejdsevne" in query
            or "arbejde" in query
            or "arbejdesevne" in query
        ):
            return (
                "PensionDanmark tilbyder "
                "dækning ved tab af "
                "erhvervsevne, hvis et medlem "
                "ikke længere kan arbejde på "
                "grund af sygdom eller skade."
            )

        if (
            "sundhed" in query
            or "behandling" in query
            or "sundhedsordning" in query
        ):
            return (
                "PensionDanmark tilbyder "
                "sundhedsordninger afhængigt "
                "af overenskomst."
            )

        if (
            "pension" in query
            or "alderspension" in query
        ):
            return (
                "PensionDanmark tilbyder "
                "alderspension til medlemmer."
            )

        return None
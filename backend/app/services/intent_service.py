class IntentService:

    def detect(self, text: str) -> str:

        text = text.lower()

        if "opsparing" in text:
            return "member_balance"

        payout_words = [
            "udbetaling",
            "udbetalt",
            "udbetale",
            "pension udbetalt",
            "starte udbetaling",
        ]

        if any(word in text for word in payout_words):
            return "start_payout"

        faq_words = [
            "forsikring",
            "sundhed",
            "pension",
            "syg",
            "sygdom",
            "dækket",
            "dækning",
            "arbejdsevne",
            "arbejde",
            "behandling",
        ]

        if any(word in text for word in faq_words):
            return "faq"

        return "unknown"
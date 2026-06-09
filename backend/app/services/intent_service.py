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

        if (
            "forsikring" in text
            or "sundhed" in text
            or "pension" in text
        ):
            return "faq"

        return "unknown"
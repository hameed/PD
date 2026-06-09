class PayoutService:

    def start_payout(
        self,
        user_id: str
    ):

        return {
            "status": "started",
            "reference": "PAYOUT-12345"
        }
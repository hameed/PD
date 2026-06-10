class RequestProcessorService:

    def __init__(
        self,
        payout_request_service,
        payout_service
    ):

        self.payout_request_service = (
            payout_request_service
        )

        self.payout_service = (
            payout_service
        )

    def process(
        self,
        request_id: str
    ):

        request = (
            self.payout_request_service
            .get_request(request_id)
        )

        if not request:

            return {
                "status": "not_found"
            }

        result = (
            self.payout_service
            .start_payout(
                request["user_id"]
            )
        )

        request["status"] = "completed"

        request["reference"] = (
            result["reference"]
        )

        return {
            "request_id": request_id,
            "status": "completed",
            "reference": result["reference"]
        }
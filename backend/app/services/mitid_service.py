class MitIDService:

    def create_authorization(
        self,
        request_id: str
    ):

        return {
            "mitid_request_id":
                f"MITID-{request_id}",
            "approval_url":
                f"https://mitid.local/{request_id}",
            "status": "pending"
        }

    def approve(
        self,
        request_id: str
    ):

        return {
            "request_id": request_id,
            "status": "approved"
        }
class PayoutRequestService:

    def __init__(self):

        self.requests = {}

    def create_request(
        self,
        user_id: str
    ):

        request_id = (
            f"REQ-{len(self.requests) + 1}"
        )

        self.requests[request_id] = {
            "request_id": request_id,
            "user_id": user_id,
            "status": "pending"
        }

        return self.requests[request_id]

    def get_request(
        self,
        request_id: str
    ):

        return self.requests.get(
            request_id
        )

    def update_status(
        self,
        request_id: str,
        status: str
    ):

        request = self.requests.get(
            request_id
        )

        if request:
            request["status"] = status

        return request

    def get_requests_for_user(
        self,
        user_id: str
    ):

        return [
            request
            for request
            in self.requests.values()
            if request["user_id"] == user_id
        ]
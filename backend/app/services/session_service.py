class SessionService:

    def __init__(self):
        self.pending_actions = {}

    def set_pending_action(
        self,
        user_id: str,
        action: str
    ):
        self.pending_actions[user_id] = action

    def get_pending_action(
        self,
        user_id: str
    ):
        return self.pending_actions.get(user_id)

    def clear_pending_action(
        self,
        user_id: str
    ):
        self.pending_actions.pop(
            user_id,
            None
        )
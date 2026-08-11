from models import InfrastructureRequest


class ConversationState:

    def __init__(self, request: InfrastructureRequest):
        self.request = request

    def update(self, field, value):
        setattr(self.request, field, value)

    def get_request(self):
        return self.request
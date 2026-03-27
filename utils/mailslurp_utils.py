import os
from dotenv import load_dotenv

from mailslurp_client import ApiClient, Configuration
from mailslurp_client.api.inbox_controller_api import InboxControllerApi
from mailslurp_client.api.wait_for_controller_api import WaitForControllerApi


load_dotenv()


class MailSlurp:
    def __init__(self):
        api_key = os.getenv("MAILSLURP_API_KEY")

        if not api_key:
            raise RuntimeError("MAILSLURP_API_KEY not found in .env file")

        config = Configuration()
        config.api_key["x-api-key"] = api_key

        client = ApiClient(config)
        self.inbox_api = InboxControllerApi(client)
        self.wait_api = WaitForControllerApi(client)

    def create_inbox(self):
        return self.inbox_api.create_inbox()

    def wait_latest_email(self, inbox_id: str, timeout_ms: int = 60000):
        return self.wait_api.wait_for_latest_email(
            inbox_id=inbox_id,
            timeout=timeout_ms,
            unread_only=True
        )

    def delete_inbox(self, inbox_id: str):
        self.inbox_api.delete_inbox(inbox_id)
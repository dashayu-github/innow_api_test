

from libs.http_client import HttpClient

class invitation_queryAPI:

    def __init__(self, client: HttpClient):
        self.client = client

    def get_invitation_query(self):
        return self.client.request(
            "get",
            "/api/earning/invitation_query",
        )

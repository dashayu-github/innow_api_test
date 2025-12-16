
from api.invitation_query_api import invitation_queryAPI
from libs.http_client import HttpClient


class QueryService:
    def __init__(self, client: HttpClient):
        self.api = invitation_queryAPI(client)

    def get_invitation_query(self):

        res=self.api.get_invitation_query()
        return res.json()

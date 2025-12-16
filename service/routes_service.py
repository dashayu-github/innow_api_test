import code

from api.routes_api import RoutestApi
from libs.http_client import HttpClient


class routestService:
    def __init__(self, client: HttpClient):
        self.api = RoutestApi(client)

    def get_routes(self):

        res=self.api.get_routes()
        return res.json()
    def get_country_list(self):
        res=self.api.get_country_list()
        return res.json()

    def country_add(self,name,country,code,status):
        res=self.api.country_add(name=name,country=country,code=code,status=status)
        return res.json()

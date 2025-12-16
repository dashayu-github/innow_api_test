from libs.http_client import HttpClient

class RoutestApi:
    def __init__(self, client: HttpClient):
        self.client = client

    def get_routes(self):
        return self.client.request(
            "post",
            "/admin/system/user/get_routes",
        )

    def get_country_list(self):
        return self.client.request(
            "post",
            "/admin/withdraw_config/country_list",json={}
        )

    def country_add(self,name,country,code,status:int):
        """

        :param name: 添加国家的名称 中文
        :param country: 添加国家名称 英文
        :param code: 国家code码 英文
        :param status: 状态 2是启用，1是禁用
        :return:
        """
        return self.client.request(
            "post",
            "/admin/withdraw_config/country_add",json={"name":name,"country":country,"code":code,"status":status,"point_expire_days":None}

        )
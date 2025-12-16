
from libs.http_client import HttpClient


class withdrawConfigApi(HttpClient):
    """
    商品配置模块-提现奖励服务商配置相关接口类
    """

    def __init__(self, client: HttpClient):
        self.client = client

    def get_routes(self):
        """
        获取功能范围配置
        :return:
        """
        return self.client.request(
            "post",
            "/admin/system/user/get_routes")

    def get_country_list(self):
        """
        获取已新增成功的国家
        :return:
        """
        return self.client.request(
            "post",
            "/admin/withdraw_config/country_list", json={}
        )

    def country_delete(self,body):

        return self.client.request(
            "post",
            "/admin/withdraw_config/country_delete", json=body
        )

    def country_add(self, body):
        """
        新增国家
        :return:
        """
        return self.client.request(
            "post",
            "/admin/withdraw_config/country_add",
            json=body

        )

    def channel_list(self,body):
        """
        查询服务商
        :return:
        """
        return self.client.request(
            "post",
            "/admin/withdraw_config/channel_list",
            json=body
        )

    def channel_config_list(self):
        """
        获取服务商代码API
        :return:
        """
        return self.client.request(
            "post",
            "/admin/withdraw_config/channel_config_list",
            json={"page":1,"page_size":10000}
        )

    def channel_add_or_edit(self,body):
        """
        新增服务商操作
        :return:
        """

        return self.client.request(
            "post",
            "/admin/withdraw_config/channel_add_or_edit",
            json= body

        )
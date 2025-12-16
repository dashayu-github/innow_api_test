
import pytest
import allure
from libs.Excel_reader import load_excel
cases = load_excel("新增国家用例.xlsx","新增国家启用")
@allure.feature("商品配置模块")
class TestWithdrawConfig:
    """
    服务商配置功能验证
    """

    # def __init__(self,withdrawConfig_Service):
    #     self.withdrawConfig_Service = withdrawConfig_Service
    @allure.title("获取账户权限功能配置接口")
    @allure.story("权限功能")
    def test_routest(self,withdrawConfig_Service):
        """
        测试获取可使用功能路径
        :param login:
        :param routest_services:
        :return:
        """
        info = withdrawConfig_Service.get_routes()
        assert info.get("status") == "200"
        assert info.get("data") != None

    @allure.title("查看已新增的国家列表接口")
    @allure.story("查看新增国家列表")
    def test_get_country_list(self,withdrawConfig_Service):
        """
        查看新增的国家
        :return:
        """
        res=withdrawConfig_Service.get_country_list()

        assert res.get("status") == "200"
        assert res.get("data") != None

    @allure.title("新增国家流程测试")
    @allure.story("新增国家")
    @pytest.mark.parametrize("case",cases)
    def test_country_add(self,case,withdrawConfig_Service):
        """
        新增国家测试
        :return:
        """
        name=case.get("name")
        country=case.get("country")
        code=case.get("code")
        status=case.get("status")
        expected = case.get("expect_status") #预期结果

        res=withdrawConfig_Service.country_add(name=name,country=country,code=code,status=status)
        assert res.get("status") == str(expected)

    @allure.title("查询国家下配置的服务商流程测试")
    @allure.story("查询服务商操作")
    def test_select_merchant(self,withdrawConfig_Service):
        res=withdrawConfig_Service.select_merchant("日本","PayPal  服务商1")
        assert res.get("status") == "200"


    @allure.title("新增服务商流程测试")
    @allure.story("新增服务商")
    def test_add_merchant(self,withdrawConfig_Service):
        res=withdrawConfig_Service.add_merchant("日本","PayPal  服务商1")
        assert res.get("status") == "200"

    @allure.title(f"删除国家流程测试")
    @allure.story("删除国家")
    @pytest.mark.parametrize("case",cases)
    def test_country_delete(self,case,withdrawConfig_Service):
        """
        验证删除国家操作
        :return:
        """
        name = case.get("name")

        res=withdrawConfig_Service.country_delete(name)
        assert res.get("status") == "200"



if __name__ == '__main__':
    pytest.main([__file__])

import pytest
from libs.Excel_reader import load_excel
cases = load_excel("新增国家用例.xlsx","新增国家启用")
class TestGetCountries:
    def test_routest(self,routest_services):
        """
        测试获取可使用功能路径
        :param login:
        :param routest_services:
        :return:
        """
        info =routest_services.get_routes()
        assert info.get("status") == "200"
        assert info.get("data")  !=  None
    #
    def test_country_list(self,routest_services):
        """
        测试获取已新增的国家列表
        :param login:
        :param routest_services:
        :return:
        """
        info =routest_services.get_country_list()
        assert info.get("status") == "200"
        assert info.get("data") != None

    @pytest.mark.parametrize("case",cases)
    def test_country_add(self,case,routest_services):
        """
        新增国家测试
        :param login:
        :param routest_services:
        :return:
        """
        name =case.get("name")
        country = case.get("country")
        code = case.get("code")
        status = case.get("status")
        expected = case.get("expect_status")

        info=routest_services.country_add(name=name, country=country, code=code, status=status)
        assert info.get("status") == str(expected)
# if __name__ == '__main__':
#     pytest.main([__file__])

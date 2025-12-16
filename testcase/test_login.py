import allure
import pytest



class TestLogin:

    @allure.story("登录")
    def test_login(self,auth_service):
        """
         测试登录
        :param auth_service:
        :return:
        """
        token = auth_service.login_and_return_token("heyanqiang1223@gmail.com", "12345678")
        assert token is not None
if __name__ == '__main__':
    pytest.main([__file__])

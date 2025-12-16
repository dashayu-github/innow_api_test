import pytest

from libs.config_loader import get_config
from libs.http_client import HttpClient
from service.auth_service import AuthService
from service.query_service import QueryService
from service.routes_service import routestService
from service.withdraw_config_service import withdrawConfigService




def pytest_addoption(parser):
    """
    命令行新增 --env 参数
    :param parser:
    :return:
    """
    parser.addoption(
        "--env",
        action="store",
        default=None,
        help="选择运行环境：dev/test/prod"
    )

@pytest.fixture(scope="session")
def config(request):
    env=request.config.getoption("--env")
    cfg =get_config(env)
    return cfg

@pytest.fixture(scope="session")
def client(config):
    """全局唯一 HttpClient（session 级别）"""
    host =config.get("host")
    return HttpClient(host)

@pytest.fixture(scope="class")
def auth_service(client):
    """Auth 业务层"""
    return AuthService(client)

@pytest.fixture(scope="class")
def query_service(client):
    """User 业务层"""
    return QueryService(client)
@pytest.fixture(scope="class")
def routest_services(client):
    """User <UNK>"""
    return routestService(client)


@pytest.fixture(scope="class")
def withdrawConfig_Service(client):
    return withdrawConfigService(client)

# @pytest.mark.parametrize("username,password", [["qa1001@pitayagames.com","12345678"],["qa1002@pitayagames.com","12345678"]])
@pytest.fixture(scope="class",autouse=True)
def login(auth_service):
    """
    自动登录
    - 所有依赖 login 的测试都会自动拿到 token
    """
    # username,password=request.param
    token=auth_service.login_and_return_token("heyanqiang1223@gmail.com","12345678")

    return token
@pytest.fixture(scope="class")
def session(auth_service):
    """鉴权Session<UNK>"""
    token=auth_service.session_and_return_token()
    return token


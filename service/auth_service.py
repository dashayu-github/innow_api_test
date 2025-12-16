from api.auth_api import AuthAPI

class AuthService:
    def __init__(self, client):
        self.api = AuthAPI(client)
        self.client = client

    def login_and_return_token(self, username, password):
        """业务流程：登录 -> 提取 token -> 写入 HttpClient"""
        resp = self.api.login(username, password)
        body = resp.json()

        token = body.get("data",{}).get("accessToken")
        self.client.set_token(token)
        return token

    def session_and_return_token(self):
        """业务流程：获取session token -> 写入 HttpClient"""

        resp = self.api.refresh_token()
        body = resp.json()

        token =body.get("token")
        self.client.set_token(token)
        return token

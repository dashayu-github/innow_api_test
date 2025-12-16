from libs.http_client import HttpClient

class AuthAPI:
    def __init__(self, client: HttpClient):
        self.client = client

    def login(self, username, password):
        return self.client.request(
            "POST",
            "/admin/user/account_login",
            json={"email":username,"password":password}
        )

    def refresh_token(self):
        return self.client.request(
            "get",
            "/api/auth/session",
        )
